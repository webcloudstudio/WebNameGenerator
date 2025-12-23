# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Python-based domain name generator and availability checker for niche dating sites. The tool:
- Combines words from two lists to generate potential domain names
- Appends TLD suffixes (.com, .net, .org)
- Performs DNS lookups to check availability
- Outputs a list of available domain names

## Development Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the domain checker
python domain_checker.py

# Run with custom word lists
python domain_checker.py --list1 custom_words1.txt --list2 custom_words2.txt

# Check only specific TLDs
python domain_checker.py --tlds com,net

# Output to file
python domain_checker.py --output available_domains.txt
```

## Architecture

### Core Components

- `domain_checker.py`: Main script that orchestrates the domain checking process
  - Loads word lists from text files
  - Generates combinations following naming patterns: [action/emotion][target/place]
  - Performs DNS lookups using `socket.gethostbyname()` or `dnspython` library
  - Filters and outputs available domains

- `words_list1.txt`: First word list (actions, emotions, positive attributes)
  - Format: `word,condition_flag,positive_flag` where flags are TRUE or FALSE
  - Examples: Positive,TRUE,TRUE | Safe,TRUE,FALSE | Meet,FALSE,TRUE | Find,FALSE,FALSE
  - Condition words (10): True, Real, Safe, Care, Open, Share, Herpes, HSV, Aids, Positive, Status, Support
  - Positive words (12): Meet, Date, True, Real, Deep, Rich, Prime, Elite, Best, Top, First, Share, Connect, Connection, Positive, Support

- `words_list2.txt`: Second word list (targets, places, concepts, communities)
  - Format: `word,condition_flag,positive_flag` where flags are TRUE or FALSE
  - Examples: Community,TRUE,TRUE | Herpes,TRUE,FALSE | Hearts,FALSE,TRUE | Singles,FALSE,FALSE
  - Condition words (8): Circle, Zone, Hub, Herpes, HSV, Aids, Community, Support, Safe
  - Positive words (14): Hearts, Circle, Connect, Bonds, Friends, Souls, Flow, Spark, Glow, Light, Wings, Hope, Community, Support, Safe

### Naming Patterns

The generator follows proven dating site naming conventions:
- **[action][target]**: MeetSingles, FindLove, DateLocal
- **[emotion][place]**: HappyHearts, TrueConnection
- **[community][purpose]**: SafeCircle, RealMatch

Design principles:
- Keep names short (2-3 syllables)
- Easy to spell and remember
- Positive, welcoming tone
- Avoid stigmatizing language

### Condition Word Filtering

The script only generates domains where **at least one word is marked as condition-related** (TRUE in column 2):
- Ensures relevance to HIV/AIDS/Herpes/HSV communities
- Filters out generic combinations like "MeetSingles" or "FindMates"
- Allows combinations like "PositiveHearts" (Positive=TRUE + Hearts=FALSE) or "SafeCircle" (Safe=TRUE + Circle=TRUE)
- Condition words include: medical terms (Herpes, HSV, Aids), status-related (Positive, Status), and support-related (Safe, Care, Open, Share, Circle, Zone, Hub, Community, Support)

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
