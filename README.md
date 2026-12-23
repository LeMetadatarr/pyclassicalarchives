# pyclassicalarchives
<!-- agent-hint
covers: what the package does, install, one example, links
source: pyclassicalarchives/__init__.py, pyproject.toml
generated: no
verify: python ../.github/scripts/check_examples.py
see: docs/index.md
-->

A typed Python client for [Classical Archives](https://www.classicalarchives.com), a catalogue of classical music. It reads composer lists and composer pages, with their works and albums. It needs no key.

## Install

Python 3.11 or later.

```bash
uv venv
source .venv/bin/activate
uv pip install --prerelease=allow "pyclassicalarchives>=0.0.3a1"
```

## Example

This example sends nothing to the site. A made-up function answers in place of the request.

```python
import pyclassicalarchives as ca
from pyclassicalarchives import composers


def made_up(path, **params):
    return [{"id": 1, "n": "Made, Up", "nat": "PRT", "b": "c. 1700", "d": "1750"}]


composers.get_json = made_up
hit = ca.search_composers("up made")[0]
print(hit.composer_id, hit.display_name, hit.birth_year, hit.death_year)
print(hit.to_external_ids_dict()["classicalarchives_url"])
```

```text
1 Up Made 1700 1750
https://www.classicalarchives.com/composer/1.html
```

## Documentation

| Page | Content |
| :--- | :--- |
| [Index](docs/index.md) | The reading order |
| [Quickstart](docs/quickstart.md) | Lists, search, composer pages |
| [Reference](docs/api.md) | Functions, models, addresses |
| [Advanced use](docs/advanced.md) | Session, errors, long walks |
| [Canonical ids](docs/canonical_ids.md) | Ids for matching records |
| [Dataset rows](docs/dataset.md) | Flat rows and JSONL |

[`examples/`](examples/) has numbered scripts. They send requests to the site.

## Terms

You are responsible for the terms of Classical Archives.

## Licence

Apache-2.0.
