import asyncio
import sys
from typing import Coroutine
from orchestrator_agent.utils.logging_helper import get_logger
from orchestrator_agent.agents.planner_agent import PlannerAgent
from orchestrator_agent.agents.coder_agent import CoderAgent
from orchestrator_agent.agents.validator_agent import ValidatorAgent
from orchestrator_agent.agents.integrator_agent import IntegratorAgent
from orchestrator_agent.agents.commit_agent import CommitAgent

logger = get_logger("Orchestrator")

class Orchestrator:
    def __init__(self, problem_statement: str):
        self.problem_statement = problem_statement
        self.context = {
            "problem_statement": problem_statement,
            "project_plan": None,
            "completed_tasks": [],
            "failed_tasks": [],
        }
        # Initialize agents
        self.planner_agent = PlannerAgent()
        self.coder_agent = CoderAgent()
        self.validator_agent = ValidatorAgent()
        self.integrator_agent = IntegratorAgent()
        self.commit_agent = CommitAgent()

    async def execute(self):
        """Main execution flow of the orchestrator."""
        logger.info("Starting project orchestration...")

        # 1. Planning Phase
        plan = await self.planner_agent.run(self.problem_statement)
        self.context["project_plan"] = plan
        if not plan:
            logger.error("Planning failed. Aborting.")
            return

        # 2. Execution Phase (Coding and Validation)
        coding_tasks = [t for t in plan if t["agent"] == "CoderAgent"]
        validation_tasks = [t for t in plan if t["agent"] == "ValidatorAgent"]

        # Run coding tasks concurrently
        logger.info(f"Executing {len(coding_tasks)} coding tasks concurrently...")
        coding_coroutines = [self.coder_agent.run(task) for task in coding_tasks]
        coding_results = await asyncio.gather(*coding_coroutines, return_exceptions=True)

        for task, result in zip(coding_tasks, coding_results):
            if isinstance(result, Exception):
                self.context["failed_tasks"].append(task)
                logger.error(f"Task {task['task_id']} failed: {result}")
            else:
                self.context["completed_tasks"].append(task)

        if self.context["failed_tasks"]:
            logger.error("Some coding tasks failed. Aborting.")
            return

        logger.info("All coding tasks completed successfully.")

        # Run validation tasks
        for task in validation_tasks:
            is_valid = await self.validator_agent.run(task)
            if not is_valid:
                logger.error(f"Validation task failed: {task['description']}. Aborting.")
                return
        logger.info("All validation tasks completed successfully.")

        # 3. Integration Phase
        integration_successful = await self.integrator_agent.run(self.context)
        if not integration_successful:
            logger.error("Integration failed. Aborting.")
            return

        # 4. Commit Phase
        branch_name = await self.commit_agent.run(self.problem_statement)
        if not branch_name:
            logger.error("Commit failed. Aborting.")
            return

        logger.info(f"🎉 Project orchestration complete! Code is available on branch: {branch_name}")


async def main():
    if len(sys.argv) < 2:
        print("Usage: python orchestrator_agent/main.py \"<problem_statement>\"")
        sys.exit(1)

    problem_statement = sys.argv[1]
    orchestrator = Orchestrator(problem_statement)
    await orchestrator.execute()

if __name__ == "__main__":
    # To run this from the root of the repository:
    # python -m orchestrator_agent.main "Build a FastAPI web scraper project"
    # The -m flag is important to handle Python's module path correctly.
    # We will adjust the entrypoint in the README to reflect this.
    try:
        asyncio.run(main())
    except Exception as e:
        logger.error(f"An unexpected error occurred: {e}")