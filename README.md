# SkillOS

SkillOS is an enterprise-grade **Continuous Agentic Skills Framework**. It acts as the definitive "operating system" for AI coding agents. 

Built upon the foundations of the **Superpowers methodology**, **Andrej Karpathy's LLM Coding Guidelines**, and **Claude Code operational standards**, SkillOS enforces discipline, limits hallucinations, and hyper-optimizes context window usage.

## 🏗 The 6-Pillar Enterprise Architecture

1. **SkillOS Bootstrapper (Zero-Touch Hook)**
   Native IDE integrations (e.g., via MCP server settings) that silently trigger the background state manager, ensuring the AI operates within the framework immediately without manual prompting.

2. **Methodology Engine (Strict State Machine)**
   A rigidly enforced state machine (`1_Brainstorming` -> `2_Planning` -> `3_TDD_Execution` -> `4_Review`). The AI is cryptographically and logically blocked from writing application code until Brainstorming and Planning are signed off.

3. **JIT Context Kernel (Ultra-Lean Memory)**
   A background daemon (`scripts/indexer.py`) maintains a lightweight `SKILL_CATALOG.json`. The AI reads only this catalog to dynamically inject the skills it needs, preventing context window bloat.

4. **Telemetry & Core Memory (Audit Logging)**
   All AI executions are wrapped in a Python decorator (`@audit_logger`). Executions, errors, and statuses are logged and instantly condensed into a lightweight `.agent/memory/project_state.md`.

5. **Zero-Dependency Fallback (Graceful Degradation)**
   The system supports dual-mode workflows. If advanced Python utilities are unavailable, the AI falls back to strict, sequential native IDE commands (e.g., listing directories before selectively reading).

6. **The "Superpowers" Performance & Stability Standard**
   - **Anti-Looping:** If an autonomous terminal command fails 2 times consecutively, the AI must halt and request human intervention.
   - **TDD Enforcement:** The framework strictly demands the Red-Green-Refactor cycle.
   - **Production-Grade Scripting:** All internal scripts utilize standard logging, `try/except` blocks, and explicit exit codes.

## 🧠 Global AI Directives (The Karpathy Rules)

All AI agents operating in SkillOS are bound by a global `GEMINI.md` file that enforces four core principles:

1. **Think Before Coding:** State assumptions explicitly. Manage confusion and ask for clarification rather than guessing.
2. **Simplicity First:** Write the minimum code required to solve the problem. Zero speculative engineering or "just in case" abstractions.
3. **Surgical Changes:** Isolate impact. Do not refactor adjacent, unbroken code. Touch only what is necessary.
4. **Goal-Driven Execution:** Transform imperative instructions into verifiable goals (e.g., writing a test first, then making it pass).

## 🛠 Creating New Skills

SkillOS adheres to the **Agent Skills Framework Standard**. To create a new skill:
1. Create a new folder in `skills/`.
2. Add a `SKILL.md` file containing YAML frontmatter (`name`, `description`).
3. Write authoritative, imperative instructions for the workflow.
4. Run `python scripts/indexer.py` to rebuild the JIT Context Kernel.

For more details, see the `skills/meta/skill_creator.md` skill.

## 🚀 Getting Started

### Prerequisites
- Python 3.x installed on your system.
- An AI Coding Agent (e.g., Gemini CLI, Claude Code, Cursor) that respects `GEMINI.md` / `CLAUDE.md` workspace instructions.

### Installation & Setup

SkillOS is designed as a portable, cross-platform extension. It can be installed directly into your AI agent's environment.

**For Gemini CLI:**
```bash
gemini extensions install https://github.com/naravid19/skill-os
```

**For Claude Code / Cursor:**
1. Clone the repository into your global or local tools directory:
   ```bash
   git clone https://github.com/naravid19/skill-os
   cd skill-os
   ```
2. The framework includes native `.claude-plugin/` and `.cursor-plugin/` configuration folders to automatically wire up the instructions.

3. **Initialize the JIT Catalog:**
   Run the indexer to scan all local and external skills and generate the `SKILL_CATALOG.json` file. The AI agent needs this file to load skills efficiently.
   ```bash
   npm run index # (or python scripts/indexer.py)
   ```

### 💻 Usage

**For Developers / Humans:**
You don't need to manually run much! Just open the project in your favorite AI-powered IDE or CLI. The framework operates automatically:
1. When your AI agent connects to this workspace, it will automatically read the `GEMINI.md` file, locking it into the strict SkillOS methodology (Karpathy Rules).
2. The agent will read `SKILL_CATALOG.json` to discover available capabilities without flooding its context window.
3. Simply prompt your AI to start a task, and watch it adhere to the Brainstorming -> Planning -> TDD workflow.

**For AI Agents (Under the hood):**
- The AI checks `.agent/memory/project_state.md` to determine the current project phase.
- It transitions states by executing the internal state machine: `python scripts/state_manager.py`.
- Every action the AI takes is recorded via the `@audit_logger` ensuring full telemetry.