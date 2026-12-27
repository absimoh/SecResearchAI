"""Data models for research inputs and generated briefs."""

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True)
class Source:
    title: str
    url: str
    publisher: str = ""
    published: str = ""
    excerpt: str = ""


@dataclass(frozen=True)
class ResearchInput:
    topic: str
    context: str = ""
    sources: tuple[Source, ...] = ()


@dataclass
class ResearchBrief:
    topic: str
    executive_summary: str
    key_findings: list[str] = field(default_factory=list)
    defensive_recommendations: list[str] = field(default_factory=list)
    limitations: list[str] = field(default_factory=list)
    sources: list[dict[str, str]] = field(default_factory=list)
    generated_by: str = "template"

    def as_dict(self) -> dict[str, Any]:
        return asdict(self)
