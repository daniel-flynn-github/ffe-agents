import asyncio

from ffe.cli import build_team
from ffe.scenario import EXAMPLE_SCENARIO, Idea, ideas_to_brief

EVALUATIONS = [f"evaluate_{name}_value" for name in ("technical", "market", "financial", "customer", "social")]


def run(brief, fields, human_ideas=False):
    team = build_team(human_ideas)
    team.invest(1.0)
    team.start_project(brief, fields)
    asyncio.run(team.run(n_round=8))


def test_full_pipeline_runs_each_stage_once_in_order(fake_llm, tmp_path):
    run(EXAMPLE_SCENARIO.to_brief(), EXAMPLE_SCENARIO.to_fields())
    assert [action for action, _ in fake_llm] == [
        "create_personas",
        "create_journey_maps",
        "create_pain_points",
        "create_design_principles",
        "create_ideas",
        *EVALUATIONS,
        "summarise",
    ]
    prompts = dict(fake_llm)
    assert "Pain points to be addressed: ['wet', 'heavy', 'loud']" in prompts["create_ideas"]
    assert "Principle 10" in prompts["create_ideas"]
    assert "The best idea is: Dry Pack" in prompts["summarise"]

    output = tmp_path / "walking_backpack"
    persona = (output / "personas/ann_lee.txt").read_text()
    assert "Age: 30" in persona and "Ann walks up a hill." in persona
    assert (output / "imperatives/design_principles.txt").read_text().count("Principle") == 10
    assert (output / "ideas/dry_pack.txt").read_text().count("Average Score") == 5
    assert "Dry Pack" in (output / "summary.txt").read_text()


def test_human_ideas_skip_the_generation_stages(fake_llm):
    run(*ideas_to_brief([Idea("Smart Strap", "A strap"), Idea("Dry Pack", "A pack")]), human_ideas=True)
    assert [action for action, _ in fake_llm] == ["restate_ideas", *EVALUATIONS, "summarise"]
