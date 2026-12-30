import json

import pytest

from metagpt.provider.openai_api import OpenAIGPTAPI

DIMENSIONS = {
    "evaluate_technical_value": [
        "PRODUCTIVITY",
        "FUNCTIONALITY",
        "RELIABILITY",
        "SAFETY",
        "ECOLOGICALLY",
        "AESTHETICS",
    ],
    "evaluate_market_value": ["COMPETITION", "BUYER", "MARKET"],
    "evaluate_financial_value": ["SALES VOLUME", "RATE OF RETURN", "PAYBACK TIME"],
    "evaluate_customer_value": ["NECESSITY", "NOVELTY", "USEFULNESS", "USABILITY"],
    "evaluate_social_value": ["IMPORTANCE", "EMPHASIS", "COMMITMENT", "AFFORDABILITY"],
}
IDEAS = [{"Idea name": "Smart Strap", "Description": "A strap"}, {"Idea name": "Dry Pack", "Description": "A pack"}]
# Dry Pack wins overall although Smart Strap has the higher technical value.
SCORES = {"Smart Strap": ["8", "2", "2", "2", "2"], "Dry Pack": ["7", "9", "9", "9", "9"]}


def reply_for(action: str) -> dict:
    project = {"Project name": "Walking_Backpack"}
    if action in DIMENSIONS:
        round_ = list(DIMENSIONS).index(action)
        return project | {
            "Values": [
                {
                    "Idea name": [name, "0"],
                    **{criterion: ["because", "5"] for criterion in DIMENSIONS[action]},
                    "AVERAGE SCORE": ["overall", scores[round_]],
                }
                for name, scores in SCORES.items()
            ]
        }
    return (
        project
        | {
            "create_personas": {"Personas": [{"Name": "Ann Lee", "Age": "30"}]},
            "create_journey_maps": {"Journey Maps": {"Ann Lee": "Ann walks up a hill."}},
            "create_pain_points": {
                "Persona specific pain points": {"Ann Lee": ["wet", "heavy", "ugly", "loud"]},
                "Ranked pain points": {"wet": [90, 10], "ugly": [10, 90], "heavy": [80, 40], "loud": [50, 50]},
            },
            "create_design_principles": {f"Principle {i}": f"Rule {i}" for i in range(1, 11)},
            "create_ideas": {"Ideas": IDEAS},
            "restate_ideas": {"Ideas": IDEAS},
            "summarise": {"Idea name": "Dry Pack", "Idea description": "A pack", "Idea justification": "Best"},
        }[action]
    )


MARKERS = {
    "create 5 customer personas": "create_personas",
    "create journeys maps": "create_journey_maps",
    "analyse journey maps": "create_pain_points",
    "identify design principles": "create_design_principles",
    "create innovation ideas": "create_ideas",
    "repeat back the idea": "restate_ideas",
    "summarise the innovation idea": "summarise",
    "1) PRODUCTIVITY": "evaluate_technical_value",
    "1) COMPETITION": "evaluate_market_value",
    "1) SALES VOLUME": "evaluate_financial_value",
    "1) NECESSITY": "evaluate_customer_value",
    "1) IMPORTANCE": "evaluate_social_value",
}


@pytest.fixture
def fake_llm(monkeypatch, tmp_path):
    """Replace the OpenAI call with canned replies. Returns the list of (action, prompt) calls made."""
    monkeypatch.setattr("metagpt.llm.CONFIG.openai_api_key", "test")
    monkeypatch.setattr("ffe.workspace.WORKSPACE_ROOT", tmp_path)
    calls = []

    async def aask(self, msg, system_msgs=None):
        action = next(name for marker, name in MARKERS.items() if marker in msg)
        calls.append((action, msg))
        return f"[CONTENT]\n{json.dumps(reply_for(action))}\n[/CONTENT]"

    monkeypatch.setattr(OpenAIGPTAPI, "aask", aask)
    return calls
