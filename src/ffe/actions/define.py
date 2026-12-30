"""Stage 2, Define: which problems matter, and what must a good solution respect?"""

from typing import NamedTuple

from ffe.actions.base import StructuredAction
from ffe.workspace import project_dir, slug, write

PAIN_POINTS_TO_ADDRESS = 3


class PainPoint(NamedTuple):
    description: str
    impact: int
    difficulty: int

    @property
    def overall(self) -> float:
        """Decision-matrix score out of 100: high impact and low difficulty score best."""
        return (self.impact + (100 - self.difficulty)) / 2


def rank_pain_points(scores: dict[str, list[int]]) -> list[PainPoint]:
    points = [PainPoint(name, impact, difficulty) for name, (impact, difficulty, *_) in scores.items()]
    return sorted(points, key=lambda point: point.overall, reverse=True)


class CreatePainPoints(StructuredAction):
    prompt_name = "create_pain_points"
    output_mapping = {
        "Project name": (str, ...),
        "Persona specific pain points": (dict[str, list[str]], ...),
        "Ranked pain points": (dict[str, list[int]], ...),
    }

    async def run(self, context) -> str:
        """Return only the top-ranked pain points, which is all the later stages need."""
        fields = (await super().run(context)).instruct_content.dict()
        top = rank_pain_points(fields["Ranked pain points"])[:PAIN_POINTS_TO_ADDRESS]
        return (
            f"Project name: {fields['Project name']}\n"
            f"Pain points to be addressed: {[point.description for point in top]}"
        )

    def save(self, project, fields):
        folder = project_dir(project, "imperatives")
        for persona, pain_points in fields["Persona specific pain points"].items():
            write(folder / f"{slug(persona)}.txt", "\n".join(pain_points))
        ranking = "".join(
            f"{i}. Pain Point: {p.description} Impact = {p.impact} Difficulty = {p.difficulty} Overall = {p.overall}\n"
            for i, p in enumerate(rank_pain_points(fields["Ranked pain points"]), 1)
        )
        write(folder / "pain_points_ranked.txt", ranking)


class CreateDesignPrinciples(StructuredAction):
    prompt_name = "create_design_principles"
    output_mapping = {"Project name": (str, ...), **{f"Principle {i}": (str, ...) for i in range(1, 11)}}

    def save(self, project, fields):
        text = "".join(f"{name}: {value}\n" for name, value in fields.items() if name != "Project name")
        write(project_dir(project, "imperatives") / "design_principles.txt", text)
