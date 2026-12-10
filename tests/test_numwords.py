import decimal
from decimal import Decimal, localcontext

import pytest

import inflect


def test_loop():
    p = inflect.engine()

    for thresh in range(21):
        for n in range(21):
            threshed = p.number_to_words(n, threshold=thresh)
            numwords = p.number_to_words(n)

            if n <= thresh:
                assert numwords == threshed
            else:
                # $threshed =~ s/\D//gxms;
                assert threshed == str(n)


def test_lines():
    p = inflect.engine()
    assert p.number_to_words(999, threshold=500) == "999"
    assert p.number_to_words(1000, threshold=500) == "1,000"
    assert p.number_to_words(10000, threshold=500) == "10,000"
    assert p.number_to_words(100000, threshold=500) == "100,000"
    assert p.number_to_words(1000000, threshold=500) == "1,000,000"

    assert p.number_to_words(999.3, threshold=500) == "999.3"
    assert p.number_to_words(1000.3, threshold=500) == "1,000.3"
    assert p.number_to_words(10000.3, threshold=500) == "10,000.3"

    assert p.number_to_words(100000.3, threshold=500) == "100,000.3"
    assert p.number_to_words(1000000.3, threshold=500) == "1,000,000.3"

    assert p.number_to_words(999, threshold=500, comma=0) == "999"
    assert p.number_to_words(1000, threshold=500, comma=0) == "1000"
    assert p.number_to_words(10000, threshold=500, comma=0) == "10000"
    assert p.number_to_words(100000, threshold=500, comma=0) == "100000"
    assert p.number_to_words(1000000, threshold=500, comma=0) == "1000000"

    assert p.number_to_words(999.3, threshold=500, comma=0) == "999.3"
    assert p.number_to_words(1000.3, threshold=500, comma=0) == "1000.3"
    assert p.number_to_words(10000.3, threshold=500, comma=0) == "10000.3"
    assert p.number_to_words(100000.3, threshold=500, comma=0) == "100000.3"
    assert p.number_to_words(1000000.3, threshold=500, comma=0) == "1000000.3"
    assert p.number_to_words(1000.3, threshold=500, comma="_") == "1_000.3"
    assert p.number_to_words(1000000, threshold=500, comma="_") == "1_000_000"
    assert (
        p.number_to_words(1234, comma=";")
        == "one thousand; two hundred and thirty-four"
    )


def test_scientific_notation_float():
    p = inflect.engine()
    assert p.number_to_words(0.000001) == "zero point zero zero zero zero zero one"
    assert p.number_to_words(1e20) == "one hundred quintillion"


