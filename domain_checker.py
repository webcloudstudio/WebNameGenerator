#!/usr/bin/env python3
"""
Domain Name Availability Checker for Niche Dating Sites
Combines words from two lists and checks DNS availability
"""

import socket
import argparse
import sys
from typing import List, Set, Tuple, Dict
from itertools import product


def load_word_list(filename: str) -> Tuple[List[str], Dict[str, bool], Dict[str, bool]]:
    """
    Load words from a CSV file with format: word,condition_flag,positive_flag
    Returns tuple of (word_list, condition_dict, positive_dict)
    """
    try:
        words = []
        condition_flags = {}
        positive_flags = {}
        with open(filename, 'r') as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) >= 3:
                    word = parts[0].strip()
                    is_condition = parts[1].strip().upper() == 'TRUE'
                    is_positive = parts[2].strip().upper() == 'TRUE'
                    words.append(word)
                    condition_flags[word.lower()] = is_condition
                    positive_flags[word.lower()] = is_positive
                elif len(parts) == 2:
                    # Backward compatibility for 2-column format
                    word = parts[0].strip()
                    is_condition = parts[1].strip().upper() == 'TRUE'
                    words.append(word)
                    condition_flags[word.lower()] = is_condition
                    positive_flags[word.lower()] = False
                else:
                    # Fallback for lines without comma
                    words.append(line)
                    condition_flags[line.lower()] = False
                    positive_flags[line.lower()] = False
        return words, condition_flags, positive_flags
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
        sys.exit(1)


def check_domain_availability(domain: str) -> bool:
    """
    Check if a domain is available by attempting DNS resolution.
    Returns True if domain appears available (no DNS record found).
    """
    try:
        socket.gethostbyname(domain)
        return False  # Domain resolves, so it's taken
    except socket.gaierror:
        return True  # Domain doesn't resolve, likely available


def generate_domain_names(list1: List[str], list2: List[str], tlds: List[str],
                         condition1: Dict[str, bool], condition2: Dict[str, bool]) -> List[Tuple[str, str]]:
    """
    Generate all combinations of words from two lists with specified TLDs.
    Only includes combinations where at least one word is marked as condition-related.
    Returns list of tuples: (domain_name, tld)
    """
    domains = []
    for word1, word2 in product(list1, list2):
        # Check if at least one word is condition-related
        is_condition1 = condition1.get(word1.lower(), False)
        is_condition2 = condition2.get(word2.lower(), False)

        if is_condition1 or is_condition2:
            base_name = f"{word1}{word2}".lower()
            for tld in tlds:
                domains.append((base_name, tld))
    return domains


def rate_domain_name(name: str, positive1: Dict[str, bool], positive2: Dict[str, bool]) -> Tuple[int, str]:
    """
    Rate a domain name on a scale of 1-10 based on naming criteria.
    Returns (rating, explanation)
    """
    rating = 10
    reasons = []

    # Length check (ideal: 8-15 characters)
    if len(name) < 6:
        rating -= 1
        reasons.append("too short")
    elif len(name) > 18:
        rating -= 2
        reasons.append("too long")
    elif len(name) > 15:
        rating -= 1
        reasons.append("slightly long")

    # Syllable estimate (harder to program perfectly, using simple heuristic)
    vowels = sum(1 for c in name if c in 'aeiou')
    if vowels > 6:
        rating -= 1
        reasons.append("many syllables")

    # Check for difficult letter combinations
    difficult_combos = ['uu', 'ii', 'aa', 'oo', 'ee']
    if any(combo in name for combo in difficult_combos):
        rating -= 1
        reasons.append("hard to spell")

    # Check if any word in the name is marked as positive
    has_positive = False
    for word, is_positive in {**positive1, **positive2}.items():
        if is_positive and word in name.lower():
            has_positive = True
            break

    if has_positive:
        rating = min(10, rating + 1)
        reasons.append("positive tone")

    explanation = ", ".join(reasons) if reasons else "well-balanced"
    return (max(1, min(10, rating)), explanation)


