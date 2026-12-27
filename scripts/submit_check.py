# scripts/submit_check.py
# Gold-402: submission gate
# Called by the submit.yml GitHub Action when a PR is opened.
# Usage: python scripts/submit_check.py <url> [<example_request_body>] [<mode>]
# Exit 0 = pass. Exit 1 = fail (labelled gate-failed; never auto-closed).
#
# TWO MODES, because CONTRIBUTING.md has always had two acceptance rules and
# this script only ever implemented one (fixed 2026-09-05, found on PR #183):
#
#   service  (default) -- an API, MCP server, facilitator, anything with a live
#                         payable endpoint. Must answer HTTP 402. POST probe.
#   resource            -- a library, framework, or learning/community resource
#                         with no payable endpoint of its own. Must be publicly
#                         reachable. GET probe, 2xx/3xx passes, 402 is NOT
#                         required and is not expected.
#
# A MANIFEST IS A DOOR TOO (added 2026-09-05, found on PR #185)
# CONTRIBUTING.md says it twice -- acceptance is "a valid HTTP 402 challenge ...
# or serves a valid x402 manifest", and the ask is "the endpoint itself, or a
# /.well-known/x402 manifest that points at it". This script only implemented the
# first half, so a submitter who gave us the manifest we asked for was told their
# service returned 2xx instead of 402. Service mode now follows a manifest to the
# resources it declares and knocks one of THOSE for 402 -- the manifest is never
# taken on trust, it is only a map to the door.
#
# Mode is chosen by the workflow from the shelf files the PR touches, never by
# anything the submitter writes -- a submitter cannot talk their way into the
# looser mode, they can only put their entry on a shelf a human then reads.
# SSRF protection baked in -- private IPs are rejected before any request, and the
# address actually connected to is checked again on every hop, redirects included.
#
# Example request body (optional, single-line JSON): endpoints that validate
# request parameters BEFORE issuing the 402 challenge (e.g. OpenAI-compatible
# APIs) cannot answer an empty-body probe with 402. When the PR body includes
# an `Example: {...}` line, this script probes with that body instead of `{}`.

import ipaddress
import http.client
import json
import os
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from extract_url import same_site, site  # noqa: E402

USER_AGENT    = "Gold-402-Verifier/1.0 (https://24klabs.ai/gold-402)"
PROBE_TIMEOUT = 10

PRIVATE_RANGES = [
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("169.254.0.0/16"),
    ipaddress.ip_network("0.0.0.0/8"),
    ipaddress.ip_network("::1/128"),
    ipaddress.ip_network("fc00::/7"),
    ipaddress.ip_network("fe80::/10"),
]


def fail(reason):
    print(f"FAIL: {reason}")
    # Write result for GitHub Actions to pick up
    with open("submit_result.json", "w") as f:
        json.dump({"result": "fail", "reason": reason}, f)
    sys.exit(1)


def review(reason):
    """Yellow: a trip on OUR side, not the submitter's fault. The PR is not
    failed; it waits for a maintainer to knock by hand."""
    print(f"REVIEW: {reason}")
    with open("submit_result.json", "w") as f:
        json.dump({"result": "review", "reason": reason}, f)
    sys.exit(0)


def ok(reason):
    print(f"PASS: {reason}")
    with open("submit_result.json", "w") as f:
        json.dump({"result": "pass", "reason": reason}, f)
    sys.exit(0)


def is_private_ip(hostname):
    try:
        addr_info = socket.getaddrinfo(hostname, None)
        for _, _, _, _, sockaddr in addr_info:
            ip_str = sockaddr[0]
            ip_obj = ipaddress.ip_address(ip_str)
            for net in PRIVATE_RANGES:
                if ip_obj in net:
                    return True, ip_str
        return False, None
    except Exception as e:
        return True, str(e)


# --- the one door every request goes through -------------------------------------
# The hostname check above looks at the address a URL names. A stranger's server can
# answer with a redirect to somewhere else, and a hostname can resolve differently the
# second time. So the check that matters is on the connection itself: resolve once,
# refuse unless every address is public, connect to the address that was checked, and
# do the same on every redirect hop. Redirects are followed (plenty of real services
# redirect), but only to http(s), at most five of them.

