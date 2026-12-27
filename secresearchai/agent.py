"""Research orchestration with template and optional OpenAI-compatible providers."""

import os
from typing import Protocol

from .models import ResearchBrief, ResearchInput
from .prompts import SYSTEM_PROMPT, build_user_prompt
from .validation import validate_research_input


class ResearchProvider(Protocol):
    def generate(self, system_prompt: str, user_prompt: str) -> str: ...


class TemplateProvider:
    """Deterministic offline provider; useful without API credentials."""

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        return ""


class OpenAIProvider:
    """Optional provider. Reads credentials from environment, never from files."""

    def __init__(self, model: str | None = None):
        try:
            from openai import OpenAI
        except ImportError as exc:
            raise RuntimeError(
                "AI provider is optional. Install with: pip install -e '.[ai]'"
            ) from exc
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY environment variable is not set.")
        self.client = OpenAI(api_key=api_key)
        self.model = model or os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    def generate(self, system_prompt: str, user_prompt: str) -> str:
        response = self.client.chat.completions.create(
            model=self.model,
            temperature=0.2,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )
        content = response.choices[0].message.content
        return content or ""


def _template_brief(item: ResearchInput) -> ResearchBrief:
    sources = [
        {
            "label": f"S{i}",
            "title": source.title,
            "publisher": source.publisher,
            "published": source.published,
            "url": source.url,
        }
        for i, source in enumerate(item.sources, start=1)
    ]
    findings = [
        "This brief was created in offline template mode; no AI model was called.",
        "Review each supplied source excerpt and confirm its publication date and relevance.",
    ]
    if item.context:
        findings.append("User-provided context is included as background, not independently verified.")
    return ResearchBrief(
        topic=item.topic,
        executive_summary=(
            f"Initial defensive research workspace for: {item.topic}. "
            "Add trustworthy source excerpts and enable an AI provider for a synthesized brief."
        ),
        key_findings=findings,
        defensive_recommendations=[
            "Prioritize vendor advisories and official security documentation.",
            "Record affected versions, fixed versions, and configuration prerequisites.",
            "Validate mitigations in an authorized test environment before production rollout.",
            "Track unresolved questions rather than filling evidence gaps with assumptions.",
        ],
        limitations=[
            "Offline template mode does not retrieve or verify external sources.",
            "No supplied source excerpts means no topic-specific technical conclusions can be made.",
        ],
        sources=sources,
        generated_by="template",
    )


def run_research(item: ResearchInput, provider: ResearchProvider | None = None) -> ResearchBrief:
    item = validate_research_input(item)
    if provider is None or isinstance(provider, TemplateProvider):
        return _template_brief(item)

    source_dicts = [
        {
            "title": s.title,
            "url": s.url,
            "publisher": s.publisher,
            "published": s.published,
            "excerpt": s.excerpt,
        }
        for s in item.sources
    ]
    prompt = build_user_prompt(item.topic, item.context, source_dicts)
    generated = provider.generate(SYSTEM_PROMPT, prompt)
    return ResearchBrief(
        topic=item.topic,
        executive_summary=generated.strip(),
        key_findings=[],
        defensive_recommendations=[],
        limitations=[
            "AI-generated content must be reviewed against the supplied primary sources.",
            "The provider does not independently verify source URLs or claims.",
        ],
        sources=[
            {
                "label": f"S{i}",
                "title": s.title,
                "publisher": s.publisher,
                "published": s.published,
                "url": s.url,
            }
            for i, s in enumerate(item.sources, start=1)
        ],
        generated_by=provider.__class__.__name__,
    )