def test_array():
    nw = [
        ["0", "zero", "zero", "zero", "zero", "zeroth"],
        ["1", "one", "one", "one", "one", "first"],
        ["2", "two", "two", "two", "two", "second"],
        ["3", "three", "three", "three", "three", "third"],
        ["4", "four", "four", "four", "four", "fourth"],
        ["5", "five", "five", "five", "five", "fifth"],
        ["6", "six", "six", "six", "six", "sixth"],
        ["7", "seven", "seven", "seven", "seven", "seventh"],
        ["8", "eight", "eight", "eight", "eight", "eighth"],
        ["9", "nine", "nine", "nine", "nine", "ninth"],
        ["10", "ten", "one, zero", "ten", "ten", "tenth"],
        ["11", "eleven", "one, one", "eleven", "eleven", "eleventh"],
        ["12", "twelve", "one, two", "twelve", "twelve", "twelfth"],
        ["13", "thirteen", "one, three", "thirteen", "thirteen", "thirteenth"],
        ["14", "fourteen", "one, four", "fourteen", "fourteen", "fourteenth"],
        ["15", "fifteen", "one, five", "fifteen", "fifteen", "fifteenth"],
        ["16", "sixteen", "one, six", "sixteen", "sixteen", "sixteenth"],
        ["17", "seventeen", "one, seven", "seventeen", "seventeen", "seventeenth"],
        ["18", "eighteen", "one, eight", "eighteen", "eighteen", "eighteenth"],
        ["19", "nineteen", "one, nine", "nineteen", "nineteen", "nineteenth"],
        ["20", "twenty", "two, zero", "twenty", "twenty", "twentieth"],
        ["21", "twenty-one", "two, one", "twenty-one", "twenty-one", "twenty-first"],
        [
            "29",
            "twenty-nine",
            "two, nine",
            "twenty-nine",
            "twenty-nine",
            "twenty-ninth",
        ],
        [
            "99",
            "ninety-nine",
            "nine, nine",
            "ninety-nine",
            "ninety-nine",
            "ninety-ninth",
        ],
        [
            "100",
            "one hundred",
            "one, zero, zero",
            "one, zero zero",
            "one zero zero",
            "one hundredth",
        ],
        [
            "101",
            "one hundred and one",
            "one, zero, one",
            "one, zero one",
            "one zero one",
            "one hundred and first",
        ],
        [
            "110",
            "one hundred and ten",
            "one, one, zero",
            "one, ten",
            "one ten",
            "one hundred and tenth",
        ],
        [
            "111",
            "one hundred and eleven",
            "one, one, one",
            "one, eleven",
            "one eleven",
            "one hundred and eleventh",
        ],
        [
            "900",
            "nine hundred",
            "nine, zero, zero",
            "nine, zero zero",
            "nine zero zero",
            "nine hundredth",
        ],
        [
            "999",
            "nine hundred and ninety-nine",
            "nine, nine, nine",
            "nine, ninety-nine",
            "nine ninety-nine",
            "nine hundred and ninety-ninth",
        ],
        [
            "1000",
            "one thousand",
            "one, zero, zero, zero",
            "ten, zero zero",
            "one, zero zero zero",
            "one thousandth",
        ],
        [
            "1001",
            "one thousand and one",
            "one, zero, zero, one",
            "ten, zero one",
            "one, zero zero one",
            "one thousand and first",
        ],
        [
            "1010",
            "one thousand and ten",
            "one, zero, one, zero",
            "ten, ten",
            "one, zero ten",
            "one thousand and tenth",
        ],
        [
            "1100",
            "one thousand, one hundred",
            "one, one, zero, zero",
            "eleven, zero zero",
            "one, one zero zero",
            "one thousand, one hundredth",
        ],
        [
            "2000",
            "two thousand",
            "two, zero, zero, zero",
            "twenty, zero zero",
            "two, zero zero zero",
            "two thousandth",
        ],
        [
            "10000",
            "ten thousand",
            "one, zero, zero, zero, zero",
            "one, zero zero, zero zero",
            "ten, zero zero zero",
            "ten thousandth",
        ],
        [
            "100000",
            "one hundred thousand",
            "one, zero, zero, zero, zero, zero",
            "ten, zero zero, zero zero",
            "one zero zero, zero zero zero",
            "one hundred thousandth",
        ],
        [
            "100001",
            "one hundred thousand and one",
            "one, zero, zero, zero, zero, one",
            "ten, zero zero, zero one",
            "one zero zero, zero zero one",
            "one hundred thousand and first",
        ],
        [
            "123456",
            "one hundred and twenty-three thousand, four hundred and fifty-six",
            "one, two, three, four, five, six",
            "twelve, thirty-four, fifty-six",
            "one twenty-three, four fifty-six",
            "one hundred and twenty-three thousand, four hundred and fifty-sixth",
        ],
        [
            "0123456",
            "one hundred and twenty-three thousand, four hundred and fifty-six",
            "zero, one, two, three, four, five, six",
            "zero, twelve, thirty-four, fifty-six",
            "zero, one twenty-three, four fifty-six",
            "one hundred and twenty-three thousand, four hundred and fifty-sixth",
        ],
        [
            "1234567",
            (
                "one million, two hundred and thirty-four thousand, "
                "five hundred and sixty-seven"
            ),
            "one, two, three, four, five, six, seven",
            "one, twenty-three, forty-five, sixty-seven",
            "one, two thirty-four, five sixty-seven",
            (
                "one million, two hundred and thirty-four thousand, "
                "five hundred and sixty-seventh"
            ),
        ],
        [
            "12345678",
            (
                "twelve million, three hundred and forty-five thousand, "
                "six hundred and seventy-eight"
            ),
            "one, two, three, four, five, six, seven, eight",
            "twelve, thirty-four, fifty-six, seventy-eight",
            "twelve, three forty-five, six seventy-eight",
            (
                "twelve million, three hundred and forty-five thousand, "
                "six hundred and seventy-eighth"
            ),
        ],
        [
            "12_345_678",
            (
                "twelve million, three hundred and forty-five thousand, "
                "six hundred and seventy-eight"
            ),
            "one, two, three, four, five, six, seven, eight",
            "twelve, thirty-four, fifty-six, seventy-eight",
            "twelve, three forty-five, six seventy-eight",
        ],
        [
            "1234,5678",
            (
                "twelve million, three hundred and forty-five thousand, "
                "six hundred and seventy-eight"
            ),
            "one, two, three, four, five, six, seven, eight",
            "twelve, thirty-four, fifty-six, seventy-eight",
            "twelve, three forty-five, six seventy-eight",
        ],
        [
            "1234567890",
            (
                "one billion, two hundred and thirty-four million, five hundred "
                "and sixty-seven thousand, eight hundred and ninety"
            ),
            "one, two, three, four, five, six, seven, eight, nine, zero",
            "twelve, thirty-four, fifty-six, seventy-eight, ninety",
            "one, two thirty-four, five sixty-seven, eight ninety",
            (
                "one billion, two hundred and thirty-four million, five hundred "
                "and sixty-seven thousand, eight hundred and ninetieth"
            ),
        ],
        [
            "123456789012345",
            (
                "one hundred and twenty-three trillion, four hundred and "
                "fifty-six billion, seven hundred and eighty-nine million, twelve "
                "thousand, three hundred and forty-five"
            ),
            (
                "one, two, three, four, five, six, seven, eight, nine, zero, one, "
                "two, three, four, five"
            ),
            (
                "one, twenty-three, forty-five, sixty-seven, eighty-nine, zero one, twenty-three, "
                "forty-five"
            ),
            (
                "one twenty-three, four fifty-six, seven eighty-nine, "
                "zero twelve, three forty-five"
            ),
            (
                "one hundred and twenty-three trillion, four hundred and "
                "fifty-six billion, seven hundred and eighty-nine million, "
                "twelve thousand, three hundred and forty-fifth"
            ),
        ],
        [
            "12345678901234567890",
            (
                "twelve quintillion, three hundred and forty-five quadrillion, "
                "six hundred and seventy-eight trillion, nine hundred and one "
                "billion, two hundred and thirty-four million, five hundred and "
                "sixty-seven thousand, eight hundred and ninety"
            ),
            (
                "one, two, three, four, five, six, seven, eight, nine, zero, one, "
                "two, three, four, five, six, seven, eight, nine, zero"
            ),
            (
                "twelve, thirty-four, fifty-six, seventy-eight, ninety, twelve, "
                "thirty-four, fifty-six, seventy-eight, ninety"
            ),
            (
                "twelve, three forty-five, six seventy-eight, nine zero one, two thirty-four, five "
                "sixty-seven, eight ninety"
            ),
            (
                "twelve quintillion, three hundred and forty-five quadrillion, "
                "six hundred and seventy-eight trillion, nine hundred and one "
                "billion, two hundred and thirty-four million, five hundred and "
                "sixty-seven thousand, eight hundred and ninetieth"
            ),
        ],
        [
            "0.987654",
            "zero point nine eight seven six five four",
            "zero, point, nine, eight, seven, six, five, four",
            "zero, point, ninety-eight, seventy-six, fifty-four",
            "zero, point, nine eighty-seven, six fifty-four",
            "zeroth point nine eight seven six five four",
            "zero point nine eight seven six five fourth",
        ],
        [
            ".987654",
            "point nine eight seven six five four",
            "point, nine, eight, seven, six, five, four",
            "point, ninety-eight, seventy-six, fifty-four",
            "point, nine eighty-seven, six fifty-four",
            "point nine eight seven six five four",
            "point nine eight seven six five fourth",
        ],
        [
            "9.87654",
            "nine point eight seven six five four",
            "nine, point, eight, seven, six, five, four",
            "nine, point, eight, seventy-six, fifty-four",
            "nine, point, eighty-seven, six fifty-four",
            "ninth point eight seven six five four",
            "nine point eight seven six five fourth",
        ],
        [
            "98.7654",
            "ninety-eight point seven six five four",
            "nine, eight, point, seven, six, five, four",
            "ninety-eight, point, seventy-six, fifty-four",
            "ninety-eight, point, seven, six fifty-four",
            "ninety-eighth point seven six five four",
            "ninety-eight point seven six five fourth",
        ],
        [
            "987.654",
            "nine hundred and eighty-seven point six five four",
            "nine, eight, seven, point, six, five, four",
            "nine, eighty-seven, point, six, fifty-four",
            "nine eighty-seven, point, six fifty-four",
            "nine hundred and eighty-seventh point six five four",
            "nine hundred and eighty-seven point six five fourth",
        ],
        [
            "9876.54",
            "nine thousand, eight hundred and seventy-six point five four",
            "nine, eight, seven, six, point, five, four",
            "ninety-eight, seventy-six, point, fifty-four",
            "nine, eight seventy-six, point, fifty-four",
            "nine thousand, eight hundred and seventy-sixth point five four",
            "nine thousand, eight hundred and seventy-six point five fourth",
        ],
        [
            "98765.4",
            "ninety-eight thousand, seven hundred and sixty-five point four",
            "nine, eight, seven, six, five, point, four",
            "nine, eighty-seven, sixty-five, point, four",
            "ninety-eight, seven sixty-five, point, four",
            "ninety-eight thousand, seven hundred and sixty-fifth point four",
            "ninety-eight thousand, seven hundred and sixty-five point fourth",
        ],
        [
            "101.202.303",
            "one hundred and one point two zero two three zero three",
            "one, zero, one, point, two, zero, two, point, three, zero, three",
            "one, zero one, point, two, zero two, point, three, zero three",
            "one zero one, point, two zero two, point, three zero three",
        ],
        [
            "98765.",
            "ninety-eight thousand, seven hundred and sixty-five point",
            "nine, eight, seven, six, five, point",
            "nine, eighty-seven, sixty-five, point",
            "ninety-eight, seven sixty-five, point",
        ],
    ]

    p = inflect.engine()

    for i in nw:
        go(p, i)


