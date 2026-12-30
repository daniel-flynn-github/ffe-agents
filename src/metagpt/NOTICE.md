# Third-party code: MetaGPT

This directory is a trimmed copy of [MetaGPT](https://github.com/geekan/MetaGPT) v0.3.0,
© Chenglin Wu and contributors, used under the MIT licence in [LICENSE](LICENSE).
It is not my own work.

Only the agent runtime needed by `ffe` is kept (`Role`, `Action`, `Memory`, `Environment`, `Team`
and the OpenAI client). Changes from upstream:

- removed the software-company roles and actions, tools, document stores, long-term memory,
  human-in-the-loop provider, markdown output mode and non-OpenAI providers
- `Team.start_project` also accepts the brief as a dictionary, so that roles can read individual fields
- a missing API key raises an error when the LLM client is created, not on import
