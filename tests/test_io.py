import json

from secresearchai.io import load_research_input, render_markdown
from secresearchai.agent import run_research


def test_load_and_render_sample(tmp_path):
    source = tmp_path / "input.json"
    source.write_text(json.dumps({"topic": "API security", "sources": []}), encoding="utf-8")
    item = load_research_input(source)
    brief = run_research(item)
    rendered = render_markdown(brief)
    assert "# Security Research Brief: API security" in rendered
    assert "Limitations" in rendered