def _blocked_ip(ip_str):
    """True unless ip_str is a public, globally routable address."""
    try:
        ip = ipaddress.ip_address(ip_str.split("%")[0])
    except ValueError:
        return True
    mapped = getattr(ip, "ipv4_mapped", None)
    if mapped is not None:
        ip = mapped
    return not ip.is_global


def _connect_checked(host, port, timeout, source_address):
    infos = socket.getaddrinfo(host, port, type=socket.SOCK_STREAM)
    if not infos:
        raise OSError(f"{host} did not resolve")
    for _, _, _, _, sockaddr in infos:
        if _blocked_ip(sockaddr[0]):
            raise OSError(f"refused: {host} resolves to a private or reserved address")
    last = None
    for _, _, _, _, sockaddr in infos:
        try:
            sock = socket.create_connection((sockaddr[0], sockaddr[1]), timeout, source_address)
            try:
                sock.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            except OSError:
                pass
            return sock
        except OSError as e:
            last = e
    raise last


class _SafeHTTPConnection(http.client.HTTPConnection):
    def connect(self):
        self.sock = _connect_checked(self.host, self.port, self.timeout, self.source_address)


class _SafeHTTPSConnection(http.client.HTTPSConnection):
    def connect(self):
        sock = _connect_checked(self.host, self.port, self.timeout, self.source_address)
        self.sock = self._context.wrap_socket(sock, server_hostname=self.host)


class _SafeHTTPHandler(urllib.request.HTTPHandler):
    def http_open(self, req):
        return self.do_open(_SafeHTTPConnection, req)


class _SafeHTTPSHandler(urllib.request.HTTPSHandler):
    def https_open(self, req):
        return self.do_open(_SafeHTTPSConnection, req, context=self._context)


class _SafeRedirect(urllib.request.HTTPRedirectHandler):
    max_redirections = 5

    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if urllib.parse.urlparse(newurl).scheme not in ("http", "https"):
            raise urllib.error.HTTPError(req.full_url, code,
                                         "redirect to a non-http address refused", headers, fp)
        return super().redirect_request(req, fp, code, msg, headers, newurl)


def _build_opener():
    opener = urllib.request.OpenerDirector()
    for handler in (urllib.request.UnknownHandler(), urllib.request.HTTPDefaultErrorHandler(),
                    _SafeRedirect(), urllib.request.HTTPErrorProcessor(),
                    _SafeHTTPHandler(), _SafeHTTPSHandler()):
        opener.add_handler(handler)
    return opener


_OPENER = _build_opener()


def safe_open(req, timeout=PROBE_TIMEOUT):
    """urlopen, minus the ways it reaches somewhere it should not."""
    return _OPENER.open(req, timeout=timeout)


def _without_www(netloc):
    """Drop one leading `www.` label. Not str.lstrip("www."): that strips any run
    of `w` and `.` characters, so `w402.ai` became `402.ai` and `www.wapi.dev`
    became `api.dev` -- two different operators read as one listing."""
    netloc = netloc.lower()
    return netloc[4:] if netloc.startswith("www.") else netloc


def check_already_listed(resource_url):
    """Return True if this exact endpoint URL is already in the curated
    directory (directory/*.md). Matches on host+path, not just host --
    same host with a different path = different service = not a duplicate.
    """
    try:
        parsed = urllib.parse.urlparse(resource_url)
        low_host = _without_www(parsed.netloc)
        low_path = parsed.path.lower().rstrip("/")
        md_url_re = re.compile(r"\((https?://[^)\s]+)\)")
        for name in os.listdir("directory"):
            if not name.endswith(".md"):
                continue
            with open(os.path.join("directory", name), "r", encoding="utf-8") as f:
                for m in md_url_re.finditer(f.read()):
                    sp = urllib.parse.urlparse(m.group(1))
                    if _without_www(sp.netloc) == low_host and \
                       sp.path.lower().rstrip("/") == low_path:
                        return True, name
        return False, None
    except Exception:
        return False, None


def _one_request(url, method, body):
    """A single HTTP attempt. Returns (status, note); status is None if the
    request never completed."""
    return _knock(url, method, body)[:2]


