from __future__ import annotations

from dataclasses import dataclass
from typing import Any


UNIT_PROFILES = {
    "Raw": {
        "temperature": "K",
        "pressure": "kPa",
        "mass_flow": "kg/s",
        "molar_flow": "kg-mol/s",
        "volume_flow": "m3/s",
        "energy_per_mass": "kJ/kg",
    },
    "Metric": {
        "temperature": "C",
        "pressure": "kPa",
        "mass_flow": "kg/h",
        "molar_flow": "kmol/h",
        "volume_flow": "m3/h",
        "energy_per_mass": "kJ/kg",
    },
    "Imperial": {
        "temperature": "F",
        "pressure": "psi",
        "mass_flow": "lb/h",
        "molar_flow": "lbmol/h",
        "volume_flow": "ft3/h",
        "energy_per_mass": "Btu/lb",
    },
}


@dataclass(frozen=True)
class DisplayValue:
    value: str
    unit: str = ""


def _to_float(value: Any) -> float | None:
    try:
        if isinstance(value, bool):
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def _format_number(value: float) -> str:
    if value.is_integer():
        return str(int(value))
    return f"{value:.6g}"


def _classify_property(label: str) -> str | None:
    lowered = label.lower()
    if "temperature" in lowered or lowered in {"ibp", "fbp", "5%", "10%", "30%", "50%", "70%", "90%", "95%"}:
        return "temperature"
    if "pressure" in lowered or "rvp" in lowered or "vapor pressure" in lowered:
        return "pressure"
    if "molar rate" in lowered or "mole rate" in lowered or "mol rate" in lowered:
        return "molar_flow"
    if "mass rate" in lowered or "mass flow" in lowered or "rate" in lowered:
        return "mass_flow"
    if "volume rate" in lowered or "vol rate" in lowered or "volume flow" in lowered:
        return "volume_flow"
    if "enthalpy" in lowered or "heat capacity" in lowered or "heat flow" in lowered or "energy" in lowered:
        return "energy_per_mass"
    return None


def _convert_temperature(value: float, target_unit: str) -> float:
    if target_unit == "C":
        return value - 273.15
    if target_unit == "F":
        return (value - 273.15) * 9.0 / 5.0 + 32.0
    return value


def _convert_pressure(value: float, target_unit: str) -> float:
    if target_unit == "psi":
        return value * 0.1450377377
    return value


def _convert_mass_flow(value: float, target_unit: str) -> float:
    if target_unit == "kg/h":
        return value * 3600.0
    if target_unit == "lb/h":
        return value * 2.2046226218 * 3600.0
    return value


def _convert_molar_flow(value: float, target_unit: str) -> float:
    if target_unit in {"kmol/h", "lbmol/h"}:
        return value * 3600.0
    return value


def _convert_volume_flow(value: float, target_unit: str) -> float:
    if target_unit == "m3/h":
        return value * 3600.0
    if target_unit == "ft3/h":
        return value * 35.3146667215 * 3600.0
    return value


def _convert_energy_per_mass(value: float, target_unit: str) -> float:
    if target_unit == "Btu/lb":
        return value * 0.4299226139
    return value


def convert_display_value(label: str, value: Any, profile_name: str) -> DisplayValue:
    numeric_value = _to_float(value)
    if numeric_value is None:
        return DisplayValue(value=str(value), unit="")

    profile = UNIT_PROFILES.get(profile_name, UNIT_PROFILES["Raw"])
    category = _classify_property(label)

    if category == "temperature":
        target_unit = profile["temperature"]
        converted = _convert_temperature(numeric_value, target_unit)
        return DisplayValue(value=_format_number(converted), unit=target_unit)

    if category == "pressure":
        target_unit = profile["pressure"]
        converted = _convert_pressure(numeric_value, target_unit)
        return DisplayValue(value=_format_number(converted), unit=target_unit)

    if category == "mass_flow":
        target_unit = profile["mass_flow"]
        converted = _convert_mass_flow(numeric_value, target_unit)
        return DisplayValue(value=_format_number(converted), unit=target_unit)

    if category == "molar_flow":
        target_unit = profile["molar_flow"]
        converted = _convert_molar_flow(numeric_value, target_unit)
        return DisplayValue(value=_format_number(converted), unit=target_unit)

    if category == "volume_flow":
        target_unit = profile["volume_flow"]
        converted = _convert_volume_flow(numeric_value, target_unit)
        return DisplayValue(value=_format_number(converted), unit=target_unit)

    if category == "energy_per_mass":
        target_unit = profile["energy_per_mass"]
        converted = _convert_energy_per_mass(numeric_value, target_unit)
        return DisplayValue(value=_format_number(converted), unit=target_unit)

    return DisplayValue(value=_format_number(numeric_value), unit="")


def format_display_text(label: str, value: Any, profile_name: str) -> str:
    display_value = convert_display_value(label, value, profile_name)
    if display_value.unit:
        return f"{display_value.value} {display_value.unit}"
    return display_value.value