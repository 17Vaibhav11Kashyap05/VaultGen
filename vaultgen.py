#!/usr/bin/env python3
"""
vaultgen.py — Batch-generate a linked Obsidian Markdown vault for 4th-semester
Java and Design & Analysis of Algorithms (DAA) using an OpenAI-compatible gateway.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import re
import sys
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

try:
    from dotenv import load_dotenv
except ImportError:  # pragma: no cover
    def load_dotenv(*_args: Any, **_kwargs: Any) -> bool:
        return False

try:
    from openai import (
        APIConnectionError,
        APIStatusError,
        APITimeoutError,
        AuthenticationError,
        OpenAI,
        RateLimitError,
    )
    _OPENAI_AVAILABLE = True
except ImportError:  # pragma: no cover
    _OPENAI_AVAILABLE = False
    OpenAI = None  # type: ignore[assignment,misc]
    APIConnectionError = APIStatusError = APITimeoutError = Exception  # type: ignore[assignment,misc]
    AuthenticationError = RateLimitError = Exception  # type: ignore[assignment,misc]

try:
    import httpx
except ImportError:  # pragma: no cover
    httpx = None

DEFAULT_BASE_URL = "https://llm.hidevs.xyz/v1"
DEFAULT_OUTPUT_DIR = Path("./obsidian_vault")
DEFAULT_TOPICS_FILE = Path("./topics.json")
USAGE_LOG_NAME = ".vaultgen_usage.json"
EST_TOKENS_PER_NOTE = 2600  # Conservative estimate for dry-run budgeting


@dataclass
class TopicItem:
    subject: str
    id: str
    slug: str
    title: str
    difficulty: str = "medium"
    tags: list[str] = field(default_factory=list)

    @property
    def rel_stem(self) -> str:
        return f"{self.subject}/{self.id}_{self.slug}"

    @property
    def filename(self) -> str:
        return f"{self.id}_{self.slug}.md"

    def output_path(self, vault_dir: Path) -> Path:
        return vault_dir / self.subject / self.filename


class KeyRotator:
    """Manages API keys, token accounting, and rotation on auth/quota/rate-limit errors."""

    def __init__(
        self,
        keys: list[tuple[str, str]],
        base_url: str,
        ssl_verify: bool = True,
        usage_file: Path | None = None,
    ) -> None:
        if not keys:
            raise ValueError(
                "No API keys found. Set HIDEVS_KEY_1 and/or HIDEVS_KEY_2 in your .env file."
            )
        self.keys = keys
        self.base_url = base_url
        self.ssl_verify = ssl_verify
        self.usage_file = usage_file
        self.active_idx = 0
        self.exhausted: set[int] = set()
        self.usage: dict[str, dict[str, int]] = {
            name: {"prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0, "requests": 0}
            for name, _ in keys
        }
        self._load_usage()
        self._clients: dict[int, OpenAI] = {}

    def _load_usage(self) -> None:
        if self.usage_file and self.usage_file.exists():
            try:
                saved = json.loads(self.usage_file.read_text(encoding="utf-8"))
                for name in self.usage:
                    if name in saved and isinstance(saved[name], dict):
                        for field_name in ("prompt_tokens", "completion_tokens", "total_tokens", "requests"):
                            self.usage[name][field_name] = int(saved[name].get(field_name, 0))
            except Exception:
                pass

    def _save_usage(self) -> None:
        if not self.usage_file:
            return
        self.usage_file.parent.mkdir(parents=True, exist_ok=True)
        self.usage_file.write_text(json.dumps(self.usage, indent=2), encoding="utf-8")

    def _make_client(self, api_key: str) -> OpenAI:
        kwargs: dict[str, Any] = {
            "api_key": api_key,
            "base_url": self.base_url,
            "timeout": 90.0,
            "max_retries": 0,  # We manage retries & key rotation ourselves
        }
        if not self.ssl_verify and httpx is not None:
            kwargs["http_client"] = httpx.Client(verify=False, timeout=90.0)
        return OpenAI(**kwargs)

    @property
    def current_name(self) -> str:
        return self.keys[self.active_idx][0]

    @property
    def current_client(self) -> OpenAI:
        if self.active_idx not in self._clients:
            _, api_key = self.keys[self.active_idx]
            self._clients[self.active_idx] = self._make_client(api_key)
        return self._clients[self.active_idx]

    def rotate(self, reason: str, mark_exhausted: bool = False) -> bool:
        """Rotate to the next available key. Returns False if all keys are exhausted."""
        old_name = self.current_name
        if mark_exhausted:
            self.exhausted.add(self.active_idx)

        for step in range(1, len(self.keys) + 1):
            candidate = (self.active_idx + step) % len(self.keys)
            if candidate not in self.exhausted:
                self.active_idx = candidate
                print(
                    f"  [ROTATE] {old_name} -> {self.current_name} (reason: {reason})",
                    flush=True,
                )
                return True
        return False

    def record_usage(self, prompt_tokens: int, completion_tokens: int, total_tokens: int) -> None:
        stats = self.usage[self.current_name]
        stats["prompt_tokens"] += prompt_tokens
        stats["completion_tokens"] += completion_tokens
        stats["total_tokens"] += total_tokens
        stats["requests"] += 1
        self._save_usage()

    def print_summary(self) -> None:
        print("\n=== Token Usage Summary (Cumulative) ===")
        grand_total = 0
        for name, stats in self.usage.items():
            grand_total += stats["total_tokens"]
            status = "EXHAUSTED" if any(
                self.keys[i][0] == name and i in self.exhausted for i in range(len(self.keys))
            ) else "ACTIVE"
            print(
                f"  {name:14s} [{status:9s}] | "
                f"requests={stats['requests']:3d} | "
                f"prompt={stats['prompt_tokens']:7,d} | "
                f"completion={stats['completion_tokens']:7,d} | "
                f"total={stats['total_tokens']:7,d}"
            )
        print(f"  {'COMBINED':14s}             | total={grand_total:7,d} / 200,000 tokens")


def slugify(text: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", text.strip())
    return cleaned.strip("_")[:50] or "Topic"


def load_topics(path: Path) -> list[TopicItem]:
    """Load topics from either structured JSON or a plain-text syllabus file."""
    if not path.exists():
        raise FileNotFoundError(f"Topics/syllabus file not found: {path}")

    raw = path.read_text(encoding="utf-8").strip()
    items: list[TopicItem] = []

    if path.suffix.lower() == ".json" or raw.startswith("{"):
        data = json.loads(raw)
        for subject, entries in data.items():
            if not isinstance(entries, list):
                continue
            for idx, entry in enumerate(entries, start=1):
                if isinstance(entry, str):
                    items.append(
                        TopicItem(
                            subject=subject.strip(),
                            id=f"{idx:02d}",
                            slug=slugify(entry),
                            title=entry.strip(),
                            difficulty="medium",
                            tags=[subject.strip().lower(), "semester4"],
                        )
                    )
                elif isinstance(entry, dict):
                    title = str(entry["title"]).strip()
                    tid = str(entry.get("id", f"{idx:02d}"))
                    if tid.isdigit():
                        tid = f"{int(tid):02d}"
                    slug = str(entry.get("slug") or slugify(title))
                    difficulty = str(entry.get("difficulty", "medium")).lower()
                    tags = [str(t) for t in entry.get("tags", [subject.lower(), "semester4"])]
                    items.append(
                        TopicItem(
                            subject=subject.strip(),
                            id=tid,
                            slug=slug,
                            title=title,
                            difficulty=difficulty,
                            tags=tags,
                        )
                    )
        return items

    # Plain-text syllabus parser: supports "# Subject" / "Subject:" headers and bullet lines
    current_subject = "General"
    counters: dict[str, int] = {}
    for line in raw.splitlines():
        line = line.strip()
        if not line:
            continue
        if line.startswith("#"):
            current_subject = line.lstrip("#").strip().rstrip(":")
            continue
        if ":" in line and not line.startswith(("-", "*")):
            subj, topic_title = line.split(":", 1)
            subj = subj.strip()
            topic_title = topic_title.strip()
            if topic_title:
                counters[subj] = counters.get(subj, 0) + 1
                items.append(
                    TopicItem(
                        subject=subj,
                        id=f"{counters[subj]:02d}",
                        slug=slugify(topic_title),
                        title=topic_title,
                        difficulty="medium",
                        tags=[subj.lower(), "semester4"],
                    )
                )
            else:
                current_subject = subj
            continue

        topic_title = line.lstrip("-*•").strip()
        if topic_title:
            counters[current_subject] = counters.get(current_subject, 0) + 1
            items.append(
                TopicItem(
                    subject=current_subject,
                    id=f"{counters[current_subject]:02d}",
                    slug=slugify(topic_title),
                    title=topic_title,
                    difficulty="medium",
                    tags=[current_subject.lower(), "semester4"],
                )
            )
    return items


def discover_model(rotator: KeyRotator, explicit_model: str | None) -> str:
    """Auto-discover available Gemini model IDs via client.models.list()."""
    if explicit_model:
        return explicit_model

    for _ in range(len(rotator.keys)):
        try:
            resp = rotator.current_client.models.list()
            model_ids = [m.id for m in getattr(resp, "data", []) if getattr(m, "id", None)]
            if not model_ids:
                raise RuntimeError("Empty model list returned by gateway.")

            # Prefer Gemini models; rank flash-lite / flash first to stretch 200k tokens
            gemini_models = [m for m in model_ids if "gemini" in m.lower()]
            candidates = gemini_models or model_ids

            def rank(mid: str) -> tuple[int, str]:
                low = mid.lower()
                if "flash-lite" in low:
                    return (0, mid)
                if "flash" in low and "thinking" not in low:
                    return (1, mid)
                if "pro" in low:
                    return (2, mid)
                return (3, mid)

            chosen = sorted(candidates, key=rank)[0]
            print(f"[MODEL] Auto-discovered {len(model_ids)} models; selected: {chosen}")
            return chosen
        except (AuthenticationError, RateLimitError) as exc:
            if not rotator.rotate(f"model discovery {type(exc).__name__}", mark_exhausted=True):
                raise RuntimeError(f"All keys failed during model discovery: {exc}") from exc
        except APIStatusError as exc:
            if exc.status_code in (401, 402, 429):
                if not rotator.rotate(f"HTTP {exc.status_code}", mark_exhausted=(exc.status_code in (401, 402))):
                    raise RuntimeError(f"All keys failed during model discovery: {exc}") from exc
            else:
                raise

    raise RuntimeError("Could not discover an available model.")


def is_quota_or_auth_error(exc: Exception) -> tuple[bool, bool]:
    """Returns (should_rotate, mark_exhausted) for API exceptions."""
    if isinstance(exc, AuthenticationError):
        return True, True
    if isinstance(exc, RateLimitError):
        msg = str(exc).lower()
        exhausted = any(k in msg for k in ("quota", "insufficient", "expired", "exhausted", "credit", "exceededbudget", "budget"))
        return True, exhausted
    if isinstance(exc, APIStatusError):
        code = exc.status_code
        msg = str(exc).lower()
        if code in (401, 402):
            return True, True
        if code == 429 or any(k in msg for k in ("quota", "rate limit", "insufficient_quota", "billing")):
            exhausted = any(k in msg for k in ("quota", "insufficient", "expired", "exhausted", "credit", "exceededbudget", "budget"))
            return True, exhausted
    return False, False


def build_prompts(topic: TopicItem, all_topics: list[TopicItem]) -> tuple[str, str]:
    same_subj = [t for t in all_topics if t.subject == topic.subject and t.rel_stem != topic.rel_stem]
    other_subj = [t for t in all_topics if t.subject != topic.subject]
    # Keep prompt compact for 4,000 TPM gateway limits (~550 prompt tokens)
    candidates = same_subj[:6] + other_subj[:3]
    related_str = "\n".join(f"- [[{t.rel_stem}|{t.title}]]" for t in candidates)

    if topic.subject.lower() == "daa":
        code_req = "Minimal, clearly annotated **pseudocode** plus a concise **Java or Python** implementation."
        table_req = "A **Time & Space Complexity table** covering Best / Average / Worst case (plus auxiliary space) for each algorithm/variant covered."
        trace_req = "A step-by-step **Dry-Run Trace** on a small concrete input showing how variables/tables/trees change."
    else:
        code_req = "Minimal, clean, annotated **Java** code example demonstrating core syntax and gotchas."
        table_req = "A crisp **Comparison Table** contrasting key related Java classes/mechanisms (plus Time/Space complexity where applicable)."
        trace_req = "A **Worked Execution Trace** showing step-by-step flow (e.g., JVM stack/heap state, thread states, or exception propagation)."

    tags_yaml = ", ".join(topic.tags)
    system_prompt = (
        "You are an expert Computer Science professor and exam-prep author creating high-yield "
        "Obsidian Markdown study notes for a 4th-semester CS student. Output ONLY raw Markdown "
        "starting directly with the YAML frontmatter fence `---`. Do NOT wrap the entire response "
        "in ```markdown code fences."
    )

    user_prompt = f"""Generate a complete, exam-ready Obsidian Markdown note for:
- **Subject:** {topic.subject}
- **Topic:** {topic.id} - {topic.title}
- **Difficulty:** {topic.difficulty}

Required exact structure (include ALL 8 sections):
1. **YAML Frontmatter** at the very top:
```yaml
---
tags: [{tags_yaml}]
subject: {topic.subject}
semester: 4
difficulty: {topic.difficulty}
status: draft
---
```
2. **# {topic.title}** followed by a crisp **Concept Summary** (bullet points tailored for fast last-minute exam revision).
3. **Visual Diagram**: At least ONE valid **Mermaid diagram** (`flowchart`, `sequenceDiagram`, or `classDiagram`) inside a ```mermaid block illustrating the concept or algorithm. Avoid unescaped parentheses/quotes inside Mermaid node labels if they break Obsidian parsing.
4. **Complexity / Comparison Table**: {table_req}
5. **Code Example**: {code_req}
6. **Dry-Run Trace / Worked Example**: {trace_req}
7. **5 Viva Trap Questions**: Numbered 1–5, each with the tricky question in bold and a concise, high-scoring answer.
8. **Related Topics**: Link 3–5 genuinely related notes from this EXACT vault list using Obsidian `[[WikiLinks]]`:
{related_str}

Keep the note crisp, accurate, exam-ready, and under ~1,100 words so it never truncates or exceeds per-minute token limits."""
    return system_prompt, user_prompt


def extract_error_detail(exc: Exception, max_len: int = 180) -> str:
    msg = " ".join(str(exc).split())
    return msg[:max_len] + ("..." if len(msg) > max_len else "")


def generate_note_with_retry(
    rotator: KeyRotator,
    model: str,
    topic: TopicItem,
    all_topics: list[TopicItem],
    temperature: float,
    max_tokens: int,
    max_retries: int = 4,
) -> str:
    system_prompt, user_prompt = build_prompts(topic, all_topics)
    last_err: Exception | None = None

    attempt = 0
    consecutive_429_rotations = 0
    max_429_rotations = max(len(rotator.keys) * 2, 4)

    while attempt < max_retries:
        t0 = time.perf_counter()
        try:
            resp = rotator.current_client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=temperature,
                max_tokens=max_tokens,
            )
            elapsed = time.perf_counter() - t0
            choice = resp.choices[0]
            content = (choice.message.content or "").strip()
            finish_reason = getattr(choice, "finish_reason", None)
            if finish_reason == "length":
                print(
                    f"  [WARN] Output hit max_tokens ({max_tokens}) and may be truncated. "
                    "Consider re-running this topic with --max-tokens 4500 --force.",
                    flush=True,
                )

            # Strip accidental outer ```markdown wrapper if the model added one
            if content.startswith("```markdown"):
                content = content[len("```markdown"):].strip()
                if content.endswith("```"):
                    content = content[:-3].strip()
            elif content.startswith("```md"):
                content = content[len("```md"):].strip()
                if content.endswith("```"):
                    content = content[:-3].strip()

            usage = getattr(resp, "usage", None)
            p_tok = int(getattr(usage, "prompt_tokens", 0) or 0)
            c_tok = int(getattr(usage, "completion_tokens", 0) or 0)
            t_tok = int(getattr(usage, "total_tokens", 0) or (p_tok + c_tok))
            rotator.record_usage(p_tok, c_tok, t_tok)

            print(
                f"  [OK] {rotator.current_name} | {model} | {elapsed:.1f}s | "
                f"tokens: prompt={p_tok:,d}, completion={c_tok:,d}, total={t_tok:,d}",
                flush=True,
            )
            return content + "\n"

        except Exception as exc:
            last_err = exc
            detail = extract_error_detail(exc)
            should_rotate, mark_exhausted = is_quota_or_auth_error(exc)
            if should_rotate:
                reason = f"{type(exc).__name__}: {detail}"
                if isinstance(exc, APIStatusError):
                    reason = f"HTTP {exc.status_code}: {detail}"
                consecutive_429_rotations += 1
                if not mark_exhausted and consecutive_429_rotations >= max_429_rotations:
                    raise RuntimeError(
                        f"Hit {consecutive_429_rotations} consecutive rate-limit/quota errors across all keys "
                        f"for model '{model}'. Last error: {detail}"
                    ) from exc

                rotated = rotator.rotate(reason, mark_exhausted=mark_exhausted)
                if rotated:
                    if not mark_exhausted:
                        # Back off progressively after each full pass across keys
                        round_idx = max(0, (consecutive_429_rotations - 1) // max(len(rotator.keys), 1))
                        wait = min(3 * (2 ** round_idx), 24) + random.uniform(0.1, 0.7)
                        print(f"  [BACKOFF] Waiting {wait:.1f}s before retrying on {rotator.current_name}...", flush=True)
                        time.sleep(wait)
                    continue
                raise RuntimeError(f"All API keys exhausted/invalid. Last error: {detail}") from exc

            if isinstance(exc, (APIConnectionError, APITimeoutError)) or (
                isinstance(exc, APIStatusError) and exc.status_code in (500, 502, 503, 504)
            ):
                wait = min(2 ** attempt, 16) + random.uniform(0.1, 0.8)
                print(
                    f"  [RETRY {attempt + 1}/{max_retries}] {type(exc).__name__}: {detail}; waiting {wait:.1f}s...",
                    flush=True,
                )
                time.sleep(wait)
                attempt += 1
                continue

            raise

    raise RuntimeError(f"Failed after {max_retries} retries. Last error: {last_err}")

def write_master_index(vault_dir: Path, all_topics: list[TopicItem]) -> None:
    """Deterministically generate 00_Index.md (0 API tokens), preserving notes from prior syllabus runs."""
    vault_dir.mkdir(parents=True, exist_ok=True)
    known_stems = {t.rel_stem for t in all_topics}
    merged: list[TopicItem] = list(all_topics)

    # Preserve existing .md notes on disk from earlier syllabus runs (e.g., core + bonus)
    for subj_dir in sorted(d for d in vault_dir.iterdir() if d.is_dir() and not d.name.startswith(".")):
        for md_file in sorted(subj_dir.glob("*.md")):
            stem = f"{subj_dir.name}/{md_file.stem}"
            if stem not in known_stems:
                parts = md_file.stem.split("_", 1)
                tid = parts[0] if len(parts) == 2 and parts[0].isdigit() else "--"
                label = parts[1].replace("_", " ") if len(parts) == 2 else md_file.stem.replace("_", " ")
                merged.append(
                    TopicItem(
                        subject=subj_dir.name,
                        id=tid,
                        slug=parts[1] if len(parts) == 2 else md_file.stem,
                        title=label,
                        difficulty="—",
                    )
                )
                known_stems.add(stem)

    by_subject: dict[str, list[TopicItem]] = {}
    for t in merged:
        by_subject.setdefault(t.subject, []).append(t)

    lines = [
        "---",
        "tags: [moc, index, semester4, cs]",
        "semester: 4",
        "status: active",
        "---",
        "",
        "# 4th Semester CS Vault — Master Index (MOC)",
        "",
        f"Total topics tracked: **{len(merged)}**",
        "",
    ]

    for subject, items in by_subject.items():
        items.sort(key=lambda x: (x.id, x.slug))
        lines.append(f"## {subject}")
        lines.append("")
        lines.append("| # | Topic Note | Difficulty | Status |")
        lines.append("| :-: | :--- | :-: | :-: |")
        for t in items:
            exists = t.output_path(vault_dir).exists()
            status = "generated" if exists else "pending"
            lines.append(
                f"| {t.id} | [[{t.rel_stem}\\|{t.title}]] | `{t.difficulty}` | `{status}` |"
            )
        lines.append("")

    index_path = vault_dir / "00_Index.md"
    index_path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")

def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Batch-generate a linked Obsidian Markdown vault for 4th-sem Java & DAA."
    )
    parser.add_argument(
        "--syllabus",
        type=Path,
        default=DEFAULT_TOPICS_FILE,
        help="Path to topics JSON or plain-text syllabus file (default: ./topics.json)",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_DIR,
        help="Output Obsidian vault directory (default: ./obsidian_vault)",
    )
    parser.add_argument(
        "--model",
        type=str,
        default=None,
        help="Explicit model ID override (default: auto-discover via client.models.list())",
    )
    parser.add_argument(
        "--list-models",
        action="store_true",
        help="List all model IDs exposed by the gateway and exit",
    )
    parser.add_argument(
        "--subject",
        type=str,
        default=None,
        help="Only generate notes for one subject (e.g., Java or DAA)",
    )
    parser.add_argument(
        "--topic",
        type=str,
        default=None,
        help="Filter topics matching this substring (case-insensitive)",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Generate at most N pending notes (great for testing a single topic first)",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing .md notes instead of resuming/skipping",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Estimate total notes and token usage without calling the API",
    )
    parser.add_argument(
        "--temperature",
        type=float,
        default=0.35,
        help="Sampling temperature (default: 0.35)",
    )
    parser.add_argument(
        "--max-tokens",
        type=int,
        default=2200,
        help="Max completion tokens per note (default: 2200; fits HiDevs 4,000 TPM cap)",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=15.0,
        help="Seconds to pause between notes to respect TPM limits (default: 15.0)",
    )
    return parser.parse_args()