def _knock(url, method, body):
    """_one_request, plus the url that actually answered: safe_open follows
    redirects, so that is the last hop, not necessarily `url`.
    Returns (status, note, answered_at)."""
    req = urllib.request.Request(
        url,
        data=body if method == "POST" else None,
        method=method,
        headers={
            "User-Agent":   USER_AGENT,
            "Content-Type": "application/json",
            "Accept":       "application/json",
        },
    )
    try:
        resp = safe_open(req, timeout=PROBE_TIMEOUT)
        return resp.getcode(), "2xx", resp.geturl() or url
    except urllib.error.HTTPError as e:
        # The error is raised by the hop that answered, so it carries that url.
        return e.code, "http error", e.filename or url
    except urllib.error.URLError as e:
        return None, str(e.reason), url
    except Exception as e:
        return None, str(e), url


def probe_for_402(url, probe_body=b"{}"):
    """POST once. On a 405 (Method Not Allowed) or a 404 (Not Found), retry
    the SAME url with GET before giving up.

    405 is the server itself saying "wrong verb, right path" -- added
    2026-09-19 (PR #224, MadeOnSol).

    404 is added 2026-09-23 (issue #217, Obol): some routers return a plain
    404 rather than 405 when a path exists for one verb but not another --
    POSTing a GET-only route doesn't always get you a clean "method not
    allowed". The retry is safe either way: the final pass criterion is still
    "did the GET give us a 402 or a manifest", not "did the status change". A
    genuinely dead or wrong URL gives a 404 (or worse) on the GET retry too
    and still fails; nothing here can turn a real dead link into a pass.

    CONTRIBUTING.md never required POST specifically, only a 402 challenge --
    this one retry on the two status codes that plausibly mean "try the other
    verb" covers both without guessing at a manifest's declared method field,
    which this script does not otherwise track.

    Returns (status, note). status is an int code or None if neither attempt
    completed."""
    return probe_where(url, probe_body)[:2]


def probe_where(url, probe_body=b"{}"):
    """probe_for_402, plus the url that gave the final answer (after redirects).
    Returns (status, note, answered_at)."""
    status, note, at = _knock(url, "POST", probe_body)
    if status in (405, 404):
        get_status, get_note, get_at = _knock(url, "GET", None)
        if get_status is not None:
            return get_status, f"POST gave {status}, retried GET -- {get_note}", get_at
    return status, note, at


def answered_off_site(answered_at, entry, mode):
    """True when a service-mode knock was answered on a different site than the
    entry line. The same-site check in main() looks at the url before it is
    knocked; a redirect can still hand the knock to another operator's server,
    and a 402 from there says nothing about the service being listed."""
    return bool(mode == "service" and entry and answered_at
                and not same_site(answered_at, entry))


def looks_like_manifest(url):
    return "/.well-known/x402" in urllib.parse.urlparse(url).path.lower()


def manifest_resources(url):
    """Fetch an x402 manifest and return the endpoint URLs it declares.
    Returns (urls, error). Never raises. Thin wrapper over manifest_doors()."""
    doors, err = manifest_doors(url)
    return [u for u, _ in doors], err


def body_from_schema(schema):
    """Build a placeholder request body from a resource's declared `input`
    JSON schema, or b"" when there is nothing to build from.

    Added 2026-10-14 (found on #343/#344/#345 Softbot): a POST-only route that
    validates its body answers `{}` with 400, never 402. Those manifests declare
    `input: {required: [...], properties: {...}}` -- the service told us exactly
    what it wants. One placeholder per required field, typed from the schema, is
    enough to get past validation to the 402. The value is never meant to be
    valid data, only well-formed."""
    if not isinstance(schema, dict):
        return b""
    props = schema.get("properties") if isinstance(schema.get("properties"), dict) else {}
    required = schema.get("required") if isinstance(schema.get("required"), list) else []
    fields = [f for f in required if isinstance(f, str)] or list(props)[:3]
    if not fields:
        return b""
    placeholder = {"string": "example", "number": 1, "integer": 1, "boolean": True,
                   "array": [], "object": {}}
    body = {}
    for f in fields:
        t = (props.get(f) or {}).get("type") if isinstance(props.get(f), dict) else None
        if isinstance(t, list):
            t = next((x for x in t if x != "null"), None)
        body[f] = placeholder.get(t, "example")
    return json.dumps(body).encode()


