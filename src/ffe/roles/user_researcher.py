from ffe.actions import CreateJourneyMaps, CreatePersonas
from ffe.roles.base import FFERole
from metagpt.actions import BossRequirement


class UserResearcher(FFERole):
    """Discover: imagines users and a day in their life with the product."""

    def __init__(self):
        super().__init__(
            name="User Researcher",
            profile="Diverging Learner",
            goal="Imagine real people who would encounter use a given category of product",
            constraints="You are a Diverging Learner. Use your knowledge base to create as detailed and realistic "
            "personas as possible",
            actions=[CreatePersonas, CreateJourneyMaps],
            watch=[BossRequirement],
        )

    def context_for(self, action):
        if isinstance(action, CreatePersonas):
            return self._rc.important_memory
        product = self.brief.instruct_content.dict()["Product"]
        personas = self.get_memories()[-1].content
        return f"Product: \n{product}\n\nPersonas: \n{personas}"
