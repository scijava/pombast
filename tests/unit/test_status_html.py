"""Tests for the status HTML report helpers."""

from pombast.status._html import _nexus_link


def test_nexus_link_uses_v3_search() -> None:
    link = _nexus_link(
        "org.scijava", "scijava-common", "2.101.0", "https://maven.scijava.org"
    )
    assert link == (
        '<a href="https://maven.scijava.org/#browse/search/generic='
        "group.raw%3Dorg.scijava%20AND%20name.raw%3Dscijava-common"
        '%20AND%20version%3D2.101.0">2.101.0</a>'
    )


def test_nexus_link_without_base_is_plain_version() -> None:
    assert _nexus_link("org.scijava", "scijava-common", "2.101.0", "") == "2.101.0"
