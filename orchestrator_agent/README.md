# Project Orchestrator AI Agent

This project implements a Python-based autonomous AI agent, the "Project Orchestrator Agent," designed to manage and execute software development projects based on a natural language problem statement. It functions similarly to high-level AI assistants like Google's Jules, but with a specific focus on orchestrating a series of specialized sub-agents to achieve a goal.

The system breaks down a problem into a detailed plan, executes subtasks asynchronously using a pool of worker agents, validates the results, and commits the final output to a new Git feature branch.

## Features

- **Autonomous Orchestration**: Accepts a high-level problem statement and manages the entire project lifecycle.
- **Asynchronous Execution**: Leverages Python's `asyncio` to run tasks concurrently, speeding up the development process.
- **Multi-Agent Architecture**: Uses a modular, multi-agent system where each agent has a specific responsibility:
    - `PlannerAgent`: Creates the project plan.
    - `CoderAgent`: Writes code and creates files.
    - `ValidatorAgent`: Runs checks to validate the generated code.
    - `IntegratorAgent`: Ensures all components integrate correctly.
    - `CommitAgent`: Commits the final project to a Git branch.
- **Automated Git Workflow**: Automatically creates a new feature branch and commits the generated project files.
- **Extensible Design**: The agent-based architecture is designed to be pluggable, allowing for future extensions (e.g., replacing a simulated agent with a call to a real AI service).

## How to Run

### Prerequisites

- Python 3.11+
- Git installed on your system.

### 1. Setup and Installation

First, clone the repository and navigate to the project's root directory. Then, set up a virtual environment and install the required dependencies.

```bash
# It is recommended to use a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`

# Install dependencies
pip install -r requirements.txt
```

### 2. Running the Orchestrator

To start the agent, run the `main.py` module from the root directory of the repository, providing a problem statement as a command-line argument.

The `-m` flag is important as it ensures Python's module resolution works correctly.

```bash
python -m orchestrator_agent.main "Build a FastAPI web scraper project"
```

The agent will then proceed through the following steps, providing log updates in the console:
1.  **Plan**: Generate a project plan.
2.  **Code**: Create the project files asynchronously.
3.  **Validate**: Run validation checks on the created files.
4.  **Integrate**: Perform integration checks.
5.  **Commit**: Create a new feature branch and commit the code.

Upon completion, the console will display the name of the new Git branch containing the project.

## Project Structure

```
orchestrator_agent/
├── main.py                # Main orchestrator logic
├── agents/                # Contains all worker agents
│   ├── planner_agent.py
│   ├── coder_agent.py
│   ├── validator_agent.py
│   ├── integrator_agent.py
│   └── commit_agent.py
├── utils/                 # Helper modules
│   ├── git_helper.py      # Git operations
│   ├── validation_helper.py # Validation logic
│   └── logging_helper.py  # Colored logging setup
└── README.md              # This file
```