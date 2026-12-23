# Advanced use
<!-- agent-hint
covers: session, curl_cffi, errors, long walks
source: pyclassicalarchives/_transport.py, pyclassicalarchives/composers.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: api.md
-->

## Session

One `requests.Session` with browser headers serves all calls. A request waits 30 seconds for a reply.

To use `curl_cffi` with the TLS fingerprint of Chrome, install the extra and set the variable before the first call:

```bash
uv pip install --prerelease=allow "pyclassicalarchives[stealth]>=0.0.3a1"
export PYCLASSICALARCHIVES_TRANSPORT=curl_cffi
```

Without `curl_cffi`, the variable has no effect and the package uses `requests`.

## Errors

| Case | Result |
| :--- | :--- |
| Unknown composer id | `ComposerNotFound` |
| Not a letter in `get_composers_by_letter` | `ValueError` |
| Error status | the `HTTPError` of the session in use |

## Long walks

The package does not wait between requests and keeps no cache. `fetch_composer` is one request for each composer, so add a pause in a loop:

```py
import time
for c in ca.iter_all_composers("Q"):
    detail = ca.fetch_composer(c.composer_id)
    time.sleep(1)
```

---
[← Prev](api.md) · [Home](index.md) · [Next →](canonical_ids.md)
