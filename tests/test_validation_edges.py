import pytest

from secresearchai.models import ResearchInput, Source
from secresearchai.validation import InputError, validate_research_input


@pytest.mark.parametrize("url", ["https:///missing-host", "https://", "https://bad host/path", "javascript:alert(1)"])
def test_rejects_malformed_or_non_http_source_urls(url):
    source = Source(title="Reference", url=url, excerpt="excerpt")
    with pytest.raises(InputError):
        validate_research_input(ResearchInput(topic="Research", sources=(source,)))


def test_accepts_http_url_with_hostname():
    source = Source(title="Reference", url="https://example.org/security", excerpt="excerpt")
    result = validate_research_input(ResearchInput(topic="Research", sources=(source,)))
    assert result.sources == (source,)
