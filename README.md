# WebNameGenerator

A Python-based domain name generator and availability checker that helps you discover available domain names through smart word combinations and DNS verification.

## Overview

WebNameGenerator helps you discover available domain names by:
- Combining words from customizable lists to create meaningful domain names
- Filtering combinations based on custom criteria (condition flags)
- Checking DNS availability for multiple TLDs (.com, .net, .org, etc.)
- Rating domain names based on quality criteria (length, spelling, positive tone)
- Outputting a prioritized list of available domains

## Features

- **Smart Word Combinations**: Generates domain names following proven naming patterns
- **Custom Filtering**: Filter combinations using condition flags to ensure relevance
- **Positive Word Boost**: Prioritizes domains with welcoming, positive language
- **DNS Availability Check**: Verifies domain availability via DNS lookup
- **Quality Rating**: Scores domains on readability, length, and tone
- **Flexible Configuration**: Customizable word lists, TLDs, and output formats

## Installation

### Prerequisites
- Python 3.7 or higher

### Setup

1. Clone the repository:
```bash
git clone git@github.com:webcloudstudio/WebNameGenerator.git
cd WebNameGenerator
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Run the domain checker with default settings:
```bash
python webnamegenerator.py
```

This will:
- Load words from `words_list1.txt` and `words_list2.txt`
- Check combinations for .com, .net, and .org domains
- Display available domains with ratings

### Command-Line Options

```bash
# Use custom word lists
python webnamegenerator.py --list1 custom_words1.txt --list2 custom_words2.txt

# Check specific TLDs only
python webnamegenerator.py --tlds com,net

# Output results to a file
python webnamegenerator.py --output available_domains.txt

# Show all checked domains (not just available ones)
python webnamegenerator.py --show-all

# Include quality ratings for each domain
python webnamegenerator.py --rate
```

### Example Output

```
Loaded 25 words from words_list1.txt (10 condition-related, 12 positive)
Loaded 28 words from words_list2.txt (8 condition-related, 14 positive)
Checking TLDs: com, net, org
Generated 420 domain combinations (filtered to condition-related only)

Checking domain availability...
Completed! Checked 420 domains.

================================================================================
AVAILABLE DOMAINS: 15
================================================================================
Domain                         Rating   Notes
--------------------------------------------------------------------------------
safehearts.com                 10/10    positive tone
connectcircle.net              9/10     positive tone
careconnect.com                10/10    positive tone
truecommunity.org              9/10     slightly long, positive tone
...
```

## Word List Format

Word lists use CSV format with three columns:
```
word,condition_flag,positive_flag
```

- **word**: The actual word to use in domain generation
- **condition_flag**: TRUE if word should be prioritized/required in combinations
- **positive_flag**: TRUE if word conveys warmth, safety, or optimism (gets +1 rating boost)

### Example Word List (words_list1.txt)
```
Connect,TRUE,TRUE
Safe,TRUE,TRUE
Meet,FALSE,TRUE
Find,FALSE,FALSE
Care,TRUE,TRUE
Support,TRUE,TRUE
```

### Condition Words
Words marked as condition-related (TRUE in column 2) are prioritized for generating relevant domain combinations. The generator ensures at least one word in each combination is marked as a condition word.

### Positive Words
Words marked as positive (TRUE in column 3) get a +1 rating boost:
- Emotion words: True, Safe, Hope, Care
- Connection words: Hearts, Souls, Connect, Bond
- Uplifting words: Light, Spark, Glow, Wings

## How It Works

### 1. Word Loading
The script loads words from CSV files with condition and positive flags.

### 2. Combination Generation
Only generates combinations where **at least one word is condition-related**:
- ✅ "ConnectHearts" (Connect=TRUE + Hearts=FALSE)
- ✅ "SafeCircle" (Safe=TRUE + Circle=TRUE)
- ❌ "MeetSingles" (both FALSE - filtered out)

This ensures you get focused, relevant domain names rather than all possible combinations.

### 3. DNS Checking
For each combination, the script:
1. Attempts DNS resolution for domain+TLD
2. If resolution fails → domain is likely available
3. If resolution succeeds → domain is registered

**Note**: DNS results indicate probable availability. Always verify with domain registrars before purchase.

### 4. Quality Rating
Domains are rated 1-10 based on:
- **Length**: 8-15 characters ideal
- **Spelling**: No difficult letter combinations (aa, oo, ii, etc.)
- **Syllables**: Fewer syllables preferred
- **Positive Tone**: +1 bonus for positive words

## Naming Patterns

The generator follows proven naming conventions:

| Pattern | Example | Description |
|---------|---------|-------------|
| [action][target] | MeetFriends | Action-oriented |
| [emotion][place] | HappyHearts | Emotion-focused |
| [quality][community] | TrueCommunity | Quality-affirming |
| [support][connection] | CareConnect | Support-focused |

### Design Principles
- Keep names short (2-3 syllables)
- Easy to spell and remember
- Positive, welcoming tone
- Professional and memorable

## Project Structure

```
WebNameGenerator/
├── webnamegenerator.py    # Main script
├── words_list1.txt         # First word list (actions, emotions)
├── words_list2.txt         # Second word list (targets, communities)
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── LICENSE                # GPL-2.0 License
└── CLAUDE.md              # Developer guidance for Claude Code
```

## Contributing

Contributions are welcome! Areas for improvement:
- Additional word lists for different industries
- Support for more TLDs
- Better rating algorithms
- WHOIS integration for definitive availability checking
- Domain price comparison across registrars

## License

This project is licensed under the GNU General Public License v2.0 - see the [LICENSE](LICENSE) file for details.

## Disclaimer

This tool checks DNS availability only. Always verify domain availability through official domain registrars before attempting to purchase. The availability status provided by this tool is not guaranteed to be accurate.

## Support

For issues, questions, or contributions:
- Open an issue on [GitHub](https://github.com/webcloudstudio/WebNameGenerator/issues)
- Submit a pull request with improvements

## Author

A flexible domain name generator for discovering available domains across any industry or niche.
