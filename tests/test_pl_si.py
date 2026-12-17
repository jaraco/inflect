import pytest

import inflect


@pytest.fixture(params=[False, True], ids=['classical off', 'classical on'])
def classical(request):
    return request.param


@pytest.mark.parametrize("word", ['Times', 'Jones'])
def test_pl_si(classical, word):
    p = inflect.engine()
    p.classical(all=classical)
    assert p.singular_noun(p.plural_noun(word, 2), 1) == word


@pytest.mark.parametrize(
    ("singular", "plural"),
    [
        ("grandchild", "grandchildren"),
        ("schoolchild", "schoolchildren"),
        ("stepchild", "stepchildren"),
        ("godchild", "godchildren"),
        ("great-grandchild", "great-grandchildren"),
        ("great-great-grandchild", "great-great-grandchildren"),
        ("Great-Grandchild", "Great-Grandchildren"),
        ("great-GRANDCHILD", "great-GRANDCHILDREN"),
        ("Great-Great-Grandchild", "Great-Great-Grandchildren"),
        ("GREAT-Grandchild", "GREAT-Grandchildren"),
        ("step-grandchild", "step-grandchildren"),
        ("young grandchild", "young grandchildren"),
        ("Grandchild", "Grandchildren"),
        ("SCHOOLCHILD", "SCHOOLCHILDREN"),
        ("child", "children"),
        ("Fairchild", "Fairchilds"),
        ("Rothschild", "Rothschilds"),
    ],
)
def test_child_noun_round_trip(classical, singular, plural):
    p = inflect.engine()
    p.classical(all=classical)
    assert p.plural_noun(singular) == plural
    assert p.singular_noun(plural) == singular
