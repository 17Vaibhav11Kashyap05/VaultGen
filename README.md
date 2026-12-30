# VaultGen

A Python CLI tool that batch-generates a complete, cross-linked Obsidian Markdown study vault (Java & Design and Analysis of Algorithms) using any OpenAI-compatible API gateway (Google AI Studio, HiDevs, OpenRouter, etc.).

Built to turn a syllabus JSON/TXT file into exam-ready revision notes with Mermaid diagrams, complexity/comparison tables, annotated code, dry-run traces, 5 viva trap questions, and bidirectional [[WikiLinks]].

## Features

Multi-provider OpenAI-compatible support — works with Google AI Studio (https://generativelanguage.googleapis.com/v1beta/openai/), HiDevs (https://llm.hidevs.xyz/v1), or any custom BASE_URL in .env.

Automatic dual-key rotation & round-robin balancing — alternates between HIDEVS_KEY_1 and HIDEVS_KEY_2 to double effective TPM throughput, rotating automatically on HTTP 401 / 402 / 429 / ExceededBudget.

Rate-limit & truncation safeguards — capped exponential backoff (no infinite loops on shared 429s), configurable --delay, compact prompt budgeting (~720 prompt tokens), and finish_reason == "length" truncation warnings.

Resume / checkpoint support — automatically skips already-generated .md files unless --force is passed, and tracks cumulative token usage per key in .vaultgen_usage.json.

Multi-pass-safe Master MOC (00_Index.md) — deterministically merges existing notes on disk with the current syllabus at zero token cost.

Custom syllabus & dry-run mode — accepts JSON or plain-text syllabi (--syllabus), filters by --subject / --topic / --limit, lists gateway models (--list-models), and estimates token cost (--dry-run).

Screenshot[assets/graph_view.png]

## Project Structure

VaultGen/
├── vaultgen.py          # Main CLI generator
├── topics.json          # 47 topics (22 Java + 25 DAA)
├── .env.example         # Environment template (copy to .env)
├── .gitignore           # Excludes .env, .venv, usage logs
├── requirements.txt     # openai, python-dotenv, httpx
├── assets/
│   └── graph_view.png   # Obsidian Graph View screenshot
├── README.md
└── obsidian_vault/      # Generated output (open this folder in Obsidian)
    ├── 00_Index.md      # Master Map of Content (MOC)
    ├── Java/            # 01_OOP_Pillars.md ... 22_Java_Exam_Coding_Problems.md
    └── DAA/             # 01_Asymptotic_Notation.md ... 25_DAA_Master_Cheat_Sheet.md


## Quick Start (Windows CMD)

git clone https://github.com/17Vaibhav11Kashyap05/VaultGen.git
cd VaultGen
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env


Edit .env with your API key(s):

# Google AI Studio (OpenAI-compatible)
BASE_URL=https://generativelanguage.googleapis.com/v1beta/openai/
HIDEVS_KEY_1=your_api_key_here

# Optional second key for round-robin rotation
#HIDEVS_KEY_2=your_second_api_key_here

# Set to false ONLY if behind an SSL-intercepting campus proxy
SSL_VERIFY=true


# Usage

# 1. Preview queued notes and token estimate (0 API calls)
python vaultgen.py --dry-run

# 2. List available model IDs on your gateway
python vaultgen.py --list-models

# 3. Test with a single note first
python vaultgen.py --limit 1 --model gemini-3.5-flash-lite

# 4. Run the full batch (resumes automatically if interrupted)
python vaultgen.py --syllabus topics.json --model gemini-3.5-flash-lite --delay 5

# 5. Regenerate a single note with a higher token ceiling
python vaultgen.py --topic "15-Puzzle" --model gemini-3.5-flash-lite --max-tokens 4500 --force

# 6. Generate only one subject from an updated topics.json
python vaultgen.py --subject OS --model gemini-3.5-flash-lite --delay 5


Tip for strict 4,000 TPM gateways (e.g., HiDevs): keep --max-tokens 2200 and use --delay 28 with two keys so each key resets its 60-second sliding window between calls.

Opening in Obsidian

Open Obsidian → Open folder as vault → select VaultGen/obsidian_vault (not the outer repo folder).

Open 00_Index.md to navigate all topics.

Press Ctrl+G to explore the linked Graph View.

Note Format (Every Generated File)

YAML frontmatter (tags, subject, semester: 4, difficulty, status: draft)

Crisp exam-revision concept summary

Mermaid diagram (flowchart, sequenceDiagram, or classDiagram)

Complexity table (Best / Average / Worst) or Java comparison table

Annotated code example (Java; pseudocode + Java/Python for DAA)

Worked execution / dry-run trace

5 Viva Trap Questions with concise answers

Related Topics with [[WikiLinks]]
