"""Stage 4, Deliver: score every idea on five dimensions of value, then report on the best one.

The dimensions and criteria follow Stevanovic et al. (2015).
"""

from ffe.actions.base import StructuredAction
from ffe.workspace import project_dir, slug, write


class EvaluateValue(StructuredAction):
    """Score every idea on one dimension. Subclasses choose the prompt and its criteria."""

    title: str
    criteria: tuple[str, ...]
    output_mapping = {"Project name": (str, ...), "Values": (list[dict[str, list[str]]], ...)}

    def save(self, project, fields):
        folder = project_dir(project, "ideas")
        for idea in fields["Values"]:
            write(folder / f"{slug(idea['Idea name'][0])}.txt", self.format_scores(idea), append=True)

    def format_scores(self, idea: dict[str, list[str]]) -> str:
        lines = [f"\n\n{self.title}:\n"]
        for criterion in self.criteria:
            reasoning, score = idea[criterion][:2]
            lines.append(f"\t{criterion.capitalize()}:\n\t\tScore: {score}\n\t\tReasoning: {reasoning}")
        reasoning, score = idea["AVERAGE SCORE"][:2]
        lines.append(f"\nSummary: {reasoning}\n\tAverage Score: {score}\n")
        return "\n".join(lines)


class EvaluateTechnicalValue(EvaluateValue):
    title = "TECHNICAL VALUE"
    prompt_name = "evaluate_technical_value"
    criteria = ("PRODUCTIVITY", "FUNCTIONALITY", "RELIABILITY", "SAFETY", "ECOLOGICALLY", "AESTHETICS")


class EvaluateMarketValue(EvaluateValue):
    title = "MARKET VALUE"
    prompt_name = "evaluate_market_value"
    criteria = ("COMPETITION", "BUYER", "MARKET")


class EvaluateFinancialValue(EvaluateValue):
    title = "FINANCIAL VALUE"
    prompt_name = "evaluate_financial_value"
    criteria = ("SALES VOLUME", "RATE OF RETURN", "PAYBACK TIME")


class EvaluateCustomerValue(EvaluateValue):
    title = "CUSTOMER VALUE"
    prompt_name = "evaluate_customer_value"
    criteria = ("NECESSITY", "NOVELTY", "USEFULNESS", "USABILITY")


class EvaluateSocialValue(EvaluateValue):
    title = "SOCIAL VALUE"
    prompt_name = "evaluate_social_value"
    criteria = ("IMPORTANCE", "EMPHASIS", "COMMITMENT", "AFFORDABILITY")


class Summarise(StructuredAction):
    prompt_name = "summarise"
    output_mapping = {
        name: (str, ...) for name in ("Project name", "Idea name", "Idea description", "Idea justification")
    }

    def save(self, project, fields):
        text = "\n\n".join(f"{name}: {fields[name]}" for name in fields if name != "Project name")
        write(project_dir(project) / "summary.txt", text + "\n")
