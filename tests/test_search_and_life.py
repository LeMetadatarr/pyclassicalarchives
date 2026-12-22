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


# (birth, birth_text, birth_year), (death, death_text, death_year), status
NONE = (None, None, None)


def _exact(date):
    return date, None, int(date[:4])


def _text(text, year=None):
    return None, text, year


@pytest.mark.parametrize("life,birth,death,status", [
    ("(1685-1750)", _exact("1685"), _exact("1750"), "dead"),
    ("(1947/02/15-)", _exact("1947/02/15"), NONE, "alive"),
    ("(1947-)", _exact("1947"), NONE, "alive"),
    ("(1666-)", _exact("1666"), NONE, "unknown"),
    ("(1783/03-1850)", _exact("1783/03"), _exact("1850"), "dead"),
    ("(c. 1521-)", _text("c. 1521", 1521), NONE, "unknown"),
    ("(c. 1520-c. 1550)", _text("c. 1520", 1520), _text("c. 1550", 1550), "dead"),
    ("(?-1550)", _text("?"), _exact("1550"), "dead"),
    ("(1520-?)", _exact("1520"), _text("?"), "unknown"),
    ("(1500-after 1550)", _exact("1500"), _text("after 1550"), "dead"),
    ("(after 1500-)", _text("after 1500"), NONE, "unknown"),
    ("(1450/55-1521)", _text("1450/55", 1450), _exact("1521"), "dead"),
    ("(1450/55)", _text("1450/55", 1450), NONE, "unknown"),
    ("(fl. 1430)", _text("fl. 1430"), NONE, "unknown"),
    ("(13th c.-13th c.)", _text("13th c."), _text("13th c."), "dead"),
    ("(-)", NONE, NONE, "unknown"),
    (None, NONE, NONE, "unknown"),
])
def test_life_dates(life, birth, death, status):
    for model in (ComposerDetail.from_api({"id": 1, "d": life}),
                  Composer.from_api(_listed(life))):
        assert (model.birth, model.birth_text, model.birth_year) == birth
        assert (model.death, model.death_text, model.death_year) == death
        assert model.death_status == status


def _listed(life):
    """The list reply's fields for the same dates."""
    born, _, died = (life or "").strip("()").partition("-")
    return {"id": 1, **({"b": born} if born else {}), **({"d": died} if died else {})}
