from ffe.actions import CreateDesignPrinciples, CreateIdeas, RestateIdeas
from ffe.roles.base import FFERole
from metagpt.actions import BossRequirement


class Innovator(FFERole):
    """Develop: generates ideas, or passes on ideas written by a person."""

    def __init__(self, human_ideas: bool = False):
        super().__init__(
            name="Innovator",
            profile="Accomodating Learner",
            goal="Come up with ideas to update a product to address a pain point, considering the project background "
            "provided",
            constraints="You are an Accomodating Learner. Be as realistic and detailed as possible. Only suggest "
            "ideas that can be created with currently existing or soon to be exisiting technologies",
            actions=[RestateIdeas if human_ideas else CreateIdeas],
            watch=[BossRequirement if human_ideas else CreateDesignPrinciples],
        )

    def context_for(self, action):
        return f"{self.brief.content}\n{self.trigger.content}"