def go(p, i):
    assert p.number_to_words(i[0]) == i[1]
    assert p.number_to_words(i[0], group=1) == i[2]
    assert p.number_to_words(i[0], group=2) == i[3]
    assert p.number_to_words(i[0], group=3) == i[4]
    if len(i) > 5:
        assert p.number_to_words(p.ordinal(i[0])) == i[5]
    if len(i) > 6:
        assert p.ordinal(p.number_to_words(i[0])) == i[6]
    else:
        if len(i) > 5:
            assert p.ordinal(p.number_to_words(i[0])) == i[5]

    # eq_ !eval { p.number_to_words(42, and=>); 1; };
    # eq_ $@ =~ 'odd number of';


def test_issue_131():
    p = inflect.engine()
    for nth_word in inflect.nth_suff:
        assert p.number_to_words(nth_word) == "zero"


def test_issue_242():
    # Numbers whose magnitude exceeds the largest known scale word must raise
    # the documented NumOutOfRangeError, not leak an uncaught IndexError from
    # an unchecked internal ``mill`` lookup.
    p = inflect.engine()
    for n in (10**36, 10**40, 10**100):
        with pytest.raises(inflect.NumOutOfRangeError):
            p.number_to_words(n)
    # A number just within range still converts.
    assert p.number_to_words(10**33) == "one decillion"


