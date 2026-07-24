"""
CodeAlpha Python Internship - Task 3: Task Automation with Python Scripts
Idea chosen: Extract all email addresses from a .txt file and save them to another file.

Concepts used: os, re, file handling.
"""

import os
import re

EMAIL_PATTERN = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"


def extract_emails_from_file(input_path):
    """Read a text file and return a sorted list of unique email addresses found."""
    if not os.path.isfile(input_path):
        raise FileNotFoundError(f"Input file not found: {input_path}")

    with open(input_path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()

    emails = re.findall(EMAIL_PATTERN, content)
    unique_sorted_emails = sorted(set(emails))
    return unique_sorted_emails


def save_emails_to_file(emails, output_path):
    with open(output_path, "w") as f:
        if emails:
            for email in emails:
                f.write(email + "\n")
        else:
            f.write("No email addresses were found.\n")


def main():
    print("=" * 45)
    print("      EMAIL ADDRESS EXTRACTOR")
    print("=" * 45)

    input_path = input("\nEnter path to the input .txt file: ").strip()
    output_path = input("Enter path for the output file (e.g. extracted_emails.txt): ").strip()

    if not output_path:
        output_path = "extracted_emails.txt"

    try:
        emails = extract_emails_from_file(input_path)
    except FileNotFoundError as e:
        print(f"\nError: {e}")
        return

    save_emails_to_file(emails, output_path)

    print(f"\nFound {len(emails)} unique email address(es).")
    for email in emails:
        print(f"  - {email}")
    print(f"\nResults saved to '{os.path.abspath(output_path)}'")


if __name__ == "__main__":
    main()
