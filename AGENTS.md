# AGENTS.md

pyclassicalarchives reads composers, works and albums of Classical Archives.

| Path | Content |
| :--- | :--- |
| `pyclassicalarchives/composers.py` | Lists, search, composer page |
| `pyclassicalarchives/types.py` | Models and date rules |
| `pyclassicalarchives/dataset.py` | Flat rows |
| `tests/` | Tests |

Setup and tests:

```bash
uv venv
uv pip install --prerelease=allow -e ".[test]"
.venv/bin/pytest -m "not live"
```

Rules:

- Tests and examples use made-up or saved replies.
- Never edit `pyclassicalarchives/version.py`.
