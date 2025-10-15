import asyncio
from orchestrator_agent.utils.logging_helper import get_logger
from orchestrator_agent.utils.validation_helper import run_validation_checks

logger = get_logger(__name__)

class ValidatorAgent:
    """
    Agent responsible for validating the output of other agents.
    """
    async def run(self, task: dict) -> bool:
        """
        Runs validation checks based on the task description.
        """
        files_to_validate = task.get("files_to_validate", [])
        if not files_to_validate:
            logger.warning("No files specified for validation in this task.")
            return True

        logger.info(f"Starting validation for task: {task['description']}")

        # Simulate time taken for validation
        await asyncio.sleep(1)

        # Use the validation helper to perform checks
        success = await run_validation_checks(files_to_validate)

        if success:
            logger.info("✅  Validation successful.")
        else:
            logger.error("❌ Validation failed.")

        return success

if __name__ == '__main__':
    import os

    async def main():
        # Create dummy files for testing
        os.makedirs("temp_validate", exist_ok=True)
        with open("temp_validate/file1.py", "w") as f:
            f.write("ok")

        validator = ValidatorAgent()
        task = {
            "description": "Validate all generated files.",
            "agent": "ValidatorAgent",
            "files_to_validate": ["temp_validate/file1.py", "temp_validate/non_existent.py"]
        }
        result = await validator.run(task)
        print(f"Validation result: {result}")

        # Clean up
        import shutil
        shutil.rmtree("temp_validate")

    asyncio.run(main())