def manifest_doors(url):
    """Fetch an x402 manifest and return [(endpoint_url, input_schema_or_None)].
    Returns (doors, error). Never raises."""
    try:
        req = urllib.request.Request(
            url, method="GET",
            headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
        )
        raw = safe_open(req, timeout=PROBE_TIMEOUT).read()
    except urllib.error.HTTPError as e:
        return [], f"manifest returned HTTP {e.code}"
    except Exception as e:
        return [], f"could not fetch manifest: {e}"
    try:
        doc = json.loads(raw)
    except Exception as e:
        return [], f"manifest is not valid JSON: {e}"
    if not isinstance(doc, dict):
        return [], "manifest is not a JSON object"
    # EVERY SHAPE THAT IS ACTUALLY OUT THERE (widened 2026-09-05, same day it shipped).
    # The first version of this read only `resources: [{resource|url}]`. Knocking 329 live
    # x402 manifests that afternoon found that shape is a minority: the wild also uses
    # `resources: ["https://..."]`, `resources: ["POST /ask/haiku"]`, `endpoints:`,
    # `services:`, and a `baseUrl` that relative paths hang off. The narrow reader found a
    # door on 22 of them; this one finds 94 on the same set. Shipping the narrow version
    # would have failed a submitter whose manifest is perfectly valid and just not shaped
    # the way ours is -- which is the exact bug this whole function was added to fix.
    # Relative refs hang off the ORIGIN, not off the manifest's own path -- joining them
    # to ".../.well-known/x402" produces ".../.well-known/x402/ask/haiku", which 404s.
    _p = urllib.parse.urlparse(url)
    base = doc.get("baseUrl") or doc.get("base_url") or f"{_p.scheme}://{_p.netloc}"
    urls = []

    def add(ref, schema=None):
        # x402 v2 writes `resource` as an object ({url, description}); older
        # manifests write a string. Both are a door (noted by Verdix on #326).
        if isinstance(ref, dict):
            # The object can carry its own input schema (found by a GitHub Copilot
            # review, 2026-10-14): take it before the dict is reduced to a url.
            if schema is None:
                schema = ref.get("input") or ref.get("inputSchema")
            ref = ref.get("url") or ref.get("resource")
        if not isinstance(ref, str) or not ref.strip():
            return
        ref = ref.strip()
        if " " in ref:                      # "POST /ask/haiku"
            verb, _, rest = ref.partition(" ")
            if verb.upper() in ("GET", "POST", "PUT", "PATCH", "DELETE"):
                ref = rest.strip()
        if not ref.startswith(("http://", "https://")):
            ref = urllib.parse.urljoin(base.rstrip("/") + "/", ref.lstrip("/"))
        urls.append((ref, schema if isinstance(schema, dict) else None))

    for key in ("resources", "endpoints", "services", "paths", "apis", "routes"):
        val = doc.get(key)
        if isinstance(val, list):
            for item in val:
                if isinstance(item, str):
                    add(item)
                elif isinstance(item, dict):
                    add(item.get("resource") or item.get("url")
                        or item.get("path") or item.get("endpoint"),
                        item.get("input") or item.get("inputSchema"))
        elif isinstance(val, dict):
            for k, v in val.items():
                if isinstance(v, str):
                    add(v)
                elif isinstance(v, dict):
                    add(v.get("resource") or v.get("url") or v.get("path") or k,
                        v.get("input") or v.get("inputSchema"))
    if isinstance(doc.get("resource"), (str, dict)):
        add(doc["resource"])

    seen, uniq = set(), []
    for u, schema in urls:
        if u not in seen:
            seen.add(u)
            uniq.append((u, schema))
    if not uniq:
        return [], "manifest declares no resources"
    return uniq, None



