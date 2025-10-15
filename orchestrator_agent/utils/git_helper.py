import os
from datetime import datetime
from git import Repo, GitCommandError
from orchestrator_agent.utils.logging_helper import get_logger

logger = get_logger(__name__)

class GitHelper:
    """A helper class for Git operations."""

    def __init__(self, repo_dir: str = "."):
        self.repo_dir = repo_dir
        try:
            self.repo = Repo(self.repo_dir)
        except Exception:
            logger.info(f"No existing Git repository found in {self.repo_dir}. Initializing a new one.")
            self.repo = Repo.init(self.repo_dir)

    def create_feature_branch(self, problem_statement: str) -> str:
        """Creates a new feature branch."""
        slug = problem_statement.lower().replace(" ", "-")[:20]
        timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
        branch_name = f"feature/{slug}-{timestamp}"

        try:
            logger.info(f"Creating and checking out new branch: {branch_name}")
            new_branch = self.repo.create_head(branch_name)
            new_branch.checkout()
            return branch_name
        except GitCommandError as e:
            logger.error(f"Failed to create branch {branch_name}: {e}")
            raise

    def commit_changes(self, commit_message: str) -> bool:
        """Adds all changes and commits them."""
        try:
            logger.info("Adding all files to the staging area.")
            self.repo.git.add(A=True)

            logger.info(f"Committing changes with message: '{commit_message}'")
            self.repo.index.commit(commit_message)
            logger.info("Commit successful.")
            return True
        except GitCommandError as e:
            logger.error(f"Failed to commit changes: {e}")
            return False

if __name__ == "__main__":
    # Example usage (for testing purposes)
    logger.info("Running GitHelper example.")

    # Create a dummy repo for testing
    test_repo_dir = "test_repo"
    if not os.path.exists(test_repo_dir):
        os.makedirs(test_repo_dir)

    git_helper = GitHelper(repo_dir=test_repo_dir)
    branch = git_helper.create_feature_branch("test-project-build")

    # Create a dummy file
    with open(os.path.join(test_repo_dir, "test.txt"), "w") as f:
        f.write("hello world")

    git_helper.commit_changes("feat: add test file")

    logger.info(f"Successfully created branch '{branch}' and committed changes in '{test_repo_dir}'.")
    # Clean up the dummy repo
    import shutil
    shutil.rmtree(test_repo_dir)
    logger.info("Cleaned up test repository.")