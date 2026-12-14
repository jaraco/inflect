import inflect


def test_an():
    p = inflect.engine()

    assert p.an("cat") == "a cat"
    assert p.an("ant") == "an ant"
    assert p.an("a") == "an a"
    assert p.an("b") == "a b"
    assert p.an("honest cat") == "an honest cat"
    assert p.an("dishonest cat") == "a dishonest cat"
    assert p.an("Honolulu sunset") == "a Honolulu sunset"
    assert p.an("mpeg") == "an mpeg"
    assert p.an("onetime holiday") == "a onetime holiday"
    assert p.an("Ugandan person") == "a Ugandan person"
    assert p.an("Ukrainian person") == "a Ukrainian person"
    assert p.an("Unabomber") == "a Unabomber"
    assert p.an("unanimous decision") == "a unanimous decision"
    assert p.an("US farmer") == "a US farmer"
    assert p.an("wild PIKACHU appeared") == "a wild PIKACHU appeared"


def test_an_abbreviation():
    p = inflect.engine()

    assert p.an("YAML code block") == "a YAML code block"
    assert p.an("Core ML function") == "a Core ML function"
    assert p.an("JSON code block") == "a JSON code block"


def test_an_numerals():
    p = inflect.engine()

    assert p.an("8") == "an 8"
    assert p.an("11") == "an 11"
    assert p.an("18") == "an 18"
    assert p.an("80") == "an 80"
    assert p.an("800") == "an 800"
    assert p.an("8th") == "an 8th"
    assert p.an("11th") == "an 11th"
    assert p.an("18th") == "an 18th"
    assert p.an("1100") == "an 1100"
    assert p.an("11,000") == "an 11,000"
    assert p.an("1") == "a 1"
    assert p.an("110") == "a 110"
    assert p.an("180") == "a 180"
    assert p.an("2nd") == "a 2nd"
