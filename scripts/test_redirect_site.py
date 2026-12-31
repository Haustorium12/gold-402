#!/usr/bin/env python3
"""
test_redirect_site.py -- a 402 only counts if it was answered on the entry's site.

The same-site rule (submit_check.py, "THE DOOR WE KNOCK MUST BE THE DOOR WE LIST")
compares the url the gate is about to knock with the link on the entry line. The
probe then follows redirects, so a url on the entry's site that redirects to
another operator's live 402 passed: the 402 came from a site the PR does not list.
These cases check where the 402 was actually answered, after redirects.

Two loopback addresses stand in for two operators (as in test_safe_open.py), so
this needs 127.0.0.2 to be loopback (Linux). Run:
    python3 scripts/test_redirect_site.py
"""

import http.server
import json
import os
import sys
import tempfile
import threading

sys.path.insert(0, __file__.rsplit("/", 1)[0])
import submit_check  # noqa: E402

submit_check._blocked_ip = lambda ip: ip not in ("127.0.0.1", "127.0.0.2")
submit_check.is_private_ip = lambda h: (False, None)
P1, P2 = 8951, 8952
A = f"http://127.0.0.1:{P1}"      # site "127.0.0.1" -- the operator being listed
B = f"http://127.0.0.2:{P2}"      # site "127.0.0.2" -- somebody else


class _A(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def _go(self, code, location=None, body=b""):
        self.send_response(code)
        if location:
            self.send_header("Location", location)
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        if self.path == "/moved":              # entry's site, sends you elsewhere
            return self._go(302, f"{B}/live")
        if self.path == "/hop":                # redirect that stays on the site
            return self._go(302, f"{A}/live")
        if self.path == "/live":
            return self._go(402)
        if self.path == "/.well-known/x402":
            return self._go(200, body=json.dumps({"resources": [f"{A}/moved"]}).encode())
        if self.path == "/.well-known/x402/mixed":
            return self._go(200, body=json.dumps(
                {"resources": [f"{A}/moved", f"{A}/live"]}).encode())
        self._go(404)

    do_POST = do_GET


class _B(http.server.BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def do_GET(self):
        self.send_response(402 if self.path == "/live" else 404)
        self.end_headers()

    do_POST = do_GET


def gate(url, entry):
    """Run submit_check.main() in-process; return (result, reason)."""
    d = tempfile.mkdtemp()
    old = os.getcwd()
    os.chdir(d)
    sys.argv = ["submit_check.py", url, "", "service"]
    if entry:
        os.environ["ENTRY_URL"] = entry
    try:
        submit_check.main()
    except SystemExit:
        pass
    finally:
        os.chdir(old)
        os.environ.pop("ENTRY_URL", None)
    r = json.load(open(os.path.join(d, "submit_result.json")))
    return r["result"], r["reason"]


CASES = [
    ("entry-site url redirecting to another site's 402 is not a pass",
     f"{A}/moved", f"{A}/listed", "review"),
    ("redirect that stays on the entry's site still passes",
     f"{A}/hop", f"{A}/listed", "pass"),
    ("a direct 402 on the entry's site still passes",
     f"{A}/live", f"{A}/listed", "pass"),
    ("no entry line (edit PRs) -> unchanged, PASS",
     f"{A}/moved", "", "pass"),
    ("manifest door that redirects to another site's 402 is not a pass",
     f"{A}/.well-known/x402", f"{A}/listed", "review"),
    ("manifest with an off-site redirect and a real door still passes",
     f"{A}/.well-known/x402/mixed", f"{A}/listed", "pass"),
]


def main():
    servers = [http.server.HTTPServer(("127.0.0.1", P1), _A),
               http.server.HTTPServer(("127.0.0.2", P2), _B)]
    for s in servers:
        threading.Thread(target=s.serve_forever, daemon=True).start()
    fails = 0
    try:
        for name, url, entry, want in CASES:
            got, why = gate(url, entry)
            ok = got == want
            fails += not ok
            print(f"{'PASS' if ok else 'FAIL'}  {name}" + ("" if ok else f"\n      got {got}: {why}"))
    finally:
        for s in servers:
            s.shutdown()
    print(f"\n{len(CASES) - fails}/{len(CASES)} passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