def main():
    parser = argparse.ArgumentParser(
        description='Check domain name availability for dating site names'
    )
    parser.add_argument(
        '--list1',
        default='words_list1.txt',
        help='First word list file (default: words_list1.txt)'
    )
    parser.add_argument(
        '--list2',
        default='words_list2.txt',
        help='Second word list file (default: words_list2.txt)'
    )
    parser.add_argument(
        '--tlds',
        default='com,net,org',
        help='Comma-separated TLDs to check (default: com,net,org)'
    )
    parser.add_argument(
        '--output',
        help='Output file for available domains (default: print to console)'
    )
    parser.add_argument(
        '--show-all',
        action='store_true',
        help='Show all checked domains, not just available ones'
    )
    parser.add_argument(
        '--rate',
        action='store_true',
        help='Include rating for each domain name'
    )

    args = parser.parse_args()

    # Load word lists
    print(f"Loading word lists...")
    list1, condition1, positive1 = load_word_list(args.list1)
    list2, condition2, positive2 = load_word_list(args.list2)
    tlds = [tld.strip() for tld in args.tlds.split(',')]

    # Count condition and positive words
    condition_count1 = sum(1 for is_condition in condition1.values() if is_condition)
    condition_count2 = sum(1 for is_condition in condition2.values() if is_condition)
    positive_count1 = sum(1 for is_positive in positive1.values() if is_positive)
    positive_count2 = sum(1 for is_positive in positive2.values() if is_positive)

    print(f"Loaded {len(list1)} words from {args.list1} ({condition_count1} condition-related, {positive_count1} positive)")
    print(f"Loaded {len(list2)} words from {args.list2} ({condition_count2} condition-related, {positive_count2} positive)")
    print(f"Checking TLDs: {', '.join(tlds)}")

    # Generate domain names
    domains = generate_domain_names(list1, list2, tlds, condition1, condition2)

    print(f"Generated {len(domains)} domain combinations (filtered to condition-related only)")
    print(f"Total combinations to check: {len(domains)}\n")

    # Check availability
    available_domains = []
    taken_domains = []

    print("Checking domain availability...")
    for i, (base_name, tld) in enumerate(domains, 1):
        full_domain = f"{base_name}.{tld}"
        is_available = check_domain_availability(full_domain)

        if is_available:
            if args.rate:
                rating, explanation = rate_domain_name(base_name, positive1, positive2)
                available_domains.append((full_domain, rating, explanation))
            else:
                available_domains.append((full_domain, None, None))
        else:
            taken_domains.append(full_domain)

        # Progress indicator
        if i % 100 == 0:
            print(f"Checked {i}/{len(domains)} domains...", end='\r')

    print(f"\nCompleted! Checked {len(domains)} domains.\n")

    # Prepare output
    output_lines = []
    output_lines.append("=" * 80)
    output_lines.append(f"AVAILABLE DOMAINS: {len(available_domains)}")
    output_lines.append("=" * 80)

    if available_domains:
        if args.rate:
            # Sort by rating (descending)
            available_domains.sort(key=lambda x: x[1], reverse=True)
            output_lines.append(f"{'Domain':<30} {'Rating':<8} {'Notes'}")
            output_lines.append("-" * 80)
            for domain, rating, explanation in available_domains:
                output_lines.append(f"{domain:<30} {rating}/10     {explanation}")
        else:
            for domain, _, _ in available_domains:
                output_lines.append(domain)
    else:
        output_lines.append("No available domains found.")

    if args.show_all and taken_domains:
        output_lines.append("\n" + "=" * 80)
        output_lines.append(f"TAKEN DOMAINS: {len(taken_domains)}")
        output_lines.append("=" * 80)
        for domain in taken_domains:
            output_lines.append(domain)

    # Output results
    output_text = "\n".join(output_lines)

    if args.output:
        with open(args.output, 'w') as f:
            f.write(output_text)
        print(f"Results written to {args.output}")
    else:
        print(output_text)


if __name__ == "__main__":
    main()