def test_number_to_currency():
    p = inflect.engine()
    assert (
        p.number_to_currency(100_020.56) == "one hundred thousand and twenty and 56/100"
    )
    assert (
        p.number_to_currency(1234)
        == "one thousand, two hundred and thirty-four and 00/100"
    )
    assert p.number_to_currency(0.07) == "zero and 07/100"
    assert p.number_to_currency(1.5) == "one and 50/100"
    assert p.number_to_currency("19.99") == "nineteen and 99/100"
    assert p.number_to_currency(101.01, andword="") == "one hundred one and 01/100"


def test_number_to_currency_rounds_half_up():
    p = inflect.engine()
    assert p.number_to_currency(2.675) == "two and 68/100"
    assert p.number_to_currency(2.674) == "two and 67/100"
    assert p.number_to_currency(Decimal("0.995")) == "one and 00/100"


def test_number_to_currency_large_amounts():
    p = inflect.engine()
    assert p.number_to_currency(10**26) == "one hundred septillion and 00/100"
    assert p.number_to_currency(Decimal("9999999999999999999999999999.995")) == (
        p.number_to_words(10**28) + " and 00/100"
    )
    assert p.number_to_currency(Decimal(10**35 - 1) + Decimal("0.995")) == (
        "one hundred decillion and 00/100"
    )
    assert p.number_to_currency(9.995) == "ten and 00/100"
    assert p.number_to_currency("0E+40") == "zero and 00/100"


