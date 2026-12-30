from ffe.actions import CreateIdeas, EvaluateSocialValue, RestateIdeas, Summarise
from ffe.roles.base import FFERole
from ffe.roles.evaluator import BEST_IDEA_PREFIX


class Demonstrator(FFERole):
    """Writes the final report on the best idea."""

    def __init__(self):
        super().__init__(
            name="Bobylonathan",
            profile="Demonstrator",
            goal="Return a report summarising an innovation idea",
            constraints="",
            actions=[Summarise],
            watch=[EvaluateSocialValue],
        )

    def context_for(self, action):
        evaluation = self.trigger.content
        best_idea = evaluation.split("\n", 1)[0].removeprefix(BEST_IDEA_PREFIX)
        context = ""
        for message in self._rc.memory.get_by_actions([CreateIdeas, RestateIdeas]):
            fields = message.instruct_content.dict()
            context += f"{fields['Project name']}\n"
            context += "".join(f"{idea}\n" for idea in fields["Ideas"] if idea["Idea name"] == best_idea)
        return f"{context}{evaluation}\n\n Original Brief: \n{self.brief.content}"
