"""Stage 1, Discover: who uses this kind of product, and how?"""

import shutil

from ffe.actions.base import StructuredAction
from ffe.workspace import project_dir, slug, write


class CreatePersonas(StructuredAction):
    prompt_name = "create_personas"
    output_mapping = {"Project name": (str, ...), "Personas": (list[dict[str, str]], ...)}

    def save(self, project, fields):
        shutil.rmtree(project_dir(project))  # start clean if an earlier run chose the same project name
        folder = project_dir(project, "personas")
        for persona in fields["Personas"]:
            text = "".join(f"{key}: {value}\n\n" for key, value in persona.items())
            write(folder / f"{slug(persona['Name'])}.txt", text)


class CreateJourneyMaps(StructuredAction):
    prompt_name = "create_journey_maps"
    output_mapping = {"Project name": (str, ...), "Journey Maps": (dict[str, str], ...)}

    def save(self, project, fields):
        folder = project_dir(project, "personas")
        for persona, journey in fields["Journey Maps"].items():
            write(folder / f"{slug(persona)}.txt", f"\nJourney Map: \n{journey}", append=True)
