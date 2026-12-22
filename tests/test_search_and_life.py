import pytest

import pyclassicalarchives as ca
from pyclassicalarchives import composers
from pyclassicalarchives.types import Composer, ComposerDetail

LISTED = [
    {"id": 1, "n": "Dvo\u0159\u00e1k, Anton\u00edn (Leopold)", "rec": 900},
    {"id": 2, "n": "Dvorak, Charles", "rec": 3},
    {"id": 3, "n": "\u00d8degaard, Henrik"},
    {"id": 4, "n": "Lutos\u0142awski, Witold"},
    {"id": 5, "n": "Stra\u00dfer, Ewald"},
    {"id": 6, "n": "L\u00e6rum, Jan"},
    {"id": 7, "n": "\u0110uri\u0107, Ana"},
]


@pytest.fixture(autouse=True)
def catalogue(monkeypatch):
    def get_json(path, letter=None, **params):
        initial = composers._fold(letter).upper()
        return [d for d in LISTED if composers._fold(d["n"])[0].upper() == initial]

    monkeypatch.setattr(composers, "get_json", get_json)


def _ids(query):
    return [c.composer_id for c in ca.search_composers(query)]


@pytest.mark.parametrize("query", ["dvorak", "DVORAK", "Dvo\u0159\u00e1k", "Dvor\u030ca\u0301k"])
def test_accents_and_case_do_not_matter(query):
    assert _ids(query) == [1, 2]


@pytest.mark.parametrize("query,found", [
    ("antonin dvorak", 1), ("odegaard", 3), ("\u00d8degaard", 3), ("lutoslawski", 4),
    ("strasser", 5), ("Stra\u00dfer", 5), ("laerum", 6), ("duric", 7),
])
def test_letters_that_are_not_split(query, found):
    assert _ids(query) == [found]


def test_an_accented_match_comes_first(monkeypatch):
    LISTED_TWO = [{"id": 1, "n": "Andre, A", "rec": 9}, {"id": 2, "n": "Andr\u00e9, B", "rec": 1}]
    monkeypatch.setattr(composers, "get_json", lambda path, **kw: LISTED_TWO)
    assert _ids("andr\u00e9") == [2, 1]
    assert _ids("andre") == [1, 2]


@pytest.mark.parametrize("life,birth,death", [
    ("(1685-1750)", "1685", "1750"),
    ("(1947/02/15-)", "1947/02/15", None),
    ("(c. 1520-c. 1550)", "c. 1520", "c. 1550"),
    ("(c. 1521-)", "c. 1521", "?"),
    ("(c. 1521)", "c. 1521", "?"),
    ("(?-1550)", "?", "1550"),
    ("(1520-?)", "1520", "?"),
    ("(after 1500-)", "after 1500", "?"),
    ("(1450/55-1521)", "1450/55", "1521"),
    ("(fl. 1430)", "fl. 1430", "?"),
    ("(13th c.)", "13th c.", "?"),
    ("(-)", None, "?"),
    (None, None, None),
])
def test_life(life, birth, death):
    detail = ComposerDetail.from_api({"id": 1, "d": life})
    assert (detail.birth, detail.death) == (birth, death)


@pytest.mark.parametrize("dates,death", [
    ({"b": "1981"}, None), ({"b": "c. 1521"}, "?"), ({"b": "after 1500"}, "?"),
    ({}, "?"), ({"b": "c. 1520", "d": "c. 1550"}, "c. 1550"),
])
def test_a_listed_composer_with_an_unknown_date_is_not_alive(dates, death):
    assert Composer.from_api({"id": 1, **dates}).death == death