def test_number_to_currency_ignores_global_decimal_context(monkeypatch):
    with localcontext() as context:
        context.prec = 5
        assert inflect.engine().number_to_currency(1234567.895) == (
            "one million, two hundred and thirty-four thousand, "
            "five hundred and sixty-seven and 90/100"
        )
    with localcontext() as context:
        context.prec, context.Emin, context.Emax = 1, 0, 9
        assert inflect.engine().number_to_currency("-0") == "zero and 00/100"
    monkeypatch.setattr(decimal.DefaultContext, "Emax", 2)
    monkeypatch.setattr(decimal.DefaultContext, "clamp", 1)
    assert inflect.engine().number_to_currency("123.45") == (
        "one hundred and twenty-three and 45/100"
    )


@pytest.mark.parametrize("num", [10**36, "1e36", "1e999999999"])
def test_number_to_currency_out_of_range(num):
    with pytest.raises(inflect.NumOutOfRangeError):
        inflect.engine().number_to_currency(num)


@pytest.mark.parametrize("num", [-0.004, "-0.001", Decimal("-0.00"), "-0"])
def test_number_to_currency_negative_zero(num):
    assert inflect.engine().number_to_currency(num) == "zero and 00/100"


@pytest.mark.parametrize("num", ["ten", "nan", "inf"])
def test_number_to_currency_bad_value(num):
    with pytest.raises(inflect.BadNumValueError):
        inflect.engine().number_to_currency(num)


def test_issue_217():
    # Groups of digits are aligned from the right, so a three digit number
    # with group=2 reads as "one, twenty-three" rather than "twelve, three".
    p = inflect.engine()
    assert p.number_to_words("123", group=2) == "one, twenty-three"
    assert p.number_to_words("1234", group=2) == "twelve, thirty-four"
    assert p.number_to_words("12345", group=2) == "one, twenty-three, forty-five"
    assert p.number_to_words("98765", group=3) == "ninety-eight, seven sixty-five"
    assert (
        p.number_to_words("1234567", group=3)
        == "one, two thirty-four, five sixty-seven"
    )
