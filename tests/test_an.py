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


def test_an_number_and_letter_digit():
    p = inflect.engine()

    # Numbers spoken with a vowel sound take "an".
    assert p.a("8GB drive") == "an 8GB drive"
    assert p.a("11th hour") == "an 11th hour"
    assert p.a("18-wheel truck") == "an 18-wheel truck"
    assert p.a("80% discount") == "an 80% discount"
    assert p.a("800 dollar bill") == "an 800 dollar bill"
    assert p.a("18,000 people") == "an 18,000 people"

    # Numbers spoken starting with a consonant sound keep "a",
    # including ones whose later groups start with a vowel sound.
    assert p.a("7GB drive") == "a 7GB drive"
    assert p.a("12th hour") == "a 12th hour"
    assert p.a("110 volt outlet") == "a 110 volt outlet"
    assert p.a("180 degree turn") == "a 180 degree turn"
    assert p.a("1,800 people") == "a 1,800 people"

    # A bare letter spoken by name before a digit, as in model names.
    assert p.a("X86 chip") == "an X86 chip"
    assert p.a("M16 rifle") == "an M16 rifle"
    assert p.a("B2 bomber") == "a B2 bomber"
