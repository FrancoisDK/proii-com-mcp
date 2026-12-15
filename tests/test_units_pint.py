"""Check the unit table against pint, an independent unit library.

The factors in ``units.py`` were typed by hand. This module converts the same
values with pint and fails if the two disagree, so a mistyped factor is caught
by a test rather than by a wrong number in a report.
"""

from __future__ import annotations

import pytest

from proii_com_mcp import units

pint = pytest.importorskip("pint")

_ureg = pint.UnitRegistry()
# Pint has no built-in "million" prefix for these two, so they are defined here.
_ureg.define("MMSCFD = 1e6 * ft ** 3 / day = MMscfd")
_ureg.define("MMBtu = 1e6 * Btu")
_ureg.define("lbmol = 453.59237 * mol")
# Pint's default barrel is the 31.5 gallon beer barrel. PRO/II is a petroleum
# simulator, so a barrel here is the 42 gallon oil barrel.
_ureg.define("oil_barrel = 42 * gallon = bbl_oil")

# How a table symbol is spelled in pint. Only symbols pint does not know, or
# spells differently, need an entry.
PINT_SYMBOL = {
    "kg-mol/s": "kmol / s",
    "kmol/h": "kmol / h",
    "lbmol/h": "lbmol / h",
    "kg/kg-mol": "kg / kmol",
    "kJ/kg-K": "kJ / kg / K",
    "Btu/lb-F": "Btu / lb / degR",
    "Pa-s": "Pa * s",
    "lb/ft-s": "lb / ft / s",
    "kg/cm2": "kilogram_force / cm ** 2",
    "MMSCFD": "MMSCFD",
    "MMBtu/h": "MMBtu / h",
    "m3/s": "m ** 3 / s",
    "m3/h": "m ** 3 / h",
    "m3/d": "m ** 3 / d",
    "ft3/h": "ft ** 3 / h",
    "kg/m3": "kg / m ** 3",
    "g/cm3": "g / cm ** 3",
    "kg/L": "kg / L",
    "lb/ft3": "lb / ft ** 3",
    "m2": "m ** 2",
    "cm2": "cm ** 2",
    "ft2": "ft ** 2",
    "in2": "in ** 2",
    "J/kg-K": "J / kg / K",
    "m3": "m ** 3",
    "ft3": "ft ** 3",
    "bbl": "oil_barrel",
    "bbl/d": "oil_barrel / day",
    "gal": "gallon",
    "C": "degC",
    "F": "degF",
    "R": "degR",
}


def pint_unit(symbol):
    """Return the pint unit a table symbol stands for."""
    return _ureg.parse_units(PINT_SYMBOL.get(symbol, symbol))


def pint_convert(value, source, target):
    """Convert a value the way pint does."""
    return _ureg.Quantity(value, pint_unit(source)).to(pint_unit(target)).magnitude


def si_base(family):
    """Return the symbol of a family's SI base unit."""
    return next(s for s, u in units.FAMILIES[family].items() if u.factor == 1.0 and u.offset == 0.0)


@pytest.mark.parametrize("family", sorted(units.FAMILIES))
def test_every_unit_matches_pint(family):
    """Each unit agrees with pint when a reading of 1 is expressed in the SI base."""
    base = si_base(family)
    for symbol in units.FAMILIES[family]:
        ours = units.convert(1.0, symbol, base)
        theirs = pint_convert(1.0, symbol, base)
        assert ours == pytest.approx(theirs, rel=1e-9), symbol


def test_pint_agrees_on_temperature_offsets():
    """Temperature is the one family whose zero point moves between units."""
    for symbol in ("C", "F"):
        ours = units.convert(0.0, symbol, "K")
        theirs = pint_convert(0.0, symbol, "K")
        assert ours == pytest.approx(theirs, abs=1e-9), symbol


def test_pint_agrees_on_every_pair_in_a_family():
    """Converting through the SI base matches pint for every pair of units."""
    value = 123.456
    for members in units.FAMILIES.values():
        for source in members:
            for target in members:
                ours = units.convert(value, source, target)
                theirs = pint_convert(value, source, target)
                assert ours == pytest.approx(theirs, rel=1e-9), f"{source} -> {target}"


def test_pint_agrees_on_the_proii_codes():
    """Each PRO/II code maps to a unit pint knows, so it is a real quantity."""
    for code, si in units.PROII_CODE_TO_SI.items():
        assert pint_unit(si) is not None, code
