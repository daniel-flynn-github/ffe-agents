# Automating the Fuzzy Front End with multi-agent LLMs

A team of LLM agents that takes a design brief and carries out the *Fuzzy Front End* (FFE) of product innovation: researching users, defining the problem, generating ideas, and choosing the best one. It is built on the [MetaGPT](https://github.com/geekan/MetaGPT) multi-agent framework.

This was my undergraduate dissertation project at the University of Glasgow (2024). The full write-up is in [report.pdf](report.pdf), and there is a shorter [presentation](docs/presentation.pdf).

> **Note:** This repository has been reformatted since the dissertation was submitted. The code has been restructured, some bugs have been fixed, and raw study data has been removed, so it does not exactly match the version described in the report. The report itself is unchanged. Claude, Anthropic's AI assistant, was used for this reworking of the repository, not for the content of the project itself: the original system, study and report.

## How it works

Five agents follow a fixed procedure based on the Double Diamond design process. Each one publishes structured output that the next agent uses.

```mermaid
flowchart LR
    brief([Design brief]) --> UR
    subgraph Discover
        UR[User Researcher<br/>personas, journey maps]
    end
    subgraph Define
        AN[Analyst<br/>ranked pain points,<br/>design principles]
    end
    subgraph Develop
        IN[Innovator<br/>ideas]
    end
    subgraph Deliver
        EV[Evaluator<br/>five value scores] --> DE[Demonstrator<br/>summary of the best idea]
    end
    UR --> AN --> IN --> EV
```

The Evaluator scores every idea on its technical, market, financial, customer and social value. The idea with the highest total goes to the Demonstrator. People can also enter their own ideas and have only the evaluation half run on them.

## Results

Two product design experts scored ideas from the system, from ChatGPT, and from eight product design undergraduates, for two scenarios. The maximum total is 45.

| Source | Scenario 1: educational robot | Scenario 2: vegetable peeler |
| --- | ---: | ---: |
| This system, two ideas | 21.34, 12.32 | **38.13**, 31.51 |
| ChatGPT | 22.52 | 28.95 |
| Best human idea | **36.80** | 32.19 |
| Mean human idea | 19.31 | 26.94 |
| Worst human idea | 17.18 | 22.25 |

![Total expert score of each idea in both scenarios](docs/figures/total_scores.png)

The system had the best idea in one scenario and was mid-table or worse in the other. With two scenarios and two experts, this shows promise rather than proof. Averaged scores are in [data/expert_evaluation_scores.xlsx](data/expert_evaluation_scores.xlsx), and output from a real run is in [examples/vegetable_peeler](examples/vegetable_peeler).

## Running it

You need Python 3.9 to 3.12 and an OpenAI API key.

```bash
pip install -e ".[dev]"
export OPENAI_API_KEY=...        # PowerShell: $env:OPENAI_API_KEY = "..."

python -m ffe --example          # run the built-in walking backpack brief
python -m ffe                    # enter your own brief
python -m ffe --evaluate-ideas   # evaluate your own ideas
```

Results are written to `workspace/<project name>/`. A run stops once it has spent `--budget` US dollars (1.50 by default). The model and rate limit are set in [config/config.yaml](config/config.yaml).

The tests use canned replies, so they need no key:

```bash
pytest
```

## Layout

| Path | Contents |
| --- | --- |
| `src/ffe/roles/` | The five agents |
| `src/ffe/actions/` | The steps they perform, one module per design phase |
| `src/ffe/prompts/` | Prompt and output-format text for each step |
| `src/metagpt/` | The parts of MetaGPT v0.3.0 this project needs |
| `tests/` | Pipeline and unit tests |

## Credits

`src/metagpt/` is a trimmed and modified copy of MetaGPT v0.3.0, © 2023 Chenglin Wu, used under the MIT License. See its [LICENSE](src/metagpt/LICENSE) and [NOTICE](src/metagpt/NOTICE.md) for the changes.
