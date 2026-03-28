"""
NeMo AI Crew — Orquestador de 5 agentes para NeMo
Framework: CrewAI 1.10+
Basado en: crewAIInc/crewAI-examples (Marketing Strategy + Lead Score patterns)

Agentes:
  1. CEO Agent — Orquestación y decisiones estratégicas
  2. Sales Agent — Prospección y seguimiento de clientes
  3. Content Agent — Marketing y generación de contenido
  4. Operations Agent — Operaciones diarias y CRM
  5. Customer Success Agent — Onboarding y retención
"""

from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task


@CrewBase
class NemoCrew:
    """NeMo AI Crew — 5 agentes operando como empresa digital."""

    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    # ═══════════════════════════════════════════
    # AGENTS
    # ═══════════════════════════════════════════

    @agent
    def ceo_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["ceo_agent"],
            verbose=True,
            allow_delegation=True,
            # El CEO puede delegar a cualquier otro agente
        )

    @agent
    def sales_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["sales_agent"],
            verbose=True,
            tools=[],  # TODO: agregar SerperDevTool, ScrapeWebsiteTool, etc.
        )

    @agent
    def content_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["content_agent"],
            verbose=True,
            tools=[],  # TODO: agregar SerperDevTool para research
        )

    @agent
    def operations_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["operations_agent"],
            verbose=True,
            tools=[],  # TODO: agregar FileReadTool, DirectoryReadTool
        )

    @agent
    def customer_success_agent(self) -> Agent:
        return Agent(
            config=self.agents_config["customer_success_agent"],
            verbose=True,
            tools=[],  # TODO: agregar FileReadTool
        )

    # ═══════════════════════════════════════════
    # TASKS
    # ═══════════════════════════════════════════

    # --- CEO ---
    @task
    def daily_orchestration(self) -> Task:
        return Task(config=self.tasks_config["daily_orchestration"])

    @task
    def strategic_review(self) -> Task:
        return Task(config=self.tasks_config["strategic_review"])

    # --- Sales ---
    @task
    def client_followup(self) -> Task:
        return Task(config=self.tasks_config["client_followup"])

    @task
    def prospect_new_leads(self) -> Task:
        return Task(config=self.tasks_config["prospect_new_leads"])

    # --- Content ---
    @task
    def create_linkedin_post(self) -> Task:
        return Task(config=self.tasks_config["create_linkedin_post"])

    @task
    def create_sales_material(self) -> Task:
        return Task(config=self.tasks_config["create_sales_material"])

    # --- Operations ---
    @task
    def morning_scan(self) -> Task:
        return Task(config=self.tasks_config["morning_scan"])

    @task
    def pipeline_update(self) -> Task:
        return Task(config=self.tasks_config["pipeline_update"])

    # --- Customer Success ---
    @task
    def onboarding_check(self) -> Task:
        return Task(config=self.tasks_config["onboarding_check"])

    @task
    def retention_monitor(self) -> Task:
        return Task(config=self.tasks_config["retention_monitor"])

    # ═══════════════════════════════════════════
    # CREW DEFINITIONS
    # ═══════════════════════════════════════════

    @crew
    def daily_operations_crew(self) -> Crew:
        """Crew de operaciones diarias — corre cada mañana a las 8am."""
        return Crew(
            agents=[
                self.operations_agent(),
                self.sales_agent(),
                self.customer_success_agent(),
                self.ceo_agent(),
            ],
            tasks=[
                self.morning_scan(),
                self.client_followup(),
                self.onboarding_check(),
                self.daily_orchestration(),
            ],
            process=Process.sequential,
            verbose=True,
        )

    @crew
    def sales_crew(self) -> Crew:
        """Crew de ventas — prospección y generación de leads."""
        return Crew(
            agents=[
                self.sales_agent(),
                self.content_agent(),
            ],
            tasks=[
                self.prospect_new_leads(),
                self.create_sales_material(),
            ],
            process=Process.sequential,
            verbose=True,
        )

    @crew
    def marketing_crew(self) -> Crew:
        """Crew de marketing — contenido semanal."""
        return Crew(
            agents=[
                self.content_agent(),
                self.ceo_agent(),
            ],
            tasks=[
                self.create_linkedin_post(),
                self.strategic_review(),
            ],
            process=Process.sequential,
            verbose=True,
        )

    @crew
    def retention_crew(self) -> Crew:
        """Crew de retención — monitoreo semanal de health de clientes."""
        return Crew(
            agents=[
                self.customer_success_agent(),
                self.operations_agent(),
                self.ceo_agent(),
            ],
            tasks=[
                self.retention_monitor(),
                self.pipeline_update(),
                self.strategic_review(),
            ],
            process=Process.sequential,
            verbose=True,
        )
