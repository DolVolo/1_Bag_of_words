import os

from dotenv import load_dotenv

from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task

# Load MODEL / OLLAMA_BASE_URL from .env before building the LLM
load_dotenv()


MODEL = os.getenv("MODEL", "ollama/llama3:latest")
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")


def build_llm() -> LLM:
    """Build the LLM from .env.

    For ollama/* models we force the local endpoint so requests never go to
    Ollama Cloud (avoids the 403 'requires a subscription' error).
    For gemini/* or openai/* the key is read from .env, no base_url needed.
    """
    if MODEL.startswith("ollama/"):
        return LLM(
            model=MODEL,
            base_url=OLLAMA_BASE_URL,
            temperature=0.3,
        )

    return LLM(
        model=MODEL,
        temperature=0.3,
    )


llm = build_llm()


@CrewBase
class CareerPlanAgents:
    """Career Plan Agents crew (classic / YAML)."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    @agent
    def career_profile_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["career_profile_analyst"],
            llm=llm,
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def qualification_gap_analyst(self) -> Agent:
        return Agent(
            config=self.agents_config["qualification_gap_analyst"],
            llm=llm,
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def development_plan_designer(self) -> Agent:
        return Agent(
            config=self.agents_config["development_plan_designer"],
            llm=llm,
            verbose=True,
            allow_delegation=False,
        )

    @agent
    def self_assessment_coach(self) -> Agent:
        return Agent(
            config=self.agents_config["self_assessment_coach"],
            llm=llm,
            verbose=True,
            allow_delegation=False,
        )

    @task
    def analyze_profile_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_profile_task"],
        )

    @task
    def analyze_gap_task(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_gap_task"],
        )

    @task
    def create_development_plan_task(self) -> Task:
        return Task(
            config=self.tasks_config["create_development_plan_task"],
        )

    @task
    def write_final_report_task(self) -> Task:
        return Task(
            config=self.tasks_config["write_final_report_task"],
            output_file="output/career_plan_report.md",
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
