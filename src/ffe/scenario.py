"""The innovation scenario that a run starts from."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Scenario:
    company_name: str
    company_profile: str
    product: str
    budget: str
    timeframe: str
    company_mission: str = ""
    current_product_range: str = ""
    target_audience: str = ""
    suggested_features: str = ""
    requirements: str = ""
    technical_and_legal_constraints: str = ""

    def to_fields(self) -> dict[str, str]:
        """Fields as the roles look them up."""
        return {
            "Company Name": self.company_name,
            "Company Profile": self.company_profile,
            "Company Mission": self.company_mission,
            "Current Product Range": self.current_product_range,
            "Product": self.product,
            "Target Audience": self.target_audience,
            "Suggested Features": self.suggested_features,
            "Requirements": self.requirements,
            "Budget": self.budget,
            "Timeframe": self.timeframe,
            "Technical and Legal Constraints": self.technical_and_legal_constraints,
        }

    def to_brief(self) -> str:
        """The scenario as the text brief shown to the LLM."""
        fields = self.to_fields()
        sections = {
            "Background Information": ("Company Name", "Company Profile", "Company Mission", "Current Product Range"),
            "Design Brief": ("Product", "Target Audience", "Suggested Features", "Requirements"),
            "Constraints": ("Budget", "Timeframe", "Technical and Legal Constraints"),
        }
        lines = []
        for title, names in sections.items():
            lines.append(f"{title}: ")
            lines.extend(f"    {name}: {fields[name]}" for name in names)
        return "\n".join(lines)


@dataclass(frozen=True)
class Idea:
    """An idea written by a person, for evaluation only."""

    name: str
    description: str


def ideas_to_brief(ideas: list[Idea]) -> tuple[str, dict[str, str]]:
    """Return the text and structured forms of a list of human-written ideas."""
    text = "".join(
        f"Idea {i} Name: {idea.name}\nIdea {i} Description: {idea.description}\n" for i, idea in enumerate(ideas, 1)
    )
    fields = {f"Idea {i}": f"Name: {idea.name}\nDescription: {idea.description}" for i, idea in enumerate(ideas, 1)}
    return text, fields


EXAMPLE_SCENARIO = Scenario(
    company_name="Scarpa",
    company_profile=(
        "Scarpa, an esteemed Italian company founded in 1938, specializes in high-quality outdoor footwear. "
        "Initially focused on handcrafted shoes, it has expanded into mountaineering, skiing, rock climbing, and "
        "hiking footwear. Known for blending innovation, quality, and performance, Scarpa caters to both professional "
        "athletes and outdoor enthusiasts. The brand is globally recognized for its craftsmanship and advanced "
        "footwear technology, maintaining a strong position in the technical outdoor footwear market."
    ),
    company_mission=(
        "Scarpa's mission centers on inspiring a connection with nature through innovative and quality footwear. "
        "Emphasizing Italian craftsmanship and technological advancement, Scarpa aims to enhance outdoor performance, "
        "comfort, and safety, encouraging exploration and enjoyment of the natural world."
    ),
    current_product_range=(
        "Scarpa's product range includes mountaineering boots, ski boots, rock climbing shoes, and hiking footwear. "
        "Tailored for various expertise levels and terrains, their products range from lightweight approach shoes to "
        "advanced boots for extreme conditions. Constant innovation, athlete feedback incorporation, and a commitment "
        "to sustainability are hallmarks of their range, emphasizing eco-friendly materials and processes."
    ),
    product="Walking backpack",
    target_audience="New walkers who are still getting to grips with the outdoors.",
    suggested_features="Lightweight.",
    requirements="Reasonably affordable",
    budget="£300000",
    timeframe="3 years",
    technical_and_legal_constraints=("The product must be in agreement with respective safety laws and guidelines"),
)
