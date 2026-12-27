"""Input validation and safe-scope checks."""

from urllib.parse import urlsplit

from .models import ResearchInput

MAX_TOPIC_LENGTH = 200
MAX_CONTEXT_LENGTH = 20_000
MAX_SOURCES = 30
MAX_EXCERPT_LENGTH = 8_000


class InputError(ValueError):
    """Raised when research input is invalid or outside supported scope."""


def _valid_source_url(value: str) -> bool:
    if not isinstance(value, str) or any(char.isspace() for char in value):
        return False
    try:
        parsed = urlsplit(value)
        return parsed.scheme in {"http", "https"} and bool(parsed.hostname)
    except ValueError:
        return False


def validate_research_input(item: ResearchInput) -> ResearchInput:
    if not isinstance(item.topic, str):
        raise InputError("Topic must be text.")
    topic = item.topic.strip()
    if not topic:
        raise InputError("Topic must not be empty.")
    if len(topic) > MAX_TOPIC_LENGTH:
        raise InputError(f"Topic must be {MAX_TOPIC_LENGTH} characters or fewer.")
    if not isinstance(item.context, str) or len(item.context) > MAX_CONTEXT_LENGTH:
        raise InputError(f"Context must be text and {MAX_CONTEXT_LENGTH} characters or fewer.")
    if len(item.sources) > MAX_SOURCES:
        raise InputError(f"At most {MAX_SOURCES} sources are supported.")

    for index, source in enumerate(item.sources, start=1):
        if not isinstance(source.title, str) or not source.title.strip():
            raise InputError(f"Source {index} must have a title.")
        if not _valid_source_url(source.url):
            raise InputError(f"Source {index} URL must be a valid HTTP or HTTPS URL with a host.")
        if not isinstance(source.excerpt, str) or len(source.excerpt) > MAX_EXCERPT_LENGTH:
            raise InputError(f"Source {index} excerpt must be text and no longer than {MAX_EXCERPT_LENGTH} characters.")

    return ResearchInput(topic=topic, context=item.context.strip(), sources=item.sources)
