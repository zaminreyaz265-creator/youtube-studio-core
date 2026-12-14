#!/usr/bin/env python3
"""Practical metadata checks for a YouTube Short. This is not a virality predictor."""
import argparse
import re
import sys

def main():
    parser = argparse.ArgumentParser(description="Check a YouTube Shorts title, description and tags.")
    parser.add_argument("--title", required=True)
    parser.add_argument("--description", default="")
    parser.add_argument("--tags", default="", help="Comma-separated tags")
    args = parser.parse_args()

    title = args.title.strip()
    description = args.description.strip()
    tags = [t.strip() for t in args.tags.split(",") if t.strip()]
    hashtags = re.findall(r"(?<!\w)#([A-Za-z0-9_]+)", description)

    errors = []
    warnings = []
    checks = []

    if not title:
        errors.append("Title is empty.")
    elif len(title) > 100:
        errors.append(f"Title is {len(title)} characters; YouTube titles must be 100 characters or fewer.")
    else:
        checks.append(f"Title length: {len(title)}/100 characters.")

    if len(title) > 70:
        warnings.append("Title is long; check how the important words appear on a phone.")
    if title and title.isupper() and len(title) > 12:
        warnings.append("Title is entirely uppercase; use emphasis sparingly.")

    if len(description) > 5000:
        errors.append(f"Description is {len(description)} characters; shorten it.")
    else:
        checks.append(f"Description length: {len(description)}/5000 characters.")

    first_lines = [line.strip() for line in description.splitlines() if line.strip()]
    if not first_lines:
        warnings.append("Description is empty; add one or two useful opening lines.")
    elif len(first_lines[0]) < 20:
        warnings.append("First description line is very short; make the story/topic clear immediately.")

    if len(hashtags) > 3:
        warnings.append(f"{len(hashtags)} hashtags found; use only a few highly relevant hashtags.")
    else:
        checks.append(f"Hashtags found: {len(hashtags)}.")

    if len(tags) > 15:
        warnings.append(f"{len(tags)} tags supplied; remove repetitive or unrelated tags.")
    else:
        checks.append(f"Tags supplied: {len(tags)}.")

    if len({t.lower() for t in tags}) != len(tags):
        warnings.append("Duplicate tags found; remove duplicates.")

    print("TOWNVERSE SHORTS PACKAGE CHECK")
    for item in checks:
        print(f"PASS  {item}")
    for item in warnings:
        print(f"WARN  {item}")
    for item in errors:
        print(f"FAIL  {item}")

    if errors:
        print("\nResult: fix the errors before upload.")
        return 1
    print("\nResult: basic checks passed. Review story accuracy and the finished video manually.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
