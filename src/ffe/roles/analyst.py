from ffe.actions import CreateDesignPrinciples, CreateJourneyMaps, CreatePainPoints
from ffe.roles.base import FFERole
from metagpt.schema import Message


class Analyst(FFERole):
    """Define: turns journey maps into ranked pain points and design principles."""

    def __init__(self):
        super().__init__(
            name="Assimilating Learner",
            profile="Needs Analyst",
            goal="Analyse the provided journey maps",
            constraints="You are an Assimilating Learner. Be insightful to the deeper issue with painpoints and "
            "design principles.",
            actions=[CreatePainPoints, CreateDesignPrinciples],
            watch=[CreateJourneyMaps],
        )

    def context_for(self, action):
        if isinstance(action, CreatePainPoints):
            return self.trigger
        company = self.brief.instruct_content.dict()
        return (
            f"Company Background: \nCompany Profile{company['Company Profile']}"
            f"\nCurrent Product Range: {company['Current Product Range']}{company['Company Mission']}"
            f"\n\nJourney maps: \n{self.trigger.content}"
        )

    async def _act_by_order(self) -> Message:
        """Publish the output of both actions as one message, as the Innovator needs both."""
        contents = []
        for state in range(len(self._states)):
            self._set_state(state)
            message = await self._act()
            contents.append(f"{message.content}\n")
        message.content = "".join(contents)
        return message
