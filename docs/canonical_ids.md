# Canonical ids
<!-- agent-hint
covers: site_id, url, external id keys
source: pyclassicalarchives/types.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: api.md
-->

Classical Archives gives an id to each composer, work and album. Two records with the same id of the same kind are the same entry.

| Model | `site_id` | `url` | Keys of `to_external_ids_dict()` |
| :--- | :--- | :--- | :--- |
| `Composer`, `ComposerDetail` | composer id | `/composer/<id>.html` | `classicalarchives_composer`, `classicalarchives_url` |
| `Work` | work id | `/work/<id>.html` | `classicalarchives_work`, `classicalarchives_url` |
| `Album` | album id | `/album/<id>.html` | `classicalarchives_album`, `classicalarchives_url` |

All values are strings.

---
[← Prev](advanced.md) · [Home](index.md) · [Next →](dataset.md)
