"""Read a network device log and show what needs attention.

Usage: python log_checker.py sample.log --level 3
"""
import argparse
import re
from collections import Counter

# Cisco-style severity levels: the lower the number, the more serious.
SEVERITY = {
    0: "Emergency", 1: "Alert", 2: "Critical", 3: "Error",
    4: "Warning", 5: "Notice", 6: "Info", 7: "Debug",
}

# Example line:
# 2026-12-16 09:14:02 R1 %LINK-3-UPDOWN: Interface Gi0/1, changed state to down
LINE = re.compile(
    r"(?P<time>\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) "
    r"(?P<device>\S+) "
    r"%(?P<source>\w+)-(?P<level>[0-7])-(?P<event>\w+): "
    r"(?P<message>.+)"
)


def parse_line(line):
    """Turn one log line into a dictionary, or None if it doesn't match."""
    match = LINE.match(line.strip())
    if not match:
        return None
    entry = match.groupdict()
    entry["level"] = int(entry["level"])
    return entry


def read_log(path):
    """Return the parsed entries and how many lines could not be read."""
    entries, skipped = [], 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            if not line.strip():
                continue
            entry = parse_line(line)
            if entry:
                entries.append(entry)
            else:
                skipped += 1
    return entries, skipped


def find_problems(entries, level=3):
    """Keep entries that are at least as serious as the given level."""
    return [entry for entry in entries if entry["level"] <= level]


def print_report(entries, skipped, level):
    problems = find_problems(entries, level)
    print(f"Lines read: {len(entries)}  Skipped: {skipped}")

    print("\nBy severity")
    for number, count in sorted(Counter(e["level"] for e in entries).items()):
        print(f"  {SEVERITY[number]:<10} {count}")

    print(f"\nProblems (level {level} or more serious): {len(problems)}")
    for e in problems:
        print(f"  {e['time']}  {e['device']:<4} {SEVERITY[e['level']]:<9} {e['message']}")

    if problems:
        device, count = Counter(e["device"] for e in problems).most_common(1)[0]
        print(f"\nCheck first: {device} ({count} problems)")


def main():
    parser = argparse.ArgumentParser(description="Check a network device log.")
    parser.add_argument("file", help="path to the log file")
    parser.add_argument("--level", type=int, default=3, choices=range(8),
                        help="show this severity and anything more serious (default: 3)")
    args = parser.parse_args()
    try:
        entries, skipped = read_log(args.file)
    except FileNotFoundError:
        parser.error(f"file not found: {args.file}")
    print_report(entries, skipped, args.level)


if __name__ == "__main__":
    main()
