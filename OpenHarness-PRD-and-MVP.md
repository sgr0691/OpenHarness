# OpenHarness
## Product Requirements Document + MVP Build Plan

Author: Sergio Rovira  
Date: March 2026  
Version: v0.1

---

# Overview

OpenHarness is an open-source framework for building, running, and training AI agents inside structured environments called **harnesses**.

Instead of focusing primarily on prompts or model orchestration, OpenHarness focuses on **the environment an agent learns and operates inside**.

Modern agentic reinforcement learning systems rely heavily on realistic environments with tools, constraints, tasks, and reward signals. The harness is effectively the **training world** for the agent.

OpenHarness provides a modular framework that enables:

- Structured agent environments
- Tool-based interaction
- Sandbox execution
- Trajectory capture
- Reinforcement learning integration
- Reproducible benchmarking

The long-term vision is to become the **Gymnasium for AI Agents**.

---

# Problem

Most frontier AI labs train agents inside custom harness environments.

Examples include:

| Company | Harness |
|---|---|
| Cursor | Coding workspace harness |
| Cognition | SWE task environment |
| OpenAI | Containerized coding harness |
| Windsurf | Developer workflow harness |

However:

- These harness environments are not open source
- Researchers cannot reproduce experiments
- Building harness infrastructure is complex
- Agent evaluation lacks standardization

As reinforcement learning for agents becomes dominant, **environment design becomes the bottleneck**.

The harness is no longer just infrastructure.

It is the **training environment itself**.

OpenHarness solves this problem by providing reusable harness environments.

---

# Vision

Create the **standard open framework for AI agent environments**.

Comparable frameworks:

| Domain | Framework |
|---|---|
| Reinforcement Learning | Gymnasium |
| Deep Learning | PyTorch |
| LLM Orchestration | LangChain |
| Agent Environments | OpenHarness |

OpenHarness enables:

- reproducible agent experiments
- shared environment benchmarks
- structured tool interaction
- realistic training worlds

---

# Goals

## Primary Goals

1. Provide a modular harness framework
2. Enable realistic agent environments
3. Capture agent trajectories
4. Enable RL training loops
5. Standardize agent evaluation

## Secondary Goals

- accelerate agent research
- enable reproducible experiments
- provide benchmark datasets
- enable sandbox execution

---

# Non Goals

OpenHarness will NOT initially focus on:

- building new LLMs
- replacing LangChain
- building large RL infrastructure
- being a full AI framework

Instead it focuses on the **environment layer**.

---

# Core Concepts

## Harness

A harness defines the **environment the agent operates inside**.

A harness includes:

- tools
- tasks
- state
- reward functions
- constraints
- evaluation metrics

Example:

CodingHarness provides tools like file editing, search, and test execution.

## Tools

Tools represent capabilities available to the agent.

Examples include:

- read_file
- write_file
- search
- terminal
- git
- http_request

Tools define:

- inputs
- outputs
- permissions
- execution logic

## Tasks

Tasks represent problems the agent must solve.

Examples include:

- fix failing unit tests
- debug CI pipeline
- refactor code
- answer repository questions

## Rewards

Rewards measure task success.

Examples:

- tests passed
- linter success
- build success
- evaluation score

Rewards provide training signals for reinforcement learning.

## Trajectories

A trajectory captures the complete sequence of actions taken by the agent.

Example trajectory structure:

```text
task
agent decision
tool call
environment response
reward
```

Trajectories become training data.

---

# System Architecture

High-level architecture:

```text
Agent
↓
Harness Environment
↓
Tool System
↓
Sandbox Execution
↓
Reward System
↓
Trajectory Storage
↓
Trainer
```

---

# Core Modules

## Harness Core

Directory:

```text
openharness/core
```

Defines:

- Harness
- Tool
- Task
- Reward
- Observation

Example:

```python
class Harness:
    def __init__(self, tools, tasks):
        self.tools = tools
        self.tasks = tasks

    def reset(self):
        pass

    def step(self, action):
        pass

    def reward(self):
        pass
```

## Tool System

Directory:

```text
openharness/tools
```

Example tools:

```text
read_file
write_file
search
terminal
git
http_request
```

Example tool implementation:

```python
class ReadFileTool:
    name = "read_file"

    def run(self, path):
        with open(path) as f:
            return f.read()
```

## Sandbox Execution

Directory:

```text
openharness/sandbox
```

Provides safe environment execution.

Supported backends:

- Docker
- subprocess isolation

Example:

```text
sandbox/docker_env.py
```

Capabilities:

- run tests
- run shell commands
- isolate execution

## Trajectory Storage

Directory:

```text
openharness/trajectory
```

Stores agent sessions.

Example trajectory:

```json
{
  "task": "fix failing test",
  "actions": [
    {
      "tool": "read_file",
      "input": "auth.py",
      "output": "..."
    }
  ],
  "reward": 1.0
}
```

Stored as:

