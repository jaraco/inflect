import pytest

import inflect


@pytest.fixture
def p():
    return inflect.engine()


@pytest.mark.parametrize(
    "word,expected",
    [
        ("themselves", "themselves"),
        ("ourselves", "ourselves"),
        ("yourselves", "yourselves"),
        ("we", "we"),
        ("us", "us"),
        ("ours", "ours"),
        ("yours", "yours"),
        ("theirs", "theirs"),
        ("hers", "theirs"),
        ("myself", "ourselves"),
        ("yourself", "yourselves"),
        ("himself", "themselves"),
        ("herself", "themselves"),
        ("itself", "themselves"),
        ("themself", "themselves"),
        ("me", "us"),
        ("mine", "ours"),
        ("I", "we"),
    ],
)
def test_plural_and_plural_noun_pronouns(p, word, expected):
    assert p.plural(word) == expected
    assert p.plural_noun(word) == expected
