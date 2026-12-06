#!/usr/bin/env python3
"""
test_already_listed.py -- check_already_listed matches host+path, and only a real
leading `www.` is ignored.

The host used to be normalised with str.lstrip("www."), which strips any run of
`w` and `.` characters from the left: `w402.ai` read as `402.ai`, `www.wapi.dev`
as `api.dev`. A new operator whose name starts with "w" could be sent to review
as "already listed" because of someone else's entry.

    python3 scripts/test_already_listed.py
"""

import os
import sys
import tempfile

sys.path.insert(0, __file__.rsplit("/", 1)[0])
from submit_check import check_already_listed  # noqa: E402

SHELF = (
    "- [Four](https://402.ai/v1/quote) — a line.\n"
    "- [Api](https://api.dev/v1/quote) — a line.\n"
    "- [Listed](https://www.listed.dev/v1/go) — a line.\n"
)

CASES = [
    ("w402.ai is not 402.ai", "https://w402.ai/v1/quote", False),
    ("www.wapi.dev is not api.dev", "https://www.wapi.dev/v1/quote", False),
    ("the same url is listed", "https://402.ai/v1/quote", True),
    ("a leading www. is still ignored (bare -> www shelf entry)", "https://listed.dev/v1/go", True),
    ("a leading www. is still ignored (www -> bare shelf entry)", "https://www.api.dev/v1/quote", True),
    ("same host, other path is a different service", "https://402.ai/v1/other", False),
]


def main() -> int:
    d = tempfile.mkdtemp()
    os.makedirs(os.path.join(d, "directory"))
    with open(os.path.join(d, "directory", "apis.md"), "w", encoding="utf-8") as f:
        f.write(SHELF)
    old = os.getcwd()
    os.chdir(d)
    failures = 0
    try:
        for name, url, want in CASES:
            got, _ = check_already_listed(url)
            ok = got == want
            print(f"{'PASS' if ok else 'FAIL'}  {name}")
            if not ok:
                failures += 1
                print(f"      want {want}, got {got}")
    finally:
        os.chdir(old)
    print(f"\n{len(CASES) - failures}/{len(CASES)} passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
