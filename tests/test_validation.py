import pytest

from secresearchai.models import ResearchInput, Source
from secresearchai.validation import InputError, validate_research_input


def test_valid_input_is_trimmed():
    result = validate_research_input(ResearchInput(topic="  API security  "))
    assert result.topic == "API security"


def test_empty_topic_is_rejected():
    with pytest.raises(InputError):
        validate_research_input(ResearchInput(topic=" "))


def test_source_requires_http_url():
    source = Source(title="Docs", url="file:///tmp/docs", excerpt="text")
    with pytest.raises(InputError):
        validate_research_input(ResearchInput(topic="API security", sources=(source,)))
