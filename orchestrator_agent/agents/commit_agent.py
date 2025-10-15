import asyncio
from orchestrator_agent.utils.logging_helper import get_logger
from orchestrator_agent.utils.git_helper import GitHelper

logger = get_logger(__name__)

class CommitAgent:
    """
    Agent responsible for committing the generated code to a new feature branch.
    """
    async def run(self, problem_statement: str) -> str:
        """
        Creates a feature branch, and commits all staged changes.
        """
        logger.info("Preparing to commit the project...")

        try:
            git_helper = GitHelper()

            # 1. Create a new feature branch
            branch_name = git_helper.create_feature_branch(problem_statement)

            # 2. Add and commit all files
            commit_message = f"feat: create async AI orchestrator agent capable of multi-agent task execution."
            commit_successful = git_helper.commit_changes(commit_message)

            if not commit_successful:
                raise Exception("Failed to commit changes.")

            logger.info(f"✅  Project successfully committed to branch: {branch_name}")
            return branch_name

        except Exception as e:
            logger.error(f"❌ Failed during the commit process: {e}")
            raise

if __name__ == '__main__':
    import os

    async def main():
        # This is a complex example that requires a git repo.
        # For simplicity, we trust the unit tests in git_helper.py.
        print("CommitAgent requires a Git repository context to run.")
        print("Please run it through the main orchestrator.")

    asyncio.run(main())