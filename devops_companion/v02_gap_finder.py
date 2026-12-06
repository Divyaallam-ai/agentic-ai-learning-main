"""
v0.2 Gap Finder: chain Agent A and Agent B.
"""
import os
import sys


project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(project_root)

from module2.agent import analyze_repository
from module1.agent import create_agent

REPO_PATH = "C:\\Users\\divya\\Downloads\\agentic-ai-learning-main\\agentic-ai-learning-main" # placeholder in mock mode
REGION = "us-east-1"
def find_gaps(repo_path=REPO_PATH, region=REGION):
	# 1. Agent A reads the repository
	repo_report = analyze_repository(repo_path)["output"]
	print(repo_report)

	# 2. Agent B checks what exists in the cloud
	infra_agent = create_agent(verbose=True)
	prompt = f"""A repository analysis found these needs:
{repo_report}
Using your read-only tools, check what already exists
in AWS in {region}. Reply with a table with three
columns: needed | exists in AWS? | proposed action.
Do not change anything. If something looks risky,
ask for human review."""
	return str(infra_agent(prompt))

if __name__ == "__main__":
	print("\n=== GAP REPORT ===")
	print(find_gaps())

