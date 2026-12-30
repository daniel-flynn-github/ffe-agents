from ffe.actions.define import rank_pain_points
from ffe.roles.evaluator import total_scores
from ffe.workspace import slug


def test_pain_points_rank_by_high_impact_and_low_difficulty():
    ranked = rank_pain_points({"hard": [90, 90], "easy": [90, 10], "minor": [10, 10]})
    assert [(point.description, point.overall) for point in ranked] == [("easy", 90), ("hard", 50), ("minor", 50)]


def test_scores_are_added_as_numbers():
    evaluations = [[{"Idea name": ["a", "0"], "AVERAGE SCORE": ["", score]}] for score in ("7", "6.5")]
    assert total_scores(evaluations) == {"a": 13.5}


def test_slug_cannot_escape_the_workspace():
    assert slug("../../etc") == "etc"
    assert slug("..") == "unnamed"
    assert slug("AI/ML Pack") == "ai_ml_pack"
