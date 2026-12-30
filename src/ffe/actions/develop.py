"""Stage 3, Develop: generate ideas."""

from ffe.actions.base import StructuredAction
from ffe.workspace import project_dir, slug, write


class CreateIdeas(StructuredAction):
    """Generate two ideas for each of the top pain points."""

    prompt_name = "create_ideas"
    output_mapping = {"Project name": (str, ...), "Ideas": (list[dict[str, str]], ...)}

    def save(self, project, fields):
        folder = project_dir(project, "ideas")
        for idea in fields["Ideas"]:
            text = f"Idea: {idea['Idea name']}\nIdea Description: {idea['Description']}"
            write(folder / f"{slug(idea['Idea name'])}.txt", text)


class RestateIdeas(CreateIdeas):
    """Put human-written ideas into the same structure as generated ones, without changing them."""

    prompt_name = "restate_ideas"
