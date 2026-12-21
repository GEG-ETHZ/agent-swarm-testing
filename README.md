# units

Small unit conversions in Python: temperature, distance and weight.

## Setup

Needs Python 3.12 and [uv](https://docs.astral.sh/uv/).

```
uv sync
```

## Use

From the repository's root, with `src` on the path (`PYTHONPATH=src uv run python`):

```python
from units.convert import to_kelvin, to_miles, to_pounds

to_kelvin(20, round_to=1)  # 293.1
to_miles(10)  # 6.21
to_pounds(2)  # 4.41
```

| Function | Converts | Rounding |
|---|---|---|
| `to_kelvin(celsius, round_to)` | degrees Celsius to kelvin | `round_to` decimals |
| `to_miles(km)` | kilometres to miles | two decimals |
| `to_pounds(kg)` | kilograms to pounds | two decimals |

## Wanted

Conversions people have asked for and that do not exist yet: stone (from kilograms) and
kilometres (from miles).

## Tests

```
make test
```

Runs the tests with pytest.
