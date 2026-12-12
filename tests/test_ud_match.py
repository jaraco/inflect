import pytest

import inflect


def test_ud_match_expands_multiple_dollar_backreferences():
    p = inflect.engine()
    p.defnoun(r"(.+)-(in-law)", r"$1s-$2")
    assert p.plural("mother-in-law") == "mothers-in-law"
    assert p.plural("Mother-in-law") == "Mothers-in-law"

    p.defnoun(r"(\w+)-(\w+)-(\w+)", r"$3-$2-$1")
    assert p.plural("one-two-three") == "three-two-one"

    p.defadj(r"(.+)'s-(.+)", r"$1s'-$2")
    assert p.plural_adj("cat's-paw") == "cats'-paw"

    p.defverb(None, None, None, None, r"(.+)s-(.+)", r"$1-$2")
    assert p.plural_verb("runs-fast") == "run-fast"


def test_ud_match_expands_zero_and_double_digit_backreferences():
    p = inflect.engine()
    p.defnoun(r"foo", r"$0bar")
    assert p.ud_match("foo", p.pl_sb_user_defined) == "foobar"

    groups = "".join("(.)" for _ in range(10))
    assert p.ud_match("abcdefghij", [groups, r"$10-$2-$1"]) == "j-b-a"


def test_ud_match_expands_unicode_digit_backreferences():
    p = inflect.engine()
    p.defnoun("(cat)", "$１s")
    assert p.plural_noun("cat") == "cats"

    p.defnoun(r"(.+)-(in-law)", "$１s-$２")
    assert p.plural("mother-in-law") == "mothers-in-law"


def test_ud_match_skips_none_patterns():
    p = inflect.engine()
    p.defnoun("VAX", "VAXen")
    p.defnoun("VAX", None)
    assert p.plural("VAX") == "VAXES"
    assert p.singular_noun("None") is False
    assert p.singular_noun("none") is False

    p.defnoun(None, "any")
    assert p.plural("None") == "Nones"
    assert p.plural("none") == "nones"

    p.defa(None)
    p.defan(None)
    assert p.a("none") == "a none"

    p.defverb("none", "nones", None, None, "runs", "run")
    assert p.plural_verb("none") == "nones"


@pytest.mark.parametrize(
    ("word", "expected"),
    [
        ("cat", "pets"),
        ("dog", "pets"),
        ("caterpillar", "caterpillars"),
        ("hotdog", "hotdogs"),
    ],
)
def test_ud_match_anchors_alternation_patterns(word, expected):
    p = inflect.engine()
    p.defnoun("cat|dog", "pets")
    assert p.plural(word) == expected


def test_ud_match_anchors_classical_alternation_in_singular_noun():
    p = inflect.engine()
    p.defnoun("cow", "cows|kine")
    assert p.singular_noun("cows") == "cow"
    assert p.singular_noun("kine") == "cow"
    assert p.singular_noun("cowslip") is False
    assert p.singular_noun("alkine") is False


def test_ud_match_anchors_alternation_for_articles():
    p = inflect.engine()
    p.defan("hour|heir")
    assert p.a("hour") == "an hour"
    assert p.a("heir") == "an heir"
    assert p.a("their") == "a their"


def test_ud_match_supports_inline_regex_flags():
    p = inflect.engine()
    p.defnoun("(?i)gizmo", "gizmoses")
    assert p.plural("gizmo") == "gizmoses"
    assert p.plural("GIZMO") == "GIZMOSES"
    assert p.plural("megagizmo") == "megagizmos"

    p.defnoun("(?-i:FOO)", "FOOen")
    assert p.plural("FOO") == "FOOEN"
    assert p.plural("foo") == "foos"


def test_ud_match_preserves_python_backrefs_optional_groups_and_literal_dollars():
    p = inflect.engine()
    p.defnoun(r"(.+)-(in-law)", r"\1s-\2")
    assert p.plural("father-in-law") == "fathers-in-law"

    p.defnoun(r"(sub)?(class)", r"$1$2es")
    assert p.plural("class") == "classes"
    assert p.plural("subclass") == "subclasses"

    p.defnoun("buck", "$bucks")
    assert p.plural("buck") == "$bucks"
