import pytest

import inflect


@pytest.fixture(params=[False, True], ids=['classical off', 'classical on'])
def classical(request):
    return request.param


@pytest.mark.parametrize(
    ("singular", "plural"),
    [
        ("blitz", "blitzes"),
        ("waltz", "waltzes"),
        ("chintz", "chintzes"),
        ("schmalz", "schmalzes"),
        ("Yangtze", "Yangtzes"),
        ("bronze", "bronzes"),
        ("furze", "furzes"),
        ("bonze", "bonzes"),
        ("quiz", "quizzes"),
        ("buzz", "buzzes"),
        ("topaz", "topazes"),
    ],
)
def test_final_z(classical, singular, plural):
    engine = inflect.engine()
    engine.classical(all=classical)
    assert engine.plural_noun(singular) == plural
    assert engine.singular_noun(plural) == singular


@pytest.mark.parametrize("word", ['Times', 'Jones'])
def test_pl_si(classical, word):
    p = inflect.engine()
    p.classical(all=classical)
    assert p.singular_noun(p.plural_noun(word, 2), 1) == word
