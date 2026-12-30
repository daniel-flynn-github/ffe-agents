from ffe.actions import (
    CreateIdeas,
    EvaluateCustomerValue,
    EvaluateFinancialValue,
    EvaluateMarketValue,
    EvaluateSocialValue,
    EvaluateTechnicalValue,
    RestateIdeas,
)
from ffe.roles.base import FFERole
from metagpt.logs import logger
from metagpt.schema import Message

BEST_IDEA_PREFIX = "The best idea is: "


def total_scores(evaluations: list[list[dict]]) -> dict[str, float]:
    """Sum each idea's average score over the dimensions of value."""
    totals: dict[str, float] = {}
    for ideas in evaluations:
        for idea in ideas:
            name = idea["Idea name"][0]
            totals[name] = totals.get(name, 0.0) + float(idea["AVERAGE SCORE"][1])
    return totals


class Evaluator(FFERole):
    """Deliver: scores every idea on five dimensions of value and picks the best."""

    def __init__(self):
        super().__init__(
            name="Expert",
            profile="Evaluator",
            goal="Given a innovation idea and the context of a company, evaluate the idea",
            constraints="If you have independent knowledge of the company or the field it is part of, incorporate it. "
            "If not, only use the context provided. Make assumptions and be bold with your responses.",
            actions=[
                EvaluateTechnicalValue,
                EvaluateMarketValue,
                EvaluateFinancialValue,
                EvaluateCustomerValue,
                EvaluateSocialValue,
            ],
            watch=[CreateIdeas, RestateIdeas],
        )

    def context_for(self, action):
        return self.brief.content + self.trigger.content

    async def _act_by_order(self) -> Message:
        """Publish the winning idea with its scores, most recent evaluation first."""
        evaluations = []
        for state in range(len(self._states)):
            self._set_state(state)
            message = await self._act()
            evaluations.append(message.instruct_content.dict()["Values"])

        totals = total_scores(evaluations)
        best = max(totals, key=totals.get)
        logger.info(f"Idea scores: {totals}")
        rows = [idea for ideas in reversed(evaluations) for idea in ideas if idea["Idea name"][0] == best]
        message.content = f"{BEST_IDEA_PREFIX}{best}\n" + "".join(f"{row}\n" for row in rows)
        return message
