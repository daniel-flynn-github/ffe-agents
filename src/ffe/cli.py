"""Command-line entry point."""

import argparse
import asyncio

from ffe.roles import Analyst, Demonstrator, Evaluator, Innovator, UserResearcher
from ffe.scenario import EXAMPLE_SCENARIO, Idea, Scenario, ideas_to_brief
from metagpt.team import Team


def build_team(human_ideas: bool = False) -> Team:
    """The full pipeline, or only the evaluation half when the ideas come from a person."""
    team = Team()
    generation = [] if human_ideas else [UserResearcher(), Analyst()]
    team.hire([*generation, Innovator(human_ideas=human_ideas), Evaluator(), Demonstrator()])
    return team


def ask(prompt: str, required: bool = False) -> str:
    while True:
        answer = input(f"    {prompt}: ").strip()
        if answer or not required:
            return answer
        print("You must fill in this section")


def ask_scenario() -> Scenario:
    print("Background information")
    background = dict(
        company_name=ask("Company name", required=True),
        company_profile=ask("Company profile", required=True),
        company_mission=ask("Company mission"),
        current_product_range=ask("Current product range"),
    )
    print("Design brief")
    design = dict(
        product=ask("Original product", required=True),
        target_audience=ask("Target audience"),
        suggested_features=ask("Suggested features"),
        requirements=ask("Requirements"),
    )
    print("Constraints")
    constraints = dict(
        budget=ask("Budget", required=True),
        timeframe=ask("Timeframe", required=True),
        technical_and_legal_constraints=ask("Technical and legal constraints"),
    )
    return Scenario(**background, **design, **constraints)


def ask_ideas() -> list[Idea]:
    print("Enter your ideas. Leave the name empty to finish.")
    ideas = []
    while name := ask(f"Idea {len(ideas) + 1} name"):
        ideas.append(Idea(name, ask("Description", required=True)))
    return ideas


def main() -> None:
    parser = argparse.ArgumentParser(prog="ffe", description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--example", action="store_true", help="run the built-in example scenario")
    mode.add_argument("--evaluate-ideas", action="store_true", help="evaluate your own ideas instead of generating any")
    parser.add_argument("--budget", type=float, default=1.5, help="stop after spending this many US dollars")
    parser.add_argument("--rounds", type=int, default=8, help="maximum number of rounds of agent interaction")
    args = parser.parse_args()

    if args.evaluate_ideas:
        ideas = ask_ideas()
        if not ideas:
            parser.error("no ideas were entered")
        brief, fields = ideas_to_brief(ideas)
    else:
        scenario = EXAMPLE_SCENARIO if args.example else ask_scenario()
        brief, fields = scenario.to_brief(), scenario.to_fields()
        print(brief)

    team = build_team(human_ideas=args.evaluate_ideas)
    team.invest(args.budget)
    team.start_project(brief, fields)
    asyncio.run(team.run(n_round=args.rounds))


if __name__ == "__main__":
    main()
