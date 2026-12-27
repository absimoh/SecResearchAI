"""Input validation and safe-scope checks."""

from .models import ResearchInput

MAX_TOPIC_LENGTH = 200
MAX_CONTEXT_LENGTH = 20_000
MAX_SOURCES = 30
MAX_EXCERPT_LENGTH = 8_000


class InputError(ValueError):
    """Raised when research input is invalid or outside supported scope."""


def validate_research_input(item: ResearchInput) -> ResearchInput:
    topic = item.topic.strip()
    if not topic:
        raise InputError("Topic must not be empty.")
    if len(topic) > MAX_TOPIC_LENGTH:
        raise InputError(f"Topic must be {MAX_TOPIC_LENGTH} characters or fewer.")
    if len(item.context) > MAX_CONTEXT_LENGTH:
        raise InputError(f"Context must be {MAX_CONTEXT_LENGTH} characters or fewer.")
    if len(item.sources) > MAX_SOURCES:
        raise InputError(f"At most {MAX_SOURCES} sources are supported.")

    for index, source in enumerate(item.sources, start=1):
        if not source.title.strip():
            raise InputError(f"Source {index} must have a title.")
        if not source.url.startswith(("https://", "http://")):
            raise InputError(f"Source {index} URL must use HTTP or HTTPS.")
        if len(source.excerpt) > MAX_EXCERPT_LENGTH:
            raise InputError(f"Source {index} excerpt is too long.")

    return ResearchInput(topic=topic, context=item.context.strip(), sources=item.sources)
