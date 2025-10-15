import asyncio
from orchestrator_agent.utils.logging_helper import get_logger

logger = get_logger(__name__)

class PlannerAgent:
    """
    Agent responsible for generating a project plan from a problem statement.
    """
    async def run(self, problem_statement: str) -> list[dict]:
        """
        Analyzes the problem statement and generates a structured project plan.

        For this simulation, it returns a fixed plan.
        """
        logger.info(f"Generating project plan for: '{problem_statement}'...")

        # Simulate a delay to represent analysis
        await asyncio.sleep(1)

        # In a real implementation, this would involve LLM calls or complex logic.
        # Here, we return a mock plan based on a hypothetical FastAPI project.
        plan = [
            {
                "task_id": 1,
                "description": "Create the main application file `main.py` for the FastAPI server.",
                "agent": "CoderAgent",
                "expected_output": "fastapi_project/main.py",
                "dependencies": []
            },
            {
                "task_id": 2,
                "description": "Create a `routers` module for API endpoints.",
                "agent": "CoderAgent",
                "expected_output": "fastapi_project/routers/scraper.py",
                "dependencies": [1]
            },
            {
                "task_id": 3,
                "description": "Implement a utility module for web scraping.",
                "agent": "CoderAgent",
                "expected_output": "fastapi_project/utils/scraper_util.py",
                "dependencies": [1]
            },
            {
                "task_id": 4,
                "description": "Create a `requirements.txt` file with necessary libraries.",
                "agent": "CoderAgent",
                "expected_output": "fastapi_project/requirements.txt",
                "dependencies": []
            },
            {
                "task_id": 5,
                "description": "Validate all generated files.",
                "agent": "ValidatorAgent",
                "files_to_validate": [
                    "fastapi_project/main.py",
                    "fastapi_project/routers/scraper.py",
                    "fastapi_project/utils/scraper_util.py",
                    "fastapi_project/requirements.txt"
                ],
                "dependencies": [1, 2, 3, 4]
            }
        ]

        logger.info("Project plan generated successfully.")
        return plan

if __name__ == '__main__':
    async def main():
        planner = PlannerAgent()
        plan = await planner.run("Build a FastAPI web scraper project")
        import json
        print(json.dumps(plan, indent=2))

    asyncio.run(main())