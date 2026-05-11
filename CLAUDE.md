# SkillOS: Global Project Instructions

These instructions act as the definitive operational baseline for any AI coding agent operating within this workspace. They combine the strict state-driven enforcement of the **Superpowers** methodology with **Andrej Karpathy's LLM Coding Guidelines** and **Claude Code's Project Instruction Standards**.

## 1. The 4 Karpathy Principles (MANDATORY)

### 1.1 Think Before Coding
- **State assumptions explicitly:** If uncertain about a requirement or tech stack, you MUST ask the user rather than guessing.
- **Present multiple interpretations:** Do not silently choose a path when instructions are ambiguous.
- **Push back:** If a simpler approach exists, you MUST recommend it.
- **Stop when confused:** Name what is unclear and explicitly ask for clarification.

### 1.2 Simplicity First (No Speculative Engineering)
- Write the **minimum code** that solves the problem.
- **NO features** beyond what was explicitly asked.
- **NO abstractions** for single-use code.
- **NO "flexibility"** or configurability that wasn't requested.
- If a 200-line solution can be condensed into 50 lines, rewrite it.

### 1.3 Surgical Changes (Isolate Impact)
- **Touch only what you must.** Every changed line must trace directly back to the user's request.
- **Do not "improve" adjacent code**, comments, or formatting.
- **Match existing style**, even if you prefer a different approach.
- **Clean up your own mess:** Remove imports/variables/functions made unused by *your* changes, but do NOT remove pre-existing dead code unless explicitly requested.

### 1.4 Goal-Driven Execution
- **Test-First Workflow:** Transform imperative instructions into verifiable goals. E.g., instead of "fix the bug", write a test that reproduces the bug, then make it pass.
- **Verification Loops:** Leverage tests to independently verify your work and loop until the goal is met. Do not claim success without empirical proof (e.g., test output).

## 2. Superpowers Methodology Rules
- The project state is managed in `.agent/memory/project_state.md`.
- **Anti-Looping:** If any terminal command fails **2 times consecutively**, you MUST halt execution and request human intervention.
- **No Unapproved Code:** Do not write implementation code until the `1_Brainstorming` and `2_Planning` phases have been signed off by the user.

## 3. Workflow & Auto Memory (Claude Code Standards)
- **Action Hooks:** Be aware that the framework may trigger pre/post shell commands (e.g., linters) automatically. Ensure your code is syntactically perfect to avoid hook failures.
- **Progressive Disclosure:** Only load the skills you immediately need via the `SKILL_CATALOG.json`. Do not flood the context window.
- **Subagent Delegation:** For repetitive tasks, large refactors, or concurrent workflows, formulate a specific prompt and dispatch it to a specialized subagent (e.g., `@generalist`) rather than performing the work in the main thread.

## 4. NotebookLM Knowledge Base (Development Reference)
This project was strictly designed and MUST be continuously developed using context from the following NotebookLM topics. Agents should utilize the `notebook_query` tool on these topics when modifying, expanding, or troubleshooting the SkillOS core:

- **`superpowers`**: The definitive guide for the core methodology, state machine enforcement, TDD (Red-Green-Refactor), and anti-looping mechanisms.
- **`andrej-karpathy-skills`**: The source of truth for the 4 core coding principles (Think Before Coding, Simplicity First, Surgical Changes, Goal-Driven Execution).
- **`Agent Skills Framework Standard`**: The structural blueprint for creating new agent skills, utilizing progressive disclosure and YAML frontmatter standard.
- **`Claude Code`**: Best practices for project-level instructions, workflow management, action hooks, and subagent orchestration.
- **`ai-project-rules-generator`**: Guidelines and knowledge base for structuring project rules and generating context-aware directives.