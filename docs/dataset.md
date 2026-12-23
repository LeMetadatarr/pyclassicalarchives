# Dataset rows
<!-- agent-hint
covers: composer, work and album rows, JSONL
source: pyclassicalarchives/dataset.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: api.md
-->

`pyclassicalarchives.dataset` makes flat rows. `composer_id` joins the tables.

| Function | Rows |
| :--- | :--- |
| `composer_rows(composers)` | one for each `Composer`: its fields, `display_name`, `url`, and `image_url` for the image |
| `composer_detail_row(detail)` | one for a `ComposerDetail`: `composer_id`, `name`, `country`, `life`, the date fields, `period`, `image_url`, `url`, `bio`, `radio_id`, `notable`, `must_know`, the counts, `n_works_listed`, `n_albums_listed` |
| `work_rows(detail)` | `work_id`, `composer_id`, `composer_name`, `title`, `category`, `n_recordings`, `n_performers`, `n_albums`, `url` |
| `album_rows(detail)` | `album_id`, `composer_id`, `composer_name`, `title`, `label`, `release_date`, `upc`, `price`, `n_discs`, `n_tracks`, `duration_seconds`, `image_url`, `url` |
| `build_dataset(letters=None, with_detail=False)` | composer rows of the lists; with `with_detail=True`, detail rows, one request for each composer |
| `write_jsonl(path, rows)` | writes the rows and returns their number |

This example sends one request for the list of the letter Q:

```py
from pyclassicalarchives import dataset

dataset.write_jsonl("composers.jsonl", dataset.build_dataset("Q"))
```

---
[← Prev](canonical_ids.md) · [Home](index.md)
