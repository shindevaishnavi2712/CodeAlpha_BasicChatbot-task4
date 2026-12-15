"""
CodeAlpha Python Programming Internship - Task 3
Task Automation: Extract email addresses from a text file.

How it works:
1. Reads input.txt
2. Finds email addresses using a regular expression
3. Removes duplicate addresses while preserving their order
4. Saves the results to emails.txt
"""

import re
from pathlib import Path

INPUT_FILE = Path("input.txt")
OUTPUT_FILE = Path("emails.txt")

def extract_emails(text):
    """Return unique email addresses found in text."""
    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"
    found = re.findall(pattern, text)

    # Remove duplicates but keep the original order.
    unique_emails = list(dict.fromkeys(email.lower() for email in found))
    return unique_emails

def main():
    if not INPUT_FILE.exists():
        print("Error: input.txt was not found.")
        print("Create input.txt in the same folder and run again.")
        return

    text = INPUT_FILE.read_text(encoding="utf-8")
    emails = extract_emails(text)

    OUTPUT_FILE.write_text(
        "\n".join(emails) if emails else "No email addresses found.",
        encoding="utf-8"
    )

    print("===== EMAIL EXTRACTOR =====")
    print(f"Input file: {INPUT_FILE}")
    print(f"Email addresses found: {len(emails)}")
    for number, email in enumerate(emails, start=1):
        print(f"{number}. {email}")
    print(f"\nSaved results to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
