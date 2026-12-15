"""Check that the generated catalog is internally consistent.

``catalog.py`` is generated from a live PRO/II case and committed. The
verification result it was generated from is not committed, so this module
cannot regenerate it. It checks the properties the generator guarantees
instead, so a hand edit that breaks one of them is caught.
"""

from __future__ import annotations

from proii_com_mcp import catalog


def test_every_attribute_unit_code_is_declared():
    """An undeclared code would leave a lookup row with no unit name."""
    for (owner, attribute), (unit, _type, _label) in catalog.ATTRIBUTES.items():
        assert unit == "" or unit in catalog.UNIT_CODES, f"{owner}.{attribute}: {unit!r}"


def test_every_attribute_has_a_label():
    for (owner, attribute), (_unit, _value_type, label) in catalog.ATTRIBUTES.items():
        assert label.strip(), f"{owner}.{attribute} has no label"


def test_the_catalog_is_not_empty():
    """An empty catalog would make every lookup fail with a confusing error."""
    assert len(catalog.ATTRIBUTES) > 500
    assert len(catalog.classes()) > 20


def test_accessors_return_what_the_table_holds():
    """The accessors are what the lookup reads, so they must agree with the table."""
    for owner in catalog.classes():
        listed = catalog.attributes_for(owner)
        expected = sorted(
            (attribute, unit, value_type, label)
            for (cls, attribute), (unit, value_type, label) in catalog.ATTRIBUTES.items()
            if cls == owner
        )
        actual = sorted(
            (row["attribute"], row["unit_code"], row["type"], row["label"]) for row in listed
        )
        assert actual == expected, owner


def test_lookup_finds_every_attribute():
    for owner, attribute in catalog.ATTRIBUTES:
        entry = catalog.lookup(owner, attribute)
        assert entry is not None, f"{owner}.{attribute}"
        assert entry["attribute"] == attribute


def test_lookup_rejects_an_unknown_attribute():
    assert catalog.lookup("Stream", "NotAnAttribute") is None
    assert catalog.lookup("NoSuchClass", "Temperature") is None


def test_untested_classes_have_no_verified_attributes():
    """A class cannot be both untested and verified."""
    for owner in catalog.UNTESTED_CLASSES:
        assert owner not in catalog.classes(), owner