```text
trajectories/session_001.json
```

## Trainer Module (Future)

Directory:

```text
openharness/trainer
```

Potential algorithms:

- PPO
- GRPO
- Critical Step Optimization

Example:

```python
trainer = Trainer(
    agent=model,
    env=harness
)

trainer.train(rollouts=10000)
```

---

# Built-In Harness Environments

## Coding Harness

Inspired by Cursor and Codex.

Tools:

- read_file
- write_file
- search
- run_tests

Tasks:

- fix failing tests
- refactor code
- implement feature

Rewards:

- tests passed
- lint success
- build success

## SWE Bug Fix Harness (MVP)

The first harness implemented in the MVP.

Purpose:

Train or evaluate agents fixing failing unit tests.

Tools available:

```text
read_file
write_file
search
run_tests
```

Task example:

A repository contains failing unit tests.

The agent must modify the code to pass tests.

Reward:

```text
reward = passed_tests / total_tests
```

---

# Example Agent Flow

Example task:

```text
Fix failing test in auth.py
```

Agent actions:

```text
read_file(test_auth.py)
search("login")
read_file(auth.py)
write_file(auth.py)
run_tests()
```

Environment response:

```text
Tests Passed: 12
Tests Failed: 0
Reward: 1.0
```

Trajectory saved.

---

# CLI Interface

OpenHarness includes a command line interface.

Example commands:

Run environment:

```bash
openharness play bugfix
```

Train agent:

```bash
openharness train coding --rollouts 1000
```

Run benchmark:

```bash
openharness benchmark swebench
```

---

# Example CLI Demo

```text
$ openharness play bugfix

Task: Fix failing test in auth.py

Agent:
→ read_file(test_auth.py)
→ search("login")
→ read_file(auth.py)
→ write_file(auth.py)
→ run_tests()

Tests Passed: 12
Tests Failed: 0
Reward: 1.0
```

---

# Repository Structure

```text
openharness/

core/
  harness.py
  tool.py

tools/
  read_file.py
  write_file.py
  search.py
  run_tests.py

sandbox/
  docker_env.py

harnesses/
  bugfix/
    harness.py
    tasks.py

trajectory/
  store.py

cli/
  run.py

examples/
  bugfix_agent.py
```

---

# MVP Scope

Target code size:

```text
2500–3500 lines of code
```

Features included:

- harness core
- tool system
- bugfix harness
- sandbox execution
- trajectory capture
- CLI interface

---

# 2-Day MVP Build Plan

## Day 1 — Core Framework

Build foundational components:

1. Harness interface
2. Tool abstraction
3. File and test tools
4. Trajectory capture
5. Sandbox execution
6. CLI interface

Goal:

```bash
openharness play bugfix
```

should run successfully.

## Day 2 — BugFix Environment

Build the first environment.

Features:

- failing test tasks
- code modification tools
- test execution
- reward scoring

Goal:

AI agent attempts to fix code.

Trajectory saved for future RL training.

---

# Open Source Launch Strategy

The key design principle:

**Ship a playable AI environment, not just a framework.**

Instead of requiring users to build their own harness, allow them to immediately run:

```bash
openharness play bugfix
```

This creates an interactive experience where developers see an AI agent solving tasks.

This dramatically increases the likelihood of GitHub traction.

## Viral Demo Strategy

The first demo should show:

**AI fixing a real GitHub bug using tools.**

Developers immediately understand the concept.

Example tweet:

```text
Just ran an AI agent inside OpenHarness and it fixed a failing test in a repo.

This might become the Gymnasium for AI agents.
```

---

# Future Environments

## Research Harness

Inspired by Karpathy autoresearch.

Agent runs ML experiments.

Tools:

- edit training script
- run experiment
- analyze results

## DevOps Harness

Agent fixes infrastructure problems.

Tasks:

- debug CI failures
- fix deployment errors
- restart services

This environment could align with Rivora-style reliability agents.

## Customer Support Harness

Simulated customer service environment.

Agent interacts with tools and knowledge base.

---

# Success Metrics

Measure success via:

- GitHub stars
- forks
- research citations
- community harness contributions

First year target:

```text
5000+ stars
```

---

# Risks

## Sandbox complexity

Running environments safely is challenging.

Mitigation:

Start with Docker and subprocess isolation.

## RL compute costs

Training agents with RL can be expensive.

Mitigation:

Focus on environments and evaluation first.

## Framework overlap

Some overlap with agent frameworks.

Mitigation:

Focus strictly on the **environment layer**.

---

# Roadmap

## v0.1

Core harness framework.

## v0.2

Benchmark environments.

## v0.3

Distributed environments.

## v1.0

Harness ecosystem and registry.

---

# Long Term Vision

OpenHarness becomes the standard environment layer for AI agents.

Researchers, startups, and labs can train and evaluate agents inside shared environments.

Eventually:

```text
Gymnasium → RL
OpenHarness → Agent RL
```

---

# End of Document
