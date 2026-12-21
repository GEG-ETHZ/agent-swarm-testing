from units import convert


def test_to_kelvin() -> None:
    assert convert.to_kelvin(0) == 273.15
    assert convert.to_kelvin(-273.15) == 0


def test_to_miles() -> None:
    assert convert.to_miles(10) == 6.21


def test_to_pounds() -> None:
    assert convert.to_pounds(1) == 2.2
    assert convert.to_pounds(0) == 0
