# Participant Guide (Day 2): The Repository Analyst Agent

You will run a second AI agent. This one reads a **code repository**, finds the applications inside it, works out their technology stack, and **maps each library to the AWS services it would need**. You do not need to write code.

This is the same **Think → Act → Observe** loop you met on Day 1, but built with a different framework (**LangChain + LangGraph** instead of Strands). Same idea, different tools.

| | |
|---|---|
| **Time** | No new install (Day 1 setup is reused). Core lab: about 25-30 minutes. Everything including free play: about 50 minutes. *These are estimates.* |
| **Level** | Beginner. You need to be able to open a terminal and paste commands |
| **Safe?** | Yes. Every tool is **read-only** (it only reads files), and in mock mode the repository data is simulated. Nothing on your machine or in your account is changed |
| **Cost** | The AI model calls (Amazon Bedrock) are billed per use. A short lab is small, but check your Billing page afterwards |

---

## 1. What you need before you start

Day 2 **reuses your Day 1 setup**. No new installs.

- [ ] The `agentic-ai-learning` repo you cloned on Day 1
- [ ] The same `.venv` virtual environment from Day 1
- [ ] Your **AWS credentials** and **Claude access in Amazon Bedrock** (same as Day 1)

> **Why do I still need AWS if the repo is fake?** Mock mode fakes the **repository data** (`AGENT_MOCK_REPO=true`), so you do not need a real repo. It does **not** fake the AI model. The agent still calls Claude on Amazon Bedrock, so credentials and Claude access are required.

---

## 2. Set up (quick, you already did the hard part)

Run each block from inside the `agentic-ai/` folder.

**Step 1. Go to the folder and get any updates**

```bash
cd agentic-ai-learning
git pull
```

✅ `ls` shows `INSTALL.sh`, `demos`, `module1`, and `module2`.

> **Golden rule (same as Day 1):** run every command from inside `agentic-ai-learning/`. Never from inside `module2/`.

**Step 2. Turn the environment back on**

```bash
source .venv/bin/activate
export AWS_REGION=us-east-1
aws sts get-caller-identity
```

✅ Your prompt starts with `(.venv)` and the last command prints your account number.

> If `aws sts get-caller-identity` errors, redo Day 1 Step 3 (sign in to AWS) before going on.

---

## 3. Run the lab

> **Understand this first:** `AGENT_MOCK_REPO=true` fakes the **repository data** (so you need no real repo). It does **not** fake the AI model. That is why you still need AWS credentials and Claude access.

Each command runs one section. Press **Enter** when it pauses.

### The agent in action (the core of today)

| # | Run this | You are learning | Do this while it runs |
|---|---|---|---|
| **7** | `AGENT_MOCK_REPO=true python demos/module2_demo.py --section 7` | **Repository Structure Scan** | Watch it list files and spot which ones matter (`package.json`, `requirements.txt`) |
| **8** | `AGENT_MOCK_REPO=true python demos/module2_demo.py --section 8` | **Multi-Application Detection** | Count how many separate apps/services it finds in one repo |
| **9** | `AGENT_MOCK_REPO=true python demos/module2_demo.py --section 9` | **Stack Analysis & AWS Service Mapping** | For each library, note which AWS service it picks (e.g. `pg` → RDS) |
| 11 | `AGENT_MOCK_REPO=true python demos/module2_demo.py --section 11` | Full analysis pipeline (optional) | Watch scan → detect → analyze → map run end to end |

**Short on time?** Do sections **7, 8 and 9** (bold). They are the core of the lesson.

### Concept sections (optional, run the same way)

The demo also has concept sections that explain *how* this agent is built. Run any of them with `--section N`:

| # | Title | What it shows |
|---|---|---|
| 1 | LangChain vs AWS Strands | The Day 1 framework next to today's |
| 2 | Agent Identity & System Prompts | How the agent is told what its job is |
| 3 | Context Management in LangChain | How it remembers earlier steps |
| 4 | Chains: Composable Workflows | Snapping steps together |
| 5 | Tools in LangChain | How a function becomes a tool |
| 6 | Tools: LangChain vs Strands | Same idea, two frameworks |
| 10 | LangSmith Tracing & Observability | Seeing inside the agent (optional, needs a LangSmith API key) |

> Sections 1-6 and 10 are concept sections and do not need a repository. Section 10 only shows extra detail if you set a `LANGCHAIN_API_KEY`; skip it otherwise.

