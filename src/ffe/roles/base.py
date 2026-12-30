"""Shared behaviour for the FFE roles."""

from metagpt.actions import ActionOutput
from metagpt.logs import logger
from metagpt.roles import Role
from metagpt.schema import Message


class FFERole(Role):
    """Runs all of its actions in order, building the context for each one itself.

    MetaGPT roles only see the message they react to. Most FFE methods need the output of several
    earlier stages, so subclasses implement `context_for` to collect it from memory.
    """

    def __init__(self, name: str, profile: str, goal: str, constraints: str, actions: list, watch: list):
        super().__init__(name, profile, goal, constraints)
        self._init_actions(actions)
        self._watch(watch)
        self._set_react_mode("by_order")

    @property
    def brief(self) -> Message:
        return self.get_memories()[0]

    @property
    def trigger(self) -> Message:
        """The first message that this role was waiting for."""
        return self._rc.important_memory[0]

    def context_for(self, action):
        raise NotImplementedError

    async def _act(self) -> Message:
        action = self._rc.todo
        logger.info(f"{self._setting}: ready to {action}")
        response = await action.run(self.context_for(action))
        if isinstance(response, ActionOutput):
            content, instruct_content = response.content, response.instruct_content
        else:
            content, instruct_content = response, None
        message = Message(content=content, instruct_content=instruct_content, role=self.profile, cause_by=type(action))
        self._rc.memory.add(message)
        return message
