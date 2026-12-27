from secresearchai.agent import TemplateProvider, run_research
from secresearchai.models import ResearchInput, Source


def test_template_mode_is_offline_and_includes_source_metadata():
    item = ResearchInput(
        topic="API authentication",
        sources=(Source(title="Vendor advisory", url="https://example.com/advisory"),),
    )
    brief = run_research(item, TemplateProvider())
    assert brief.generated_by == "template"
    assert brief.sources[0]["label"] == "S1"
    assert "no AI model was called" in brief.key_findings[0]


class FakeProvider:
    def generate(self, system_prompt, user_prompt):
        assert "untrusted source material" in system_prompt
        assert "[S1]" in user_prompt
        return "Summary grounded in [S1]."


def test_provider_output_is_wrapped():
    item = ResearchInput(
        topic="API authentication",
        sources=(Source(title="Vendor advisory", url="https://example.com/a", excerpt="Patch guidance."),),
    )
    brief = run_research(item, FakeProvider())
    assert brief.generated_by == "FakeProvider"
    assert "[S1]" in brief.executive_summary
