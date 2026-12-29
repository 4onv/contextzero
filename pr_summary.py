"""Run python3 pr_summary.py previous.log sample.log > summary.md"""
import argparse
from pathlib import Path

from contextzero import _read_bytes, compare_logs, decode_log, render_markdown as render


def read_log(path):
    with path.open("rb") as stream:
        return decode_log(_read_bytes(stream))


def main():
    parser = argparse.ArgumentParser(description="Compare logs as a Markdown table.")
    parser.add_argument("before", type=Path)
    parser.add_argument("after", type=Path)
    parser.add_argument("--fail-on-increase", action="store_true",
                        help="Exit 1 if any diagnostic count increases.")
    args = parser.parse_args()
    try:
        changes = compare_logs(read_log(args.before), read_log(args.after))
    except (OSError, ValueError):
        parser.error("Cannot compare logs. Check access, encoding, size and code count.")
    print(render(changes))
    return int(args.fail_on_increase and any(row["delta"] > 0 for row in changes))


if __name__ == "__main__":
    raise SystemExit(main())
