# Reference
<!-- agent-hint
covers: functions, search order, models, dates, addresses
source: pyclassicalarchives/composers.py, pyclassicalarchives/types.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: quickstart.md
-->

## Functions

| Call | Result |
| :--- | :--- |
| `get_notable_composers()` | list of `Composer` with `notable=True` |
| `get_must_know_composers()` | list of `Composer` with `must_know=True` |
| `get_composers_by_letter(letter)` | composers of one surname initial. Only the first character counts; other than A-Z raises `ValueError` |
| `iter_all_composers(letters=None)` | the same for all letters or the given ones, one request for each letter |
| `get_all_composers(letters=None)` | the same as a list |
| `search_composers(query, limit=None)` | list of `Composer` |
| `fetch_composer(composer_id)` | `ComposerDetail` |

## Search order

Case and accents do not count: `dvorak` finds `Dvořák`. The order is:

1. The name is the query, then the name holds the query, then the name holds the words.
2. For a query with accents, a name that has them.
3. More recordings.
4. A shorter name.

## Models

| Model | Fields |
| :--- | :--- |
| `Composer` | `composer_id`, `name`, `country`, `birth`, `death`, `birth_text`, `death_text`, `birth_year`, `death_year`, `death_status`, `flourished`, `image`, `n_recordings`, `n_performers`, `n_albums`, `notable`, `must_know` |
| `ComposerDetail` | the date fields, `composer_id`, `name` (natural order), `country`, `life`, `period`, `image`, `bio`, `bio_html`, `radio_id`, `notable`, `must_know`, the three counts, `albums`, `works` |
| `Album` | `album_id`, `title`, `label`, `release_date`, `upc`, `price`, `image`, `n_discs`, `n_tracks`, `duration` (seconds), `performers` |
| `Work` | `work_id`, `title`, `category`, `category_path`, `n_recordings`, `n_performers`, `n_albums` |

Each model has `site_id`, `url`, `to_dict()` and `to_external_ids_dict()`. `Composer` and `ComposerDetail` have `display_name`.

`flourished` is a sort key of the site, not a year. `release_date` is `YYYY-MM-DD`. `category` is the top group of a work, and `category_path` is the list of all groups above it.

`country` is a three-letter code such as `DEU`. `bio` is the biography without HTML. `works` holds the single works of the category tree, not the categories.

## Dates

`birth` and `death` hold only an exact date (`YYYY`, `YYYY/MM` or `YYYY/MM/DD`). Another text such as `c. 1521` or `after 1500` is in `birth_text` or `death_text`. `birth_year` and `death_year` are set for an exact date, `c.` and `1450/55`.

`death_status` is `dead` when the site gives a death other than `?`. It is `alive` when there is no death and an exact birth at most 110 years ago. In all other cases it is `unknown`.

## Addresses of the site

| Path | Call |
| :--- | :--- |
| `/api/composer_list_notable.json` | `get_notable_composers` |
| `/api/mustknow_composers.json` | `get_must_know_composers` |
| `/api/composer_list_all.json?letter=` | by-letter lists and search |
| `/api/composer_page.json?composer_id=` | `fetch_composer` |

---
[← Prev](quickstart.md) · [Home](index.md) · [Next →](advanced.md)