def main():
    if len(sys.argv) < 2:
        fail("no URL provided -- usage: python submit_check.py <url> [<example_request_body>]")

    url = sys.argv[1].strip()
    example_body = sys.argv[2].strip() if len(sys.argv) > 2 else ""
    mode = (sys.argv[3].strip() if len(sys.argv) > 3 else "") or \
           os.environ.get("SUBMIT_MODE", "") or "service"
    if mode not in ("service", "resource"):
        review(f"internal: unknown mode '{mode}' -- expected 'service' or 'resource'")
    print(f"[submit_check] Checking: {url}")
    print(f"[submit_check] Mode: {mode}")

    # THE DOOR WE KNOCK MUST BE THE DOOR WE LIST  (2026-10-15).
    # ENTRY_URL is the link in the shelf line the PR adds. A pass on a url from a
    # different operator proves nothing about the entry: found by this seat and,
    # independently by a GitHub Copilot review (a live 402 named in the
    # description, a dead host on the line). Service mode only -- a library line
    # legitimately links a repo while its docs live elsewhere.
    entry = os.environ.get("ENTRY_URL", "").strip()
    if mode == "service" and entry and not same_site(url, entry):
        review(f"the url checked ({site(url)}) is not on the same site as the link in "
             f"the line this PR adds ({site(entry)}). The gate only passes a knock on "
             f"the service being listed -- put that service's endpoint or "
             f"/.well-known/x402 manifest in the entry line or a `URL:` line.")

    # 1. URL format validation
    try:
        parsed = urllib.parse.urlparse(url)
        if parsed.scheme not in ("http", "https"):
            fail(f"invalid scheme '{parsed.scheme}' -- only http/https allowed")
        if not parsed.netloc:
            fail("URL has no hostname")
        hostname = parsed.hostname
        if not hostname:
            fail("could not extract hostname from URL")
    except Exception as e:
        fail(f"URL parse error: {e}")

    # 2. SSRF check -- resolve hostname before any network request
    private, ip_addr = is_private_ip(hostname)
    if private:
        fail(f"SSRF blocked: {hostname} resolves to private/reserved IP ({ip_addr})")

    print(f"[submit_check] Hostname {hostname} resolves to public IP -- safe to probe")

    # 3. Check if already in CDP Bazaar (fast-track)
    listed, source = check_already_listed(url)
    if listed and source == "cdp-bazaar":
        print(f"[submit_check] Already in CDP Bazaar -- fast-track")
        # Still probe to confirm it's still live
    elif listed:
        review(f"this operator is already listed in Gold-402 (source: {source}); "
             "a maintainer will knock the new endpoints by hand")

    # 4a. Resource mode -- reachability, not payment.
    if mode == "resource":
        print(f"[submit_check] Probing {url} for a live public response (GET)...")
        try:
            req = urllib.request.Request(
                url,
                method="GET",
                headers={"User-Agent": USER_AGENT, "Accept": "*/*"},
            )
            try:
                resp = safe_open(req, timeout=PROBE_TIMEOUT)
                ok(f"resource is publicly reachable -- HTTP {resp.getcode()}. "
                   f"No 402 required for this shelf.")
            except urllib.error.HTTPError as e:
                if 300 <= e.code < 400:
                    ok(f"resource is publicly reachable -- HTTP {e.code} redirect. "
                       f"No 402 required for this shelf.")
                if e.code in (401, 403):
                    fail(f"resource returned HTTP {e.code} -- it is behind a login or "
                         f"otherwise not publicly accessible. CONTRIBUTING.md requires "
                         f"a resource to be reachable without an account.")
                fail(f"resource returned HTTP {e.code} -- not a live public page.")
        except urllib.error.URLError as e:
            fail(f"could not reach resource: {e.reason}")
        except Exception as e:
            if "timed out" in str(e).lower():
                fail(f"resource timed out after {PROBE_TIMEOUT}s")
            review(f"the checker itself hit an error: {e}")

    # 4b0. Service mode, manifest form -- the URL we were given is a map, not the
    # door. Read it, then knock the doors it names. Each one gets its own SSRF
    # check: the manifest is a document a stranger controls.
    # The example body applies to BOTH forms below. Until 2026-10-14 the manifest
    # path knocked with `{}` whatever the PR said (found on #343/#344/#345): a
    # submitter who wrote the example we ask for was still told their route
    # answered 400. Parsed once, here, so neither path can drift again.
    probe_body = b"{}"
    if example_body:
        try:
            json.loads(example_body)
        except Exception as e:
            fail(f"invalid example request body in PR (must be valid JSON): {e}")
        probe_body = example_body.encode()

    if looks_like_manifest(url):
        print(f"[submit_check] {url} is an x402 manifest -- reading the resources it declares")
        doors, err = manifest_doors(url)
        if err:
            fail(f"{err}. A manifest at /.well-known/x402 must be valid JSON "
                 f"declaring the endpoints it sells.")
        print(f"[submit_check] manifest declares {len(doors)} resource(s)")
        tried, off_site = [], []
        if mode == "service" and entry:
            foreign = [r for r, _ in doors if not same_site(r, entry)]
            doors = [(r, sc) for r, sc in doors if same_site(r, entry)]
            if foreign:
                print(f"[submit_check] skipping {len(foreign)} door(s) not on the entry's site ({site(entry)})")
            if not doors:
                fail(f"manifest at {url} declares no endpoint on the same site as the "
                     f"line this PR adds ({site(entry)}).")
        for r, schema in doors[:5]:
            r_host = urllib.parse.urlparse(r).hostname
            if not r_host:
                continue
            private, ip_addr = is_private_ip(r_host)
            if private:
                print(f"[submit_check] skipping {r} -- resolves to private/reserved IP ({ip_addr})")
                continue
            print(f"[submit_check] knocking {r} for HTTP 402...")
            code, note, at = probe_where(r, probe_body)
            # A 400/422 on the empty probe is the route asking for a body. If the
            # manifest declared one, build it and knock once more. Nothing here can
            # turn a dead door into a pass: the second knock still has to say 402.
            if code in (400, 422) and not example_body:
                built = body_from_schema(schema)
                if built:
                    print(f"[submit_check] {r} wants a body -- retrying with one built "
                          f"from the manifest's input schema")
                    code2, note2, at2 = probe_where(r, built)
                    if code2 is not None:
                        code, note, at = code2, f"{code} on empty body, {note2} with schema body", at2
            if code == 402 and answered_off_site(at, entry, mode):
                tried.append(f"{r} -> 402 from {at}, after a redirect to another site")
                off_site.append(at)
                continue
            tried.append(f"{r} -> {code if code else note}")
            if code == 402:
                ok(f"manifest at {url} declares {len(doors)} resource(s); "
                   f"{r} answered HTTP 402 -- x402 compliant")
        detail = "; ".join(tried) if tried else "no publicly resolvable resource in the manifest"
        hint = ""
        if any(" -> 400" in t or " -> 422" in t for t in tried):
            hint = (" A 400/422 means the route checked the request before the "
                    "402. Add an `Example: {...}` line to the PR body with values "
                    "the route accepts, and the gate will knock with it.")
        if off_site:
            review(f"manifest at {url}: the only 402 came from another site than the "
                   f"line this PR adds ({site(entry)}), after a redirect ({detail}). "
                   f"The gate only passes a 402 answered by the service being listed.")
        fail(f"manifest at {url} is readable, but none of the endpoints it declares "
             f"answered HTTP 402 ({detail}).{hint}")

    # 4b. Service mode -- probe for 402. Uses the shared probe_for_402(), which
    # tries POST first and retries GET on a 405 -- see that function's docstring
    # (PR #224) for why. Previously this block had its own inline POST-only
    # request, duplicating (and drifting from) the manifest path's probe.
    if example_body:
        print(f"[submit_check] Probing {url} with example request body...")
    else:
        print(f"[submit_check] Probing {url} for HTTP 402...")

    code, note, at = probe_where(url, probe_body)
    if code == 402 and answered_off_site(at, entry, mode):
        review(f"{url} answered HTTP 402 only after a redirect to {at}, which is not on "
               f"the same site as the line this PR adds ({site(entry)}). The gate only "
               f"passes a 402 answered by the service being listed.")
    if code is None:
        if note and "timed out" in note.lower():
            fail(f"endpoint timed out after {PROBE_TIMEOUT}s -- "
                 f"ensure your service is reachable and returns 402 promptly")
        fail(f"could not reach endpoint: {note}")
    elif code == 402:
        ok(f"endpoint returned HTTP 402 -- x402 compliant"
           + (f" ({note})" if note and note.startswith("POST gave 405") else ""))
    elif 200 <= code < 300:
        fail("endpoint did not return HTTP 402 -- got 2xx response. "
             "x402 endpoints must return 402 Payment Required on unauthenticated requests.")
    else:
        hint = ""
        if code in (400, 422):
            hint = (" If your endpoint requires request parameters, add an "
                    "`Example: {...}` line to the PR body so the gate can "
                    "probe with a valid request.")
        fail(f"endpoint returned HTTP {code} instead of 402. "
             f"x402 endpoints must return 402 on unauthenticated requests.{hint}")


if __name__ == "__main__":
    main()
