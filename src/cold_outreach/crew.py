
from pathlib import Path

import yaml
from crewai import Agent, Crew, Process, Task
from crewai_tools import SerperDevTool, ScrapeWebsiteTool

from src.cold_outreach.llm import create_llm

from src.cold_outreach.models import (
    ICPProfile,
    OutreachAngle,
    ColdEmail,
)

from src.cold_outreach.offering import load_offerings


CONFIG_DIR = Path(__file__).parent / "config"


class ColdOutreachCrew:

    def __init__(self):

        # Load agent configurations
        with open(
            CONFIG_DIR / "agents.yaml",
            "r",
            encoding="utf-8"
        ) as file:
            self.agents_config = yaml.safe_load(file)

        # Load task configurations
        with open(
            CONFIG_DIR / "tasks.yaml",
            "r",
            encoding="utf-8"
        ) as file:
            self.tasks_config = yaml.safe_load(file)

        # Initialize research tools
        self.search_tool = SerperDevTool()
        self.scrape_tool = ScrapeWebsiteTool()

        # Load company offerings
        self.offerings = load_offerings()

    def create_agents(self):

        # Agent 1: Research specialist
        icp_scout = Agent(
            config=self.agents_config["icp_scout"],
            tools=[self.search_tool, self.scrape_tool],
            llm=create_llm(temperature=0.2),
            verbose=True,
            allow_delegation=False,
        )

        # Agent 2: Outreach strategist
        angle_strategist = Agent(
            config=self.agents_config["angle_strategist"],
            llm=create_llm(temperature=0.4),
            verbose=True,
            allow_delegation=False,
        )

        # Agent 3: Email writer
        email_copywriter = Agent(
            config=self.agents_config["email_copywriter"],
            llm=create_llm(temperature=0.7),
            verbose=True,
            allow_delegation=False,
        )

        return icp_scout, angle_strategist, email_copywriter

    def create_tasks(self, agents):

        icp_scout, angle_strategist, email_copywriter = agents

        # Task 1: Research
        research_task = Task(
            config=self.tasks_config["research_task"],
            agent=icp_scout,
            output_pydantic=ICPProfile,
        )

        # Task 2: Strategy
        strategy_config = self.tasks_config["strategy_task"].copy()

        strategy_config["description"] += (
            "\n\nAvailable company offerings:\n"
            f"{yaml.safe_dump(self.offerings, sort_keys=False)}"
            "\nUse only relevant verified offerings. "
            "Do not invent client results or proof points."
        )

        strategy_task = Task(
            config=strategy_config,
            agent=angle_strategist,
            context=[research_task],
            output_pydantic=OutreachAngle,
        )

        # Task 3: Email writing
        email_task = Task(
            config=self.tasks_config["email_task"],
            agent=email_copywriter,
            context=[research_task, strategy_task],
            output_pydantic=ColdEmail,
        )

        return research_task, strategy_task, email_task

    def crew(self):

        agents = self.create_agents()
        tasks = self.create_tasks(agents)

        return Crew(
            agents=list(agents),
            tasks=list(tasks),
            process=Process.sequential,
            verbose=True,
        )

    def run(self, mode, industry, region, seed_hint=""):

        return self.crew().kickoff(
            inputs={
                "mode": mode,
                "industry": industry,
                "region": region,
                "seed_hint": seed_hint,
                "offerings": yaml.safe_dump(
                    self.offerings,
                    sort_keys=False,
                ),
            }
        )
