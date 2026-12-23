# Quickstart
<!-- agent-hint
covers: curated lists, by-letter lists, search, composer page
source: pyclassicalarchives/composers.py
generated: no
verify: python ../.github/scripts/check_examples.py
see: api.md
-->

Each call on this page sends requests to classicalarchives.com.

```py
import pyclassicalarchives as ca
```

## Lists

```py
for c in ca.get_notable_composers()[:5]:
    print(c.composer_id, c.display_name, c.country, c.birth_year, c.death_year)

must_know = ca.get_must_know_composers()
```

A composer of the "must know" list has only an id, a name and an image.

```py
import itertools
b = ca.get_composers_by_letter("B")
for c in itertools.islice(ca.iter_all_composers(), 20):
    print(c.name)
```

Lists name composers surname first, as in `"Bach, Johann Sebastian"`. `display_name` turns the order round.

## Search

```py
hit = ca.search_composers("johann sebastian bach")[0]
```

The site has no search address. The package reads the list of each first letter of your words and keeps the names that hold all words. So one word must be the surname, or start with the same letter.

## A composer page

```py
detail = ca.fetch_composer(hit.composer_id)
print(detail.display_name, detail.life, detail.period, detail.country)
for album in detail.albums[:3]:
    print(album.title, album.label, album.duration)
for work in detail.works[:3]:
    print(" > ".join(work.category_path), work.title)
```

An unknown id raises `ca.ComposerNotFound`.

## Plain dictionaries

`to_dict()` of each model gives a dictionary for JSON.

---
[← Prev](index.md) · [Home](index.md) · [Next →](api.md)
