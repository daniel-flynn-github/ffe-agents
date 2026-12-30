"""Shared machinery for actions that ask the LLM for a JSON object of a known shape."""

from importlib.resources import files

from metagpt.actions import Action, ActionOutput


def load_prompt(name: str) -> tuple[str, str]:
    """Return the prompt template and the example of the expected output format."""
    prompts = files("ffe") / "prompts"
    return tuple((prompts / f"{name}.{kind}.txt").read_text(encoding="utf-8") for kind in ("prompt", "format"))


class StructuredAction(Action):
    """Render a prompt, parse the JSON reply into `output_mapping` and save it to the workspace."""

    prompt_name: str
    output_mapping: dict

    def render(self, context) -> str:
        template, format_example = load_prompt(self.prompt_name)
        return template.format(context=context, format_example=format_example)

    async def run(self, context) -> ActionOutput:
        output = await self._aask_v1(self.render(context), self.prompt_name, self.output_mapping)
        fields = output.instruct_content.dict()
        self.save(fields["Project name"], fields)
        return output

    def save(self, project: str, fields: dict) -> None:
        raise NotImplementedError
