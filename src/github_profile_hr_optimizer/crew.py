import os
from dotenv import load_dotenv
from crewai import LLM, Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import ScrapeWebsiteTool
from github_profile_hr_optimizer.tools.github_tool import GithubProfileAnalyzerTool

load_dotenv()

@CrewBase
class GithubProfileHrOptimizerCrew:
    """GithubProfileHrOptimizer crew"""

    @agent
    def github_profile_analyzer(self) -> Agent:
        return Agent(
            config=self.agents_config["github_profile_analyzer"],
            tools=[GithubProfileAnalyzerTool(), ScrapeWebsiteTool()],
            reasoning=False,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                api_key=os.getenv("GOOGLE_API_KEY"),                
            ),
        )

    @agent
    def career_development_advisor(self) -> Agent:
        return Agent(
            config=self.agents_config["career_development_advisor"],
            tools=[ScrapeWebsiteTool()],
            reasoning=False,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            llm=LLM(
                model="gemini/gemini-2.5-flash",
                api_key=os.getenv("GOOGLE_API_KEY"),
            ),
        )

    @task
    def analyze_github_profile(self) -> Task:
        return Task(
            config=self.tasks_config["analyze_github_profile"],
            markdown=True,
        )

    @task
    def generate_profile_improvement_recommendations(self) -> Task:
        return Task(
            config=self.tasks_config["generate_profile_improvement_recommendations"],
            markdown=True,
        )

    @crew
    def crew(self) -> Crew:
        """Creates the GithubProfileHrOptimizer crew"""
        # Validate that GOOGLE_API_KEY is available
        if not os.getenv("GOOGLE_API_KEY"):
            raise ValueError("GOOGLE_API_KEY is not set. Please set it in your environment or .env file.")

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,
        )
