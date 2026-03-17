# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python-based domain name generator and availability checker. The tool:
- Combines words from two lists to generate potential domain names
- Appends TLD suffixes (.com, .net, .org)
- Performs DNS lookups to check availability
- Outputs a list of available domain names

## Architecture

### Core Components

- `webnamegenerator.py`: Main script that orchestrates the domain checking process
  - Loads word lists from text files
  - Generates combinations following naming patterns: [action/emotion][target/place]
  - Performs DNS lookups using `socket.gethostbyname()` or `dnspython` library
  - Filters and outputs available domains

- `words_list1.txt`: First word list (actions, emotions, positive attributes)
  - Format: `word,condition_flag,positive_flag` where flags are TRUE or FALSE
  - Examples: Connect,TRUE,TRUE | Safe,TRUE,FALSE | Meet,FALSE,TRUE | Find,FALSE,FALSE
  - Condition words are marked TRUE in column 2
  - Positive words are marked TRUE in column 3

- `words_list2.txt`: Second word list (targets, places, concepts, communities)
  - Format: `word,condition_flag,positive_flag` where flags are TRUE or FALSE
  - Examples: Community,TRUE,TRUE | Circle,TRUE,FALSE | Hearts,FALSE,TRUE | Singles,FALSE,FALSE
  - Condition words are marked TRUE in column 2
  - Positive words are marked TRUE in column 3

### Naming Patterns

The generator follows proven naming conventions:
- **[action][target]**: MeetFriends, FindMatch, ConnectCircle
- **[emotion][place]**: HappyHearts, TrueConnection
- **[quality][community]**: SafeCircle, RealMatch

Design principles:
- Keep names short (2-3 syllables)
- Easy to spell and remember
- Positive, welcoming tone
- Professional and memorable

### Condition Word Filtering

The script only generates domains where **at least one word is marked as condition-related** (TRUE in column 2):
- Ensures focused, relevant domain combinations
- Filters out generic combinations where both words are non-condition words
- Allows combinations like "ConnectHearts" (Connect=TRUE + Hearts=FALSE) or "SafeCircle" (Safe=TRUE + Circle=TRUE)
- Condition words are user-defined based on their specific use case

### Positive Word Rating Boost

Words marked as positive in the CSV get a +1 rating boost:
- Positive words convey warmth, safety, and optimism
- Examples: True, Safe, Hope, Care, Hearts, Souls, Light
- Domain names containing positive words score higher (e.g., "SafeHearts" gets +1 for "Safe" and "Hearts")
- Used in the rating algorithm to identify higher-quality domain names

### DNS Checking Logic

The script checks domain availability by:
1. Loads words with condition and positive flags from CSV format
2. Generates only combinations where word1 OR word2 is condition-related
3. Attempts DNS resolution for each domain+TLD combination
4. If resolution fails (socket.gaierror), domain is likely available
5. If resolution succeeds, domain is registered
6. Results are cached to avoid duplicate lookups

Note: DNS lookup results indicate probable availability but should be verified with domain registrars before purchase.

## Dev Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the domain checker
python webnamegenerator.py

# Run with custom word lists
python webnamegenerator.py --list1 custom_words1.txt --list2 custom_words2.txt

# Check only specific TLDs
python webnamegenerator.py --tlds com,net

# Output to file
python webnamegenerator.py --output available_domains.txt
```

## Service Endpoints
<!-- CLI tool — no web server -->

## Bookmarks
### Code
- [GitHub Repo](https://github.com/webcloudstudio/UrlFinder)
# CLAUDE_RULES_START

# DEFAULT DEVELOPMENT RULES

**Version:** 2026-03-16.1

Full specification: `Specifications/CLAUDE_RULES.md`. This condensed version covers agent behavior only.

---

## Git Workflow

1. Commit immediately after completing a task with no errors.
2. Commit messages: descriptive text, no "Claude"/"Anthropic"/"AI" mentions.
3. DO NOT push — local commits only.
4. NO co-authored-by lines.

Web server changes: print "No restart needed — browser refresh is enough." (templates/CSS/static only) or "Restart required — `./bin/start.sh`." (Python/JS server files).

---

## Project Layout

```
ProjectName/
  METADATA.md       Identity (name, port, status, stack, etc.)
  AGENTS.md         AI context: dev commands, endpoints, architecture
  CLAUDE.md         Contains only: @AGENTS.md
  .env.sample       Required env vars (committed)
  .env              Actual env vars (never committed)
  bin/              All executable scripts
    common.sh       Shared functions — sourced by all bash scripts
    common.py       Shared OperationContext — imported by Python scripts
  doc/              Generated documentation
  logs/             Log files (gitignored)
  data/             Persistent data
  tests/            Test suite
