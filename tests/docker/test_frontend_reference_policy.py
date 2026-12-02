from pathlib import Path

import pytest
from tests.docker.check_frontend_security import REFERENCE_URLS, check_reference_urls


def test_documented_references_are_navigation_only(tmp_path: Path) -> None:
    catalog = tmp_path / "config/weatherReferences.ts"
    catalog.parent.mkdir()
    catalog.write_text("\n".join(f"{{ href: '{url}' }}" for url in sorted(REFERENCE_URLS)))
    check_reference_urls(tmp_path)
    catalog.write_text(catalog.read_text() + "\nfetch('https://unknown.example')")
    with pytest.raises(AssertionError):
        check_reference_urls(tmp_path)


@pytest.mark.parametrize("source", [
    "const endpoint = 'https://unknown.example'",
    "const endpoint = 'http://unknown.example'",
    "const endpoint = 'https://www.weather.gov/media/epz/mesonet/CWOP-WMO8.pdf'",
])
def test_components_cannot_embed_external_endpoints(tmp_path: Path, source: str) -> None:
    (tmp_path / "Forecast.vue").write_text(source)
    with pytest.raises(AssertionError):
        check_reference_urls(tmp_path)
