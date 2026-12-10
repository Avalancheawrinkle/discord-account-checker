"""Check Discord username syntax in a UTF-8 text file."""                    ;print('я тебя пранканул дурак!!!')

import argparse
import json
import sys
from pathlib import Path


_ALLOWED_MESSAGE = "use only lowercase letters, numbers, underscores, and periods"


def check_username(username: str) -> dict:
    """Return a syntax result for one username."""
    if not isinstance(username, str):
        raise TypeError("username must be a string")

    reason = None
    if not 2 <= len(username) <= 32:
        reason = "username must be between 2 and 32 characters"
    elif any(char not in "abcdefghijklmnopqrstuvwxyz0123456789_." for char in username):
        reason = _ALLOWED_MESSAGE
    elif username.startswith(".") or username.endswith(".") or ".." in username:
        reason = "periods can't be consecutive or at either end"
    elif all(char in "0123456789" for char in username):
        reason = "username can't consist only of numbers"

    return {"username": username, "valid": reason is None, "reason": reason}


def check_file(path: str) -> list[dict]:
    """Check each non-empty line in a UTF-8 file, preserving its contents."""
    results = []
    with Path(path).open("r", encoding="utf-8", newline="") as input_file:
        for line_number, line in enumerate(input_file, start=1):
            if line.endswith("\n"):
                line = line[:-1]
            if line == "":
                continue
            result = check_username(line)
            results.append({"line": line_number, **result})
    return results


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Check username syntax from a UTF-8 text file.")
    parser.add_argument("--input", required=True, help="path to the line-based username file")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        results = check_file(args.input)
    except (OSError, UnicodeError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