```

---

## Scripts (`bin/`)

All scripts live in `bin/` — bash (`.sh`) or Python (`.py`). The `# CommandCenter Operation` marker in the first 20 lines registers a script with the platform.

**Standard script names** (only create what the project needs):

| Script | Purpose |
|--------|---------|
| `bin/start.sh` | Start service — service projects only |
| `bin/stop.sh` | Stop service — service projects only |
| `bin/build.sh` | Build / compile / package |
| `bin/daily.sh` | Daily maintenance |
| `bin/weekly.sh` | Weekly maintenance |
| `bin/build_documentation.sh` | Generate doc/ output |
| `bin/deploy.sh` | Deploy to environment |

**Bash** — source `common.sh` then add functionality:

```bash
#!/bin/bash
# CommandCenter Operation
# Category: service
source "$(cd "$(dirname "$0")" && pwd)/common.sh"

# your start command — use $PORT for the service port
# e.g. Flask: export FLASK_DEBUG=1 && flask run --port "$PORT"
```

`common.sh` handles everything: `SCRIPT_NAME`, `PROJECT_DIR`, `cd`, `PROJECT_NAME`, `PORT`, venv activation, `.secrets`/`.env` loading, timestamped log file, SIGTERM trap, and the `[$PROJECT_NAME] Starting:` message. Use `$PORT` as the service port — never hardcode a port number. Override the trap after sourcing if the script needs custom cleanup.

**Python** — import `common.py` then add functionality:

```python
#!/usr/bin/env python3
# CommandCenter Operation
# Category: maintenance
import sys, os; sys.path.insert(0, os.path.dirname(__file__)); from common import op

def main(ctx):
    # ctx.project_name, ctx.port, ctx.logger available — use ctx.port as the service port
    pass

if __name__ == '__main__':
    op(__file__).run(main)
```

`op(__file__).run(main)` handles the same concerns as `common.sh`: path setup, METADATA.md parsing, env loading, logging, SIGTERM, and status messages.

Use Linux line endings (no `\r`). Run `chmod +x bin/*.sh`.

---

## METADATA.md

**Authoritative source for project identity.** Always read `name`, `display_name`, `short_description`, and `git_repo` from this file — never infer them from directory names. Present in every set-up project.

Key-value format (not YAML):

```
# AUTHORITATIVE PROJECT METADATA - THE FIELDS IN THIS FILE SHOULD BE CURRENT

name: MyProject                              # machine slug, matches directory name
display_name: My Project                     # human-readable name for UI/display
git_repo: https://github.com/org/MyProject   # full HTTPS URL, for links only
port: 8000                                   # omit if not a service
short_description: One sentence.             # shown in dashboards and indexes
health: /health                              # omit if not a service
status: PROTOTYPE                            # IDEA|PROTOTYPE|ACTIVE|PRODUCTION|ARCHIVED
stack: Python/Flask/SQLite                   # slash-separated, used by generate_prompt.sh
version: 2026-03-16.1                        # YYYY-MM-DD.N, increment on releases
updated: 20260316_120000                     # set automatically by platform scripts
```

`port`, `health`, `stack`, and `status` are platform fields — managed by GAME and platform scripts, not needed for day-to-day agent work. `git_repo` SSH remotes are normalised to HTTPS automatically.

---

## AGENTS.md Required Sections

```markdown
## Dev Commands
- Start: `./bin/start.sh`   # service projects only
- Stop: `./bin/stop.sh`     # service projects only
- Test: `./bin/test.sh`     # if tests exist

## Service Endpoints        # omit if not a service
- Local: http://localhost:PORT

## Bookmarks
- [Documentation](doc/index.html)
```

Only include commands and endpoints that actually exist for the project.

# CLAUDE_RULES_END