def main() -> int:
    load_dotenv()
    args = parse_args()

    all_topics = load_topics(args.syllabus)
    selected = all_topics
    if args.subject:
        selected = [t for t in selected if t.subject.lower() == args.subject.lower()]
    if args.topic:
        q = args.topic.lower()
        selected = [t for t in selected if q in t.title.lower() or q in t.slug.lower()]

    if not selected:
        print("No matching topics found.")
        return 1

    pending = [
        t for t in selected if args.force or not (t.output_path(args.output).exists() and t.output_path(args.output).stat().st_size > 0)
    ]
    skipped = len(selected) - len(pending)
    if args.limit is not None:
        pending = pending[: max(args.limit, 0)]

    if args.dry_run:
        est_tokens = len(pending) * EST_TOKENS_PER_NOTE
        print("=== DRY RUN (No API Calls Made) ===")
        print(f"Syllabus file : {args.syllabus}")
        print(f"Output vault  : {args.output}")
        print(f"Total matched : {len(selected)} notes")
        print(f"Already exist : {skipped} notes (would skip)")
        print(f"To generate   : {len(pending)} notes")
        print(f"Est. tokens   : ~{est_tokens:,d} tokens (~{EST_TOKENS_PER_NOTE:,d}/note)")
        print("\nNotes queued:")
        for t in pending:
            print(f"  - {t.output_path(args.output)}  ({t.title})")
        return 0

    if not _OPENAI_AVAILABLE:
        print("Error: 'openai' package not installed. Run: pip install -r requirements.txt", file=sys.stderr)
        return 1

    if not args.list_models and not pending:
        print(f"All {len(selected)} matched notes already exist in {args.output}. Use --force to regenerate.")
        write_master_index(args.output, all_topics)
        return 0

    base_url = os.getenv("BASE_URL", DEFAULT_BASE_URL).strip() or DEFAULT_BASE_URL
    ssl_verify = os.getenv("SSL_VERIFY", "true").strip().lower() not in ("0", "false", "no")

    keys: list[tuple[str, str]] = []
    for name in ("HIDEVS_KEY_1", "HIDEVS_KEY_2"):
        val = os.getenv(name, "").strip()
        if val and not val.startswith("your_"):
            keys.append((name, val))

    if not keys:
        print("Error: No valid HIDEVS_KEY_1 / HIDEVS_KEY_2 found in .env.", file=sys.stderr)
        return 1

    rotator = KeyRotator(
        keys=keys,
        base_url=base_url,
        ssl_verify=ssl_verify,
        usage_file=args.output / USAGE_LOG_NAME,
    )

    if args.list_models:
        resp = rotator.current_client.models.list()
        model_ids = sorted(m.id for m in getattr(resp, "data", []) if getattr(m, "id", None))
        print(f"Found {len(model_ids)} models on {base_url}:")
        for mid in model_ids:
            print(f"  - {mid}")
        return 0

    model = discover_model(rotator, args.model)
    print(f"[START] Base URL: {base_url} | Keys loaded: {[k[0] for k in keys]} | Pending: {len(pending)} (Skipped: {skipped})")

    generated_count = 0
    try:
        for idx, topic in enumerate(pending, start=1):
            out_path = topic.output_path(args.output)
            out_path.parent.mkdir(parents=True, exist_ok=True)
            print(f"\n[{idx}/{len(pending)}] Generating {out_path} — {topic.title}")

            markdown = generate_note_with_retry(
                rotator=rotator,
                model=model,
                topic=topic,
                all_topics=all_topics,
                temperature=args.temperature,
                max_tokens=args.max_tokens,
            )
            out_path.write_text(markdown, encoding="utf-8")
            generated_count += 1
            write_master_index(args.output, all_topics)
            if idx < len(pending):
                if len(rotator.keys) > 1:
                    rotator.rotate("round-robin load balancing", mark_exhausted=False)
                if args.delay > 0:
                    time.sleep(args.delay)
    except KeyboardInterrupt:
        print("\n[INTERRUPTED] Progress saved. Re-run the same command to resume.")
    except Exception as exc:
        print(f"\n[ERROR] Stopped early: {exc}", file=sys.stderr)
        write_master_index(args.output, all_topics)
        rotator.print_summary()
        return 1

    write_master_index(args.output, all_topics)
    print(f"\n[DONE] Generated {generated_count} note(s). Master index updated at {args.output / '00_Index.md'}")
    rotator.print_summary()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