### The five tools this agent has

All of them are **read-only** — they only read the repository, never change it.

| Tool | What it does |
|---|---|
| `scan_repository_structure` | Lists files and directories (git-aware) |
| `read_file_content` | Reads a specific file (`package.json`, `requirements.txt`, …) |
| `detect_applications` | Finds the distinct apps/services in the repo |
| `analyze_dependencies` | Parses dependency files and pulls out the libraries |
| `map_aws_services` | Maps those libraries to AWS services |

---

## 4. Free play: analyse a repo yourself

**Option A — talk to the agent in Python (mock repo):**

```bash
export AGENT_MOCK_REPO=true
python
```

```python
from module2.agent import create_agent

agent = create_agent(verbose=True)   # verbose=True prints each step
result = agent.invoke({"messages": [("user", "Analyze the repository and list every app you find")]})
print(result["messages"][-1].content)
```

Type `exit()` to leave Python.

**Option B — point it at a real repository** (no mock flag, so it reads real files):

```bash
python demos/module2_demo.py --repo /path/to/your/repo
```

Try these. **Guess first**, then run:

| Ask the agent | What to notice |
|---|---|
| `How many applications are in this repository?` | Does it find more than one in a monorepo? |
| `What language and framework does each app use?` | Does it read the right dependency file? |
| `Which AWS services would this repo need, and why?` | Does it justify each one from a library? |
| `Does anything here need a database?` | Does it map `pg`/`psycopg2` → RDS, or `redis` → ElastiCache? |

Answers differ each run because the model is non-deterministic, so look for the **pattern** (which tools, in what order), not the exact words.

### How it maps libraries to AWS

The agent uses a mapping like this (see `module2/tools/repo_tools.py` for the full list):

| Library | AWS service |
|---|---|
| `pg`, `psycopg2` | RDS (PostgreSQL) |
| `mysql`, `mysql2` | RDS (MySQL) |
| `redis`, `ioredis` | ElastiCache (Redis) |
| `boto3`, `aws-sdk` | S3 |
| `celery` | SQS |
| `express`, `fastapi` | ECS / Lambda |

---

## 5. Check yourself

1. What framework does today's agent use, and what did Day 1 use? *(LangChain + LangGraph; Day 1 was Strands)*
2. What loop do both agents share? *(Think → Act → Observe — LangGraph calls it the ReAct loop)*
3. Name two of the agent's five tools. *(any of: scan_repository_structure, read_file_content, detect_applications, analyze_dependencies, map_aws_services)*
4. How does the agent decide a repo needs RDS? *(it finds a database library like `pg` and maps it to RDS)*
5. Besides the framework, what changed from Day 1? *(the job: it reads a code repo instead of AWS, so its tools are local file operations)*

---

## 6. If something goes wrong

| You see | Why | Fix |
|---|---|---|
| `No module named 'module2'` | Wrong folder | `cd` into `agentic-ai/` |
| `Unable to locate credentials` | AWS not set up | Redo Day 1 Step 3, then `aws sts get-caller-identity` |
| `AccessDeniedException` calling Claude | Model access or permissions | Redo Day 1 Step 4. Wait a few minutes and retry |
| `ImportError` for a package | Virtual environment not active | `source .venv/bin/activate` |
| It asks for a repo / can't find files | Mock flag not set | `export AGENT_MOCK_REPO=true` (or pass `--repo /path`) |
| It seems frozen | It is waiting for you | Press **Enter** |
| Python version error | Wrong Python | The lab is tested on **Python 3.12** |

---

## 7. Clean up

- Leave the virtual environment: `deactivate`
- Stop anything you started with `Ctrl+C`
- Mock mode creates **no** files and **no** AWS resources
- Check your Billing page for the Bedrock model calls you made

---

## 8. What comes next

- **Module 3 — the generator.** Takes this analysis and *writes* AWS CDK infrastructure code, then evaluates and validates it.
- **Module 4 — the orchestrator.** Watches an orchestrator chain these agents automatically: the repo analyst (Module 2) feeds the generator (Module 3), with no hand-wiring. Your instructor will set this up when the class reaches it.

Together, Modules 1 → 4 are the start of the repo's **DevOps Companion**: an observer, a repo analyst, a generator, and an orchestrator that coordinates them.
