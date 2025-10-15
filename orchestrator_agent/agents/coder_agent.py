import asyncio
import os
import aiofiles
from orchestrator_agent.utils.logging_helper import get_logger

logger = get_logger(__name__)

# Placeholder content for the generated files
FILE_CONTENTS = {
    "fastapi_project/main.py": """
from fastapi import FastAPI
from fastapi_project.routers import scraper

app = FastAPI(title="Web Scraper API")

app.include_router(scraper.router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Welcome to the Web Scraper API!"}
""",
    "fastapi_project/routers/scraper.py": """
from fastapi import APIRouter
from fastapi_project.utils import scraper_util

router = APIRouter()

@router.get("/scrape")
async def scrape_website(url: str):
    content = await scraper_util.scrape(url)
    return {"url": url, "content_preview": content[:100]}
""",
    "fastapi_project/utils/scraper_util.py": """
import asyncio
import httpx

async def scrape(url: str) -> str:
    async with httpx.AsyncClient() as client:
        response = await client.get(url)
        response.raise_for_status()
        return response.text
""",
    "fastapi_project/requirements.txt": """
fastapi
uvicorn
httpx
"""
}

class CoderAgent:
    """
    Agent responsible for writing code based on a given task.
    """
    async def run(self, task: dict) -> str:
        """
        Executes a coding task. For this simulation, it creates a file with predefined content.
        """
        file_path = task["expected_output"]
        logger.info(f"Executing coding task: {task['description']} -> {file_path}")

        try:
            # Ensure the directory exists
            dir_name = os.path.dirname(file_path)
            if dir_name:
                os.makedirs(dir_name, exist_ok=True)

            # Simulate coding time
            await asyncio.sleep(1)

            # Write content to the file
            content = FILE_CONTENTS.get(file_path, f"# Placeholder for {file_path}")
            async with aiofiles.open(file_path, "w") as f:
                await f.write(content)

            logger.info(f"✅  Successfully created file: {file_path}")
            return file_path
        except Exception as e:
            logger.error(f"❌ Failed to create file {file_path}: {e}")
            raise

if __name__ == '__main__':
    async def main():
        coder = CoderAgent()
        # Example task for the CoderAgent
        task = {
            "task_id": 1,
            "description": "Create the main application file `main.py` for the FastAPI server.",
            "agent": "CoderAgent",
            "expected_output": "fastapi_project/main.py",
            "dependencies": []
        }
        file_path = await coder.run(task)
        print(f"File created at: {file_path}")

        # Clean up
        os.remove(file_path)
        os.rmdir("fastapi_project")

    asyncio.run(main())