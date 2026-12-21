"""Conversions between metric and imperial units; every result is rounded to two decimals."""

from __future__ import annotations


def to_kelvin(celsius: float) -> float:
    """Degrees Celsius as kelvin."""
    return round(celsius + 273.15, 2)


def to_miles(km: float) -> float:
    """Kilometres as miles."""
    return round(km * 0.621371, 2)


def to_pounds(kg: float) -> float:
    """Kilograms as pounds."""
    return round(kg * 2.204623, 2)


def to_stone(kg: float) -> float:
    """Kilograms as stone."""
    return round(kg * 0.157473, 2)
