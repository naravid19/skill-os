# Changelog

All notable changes to the SkillOS project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-05-11

### Added
- **Core Architecture Implementation:**
  - Scaffolded the **SkillOS Bootstrapper** hook inside `.vscode/settings.json` for MCP server initialization.
  - Implemented the **Methodology Engine** (`scripts/state_manager.py`) to enforce the strict 4-stage State Machine (Brainstorming -> Planning -> TDD Execution -> Review).
  - Developed the **JIT Context Kernel** (`scripts/indexer.py`) to dynamically build and manage `SKILL_CATALOG.json` for ultra-lean context injection.
  - Created the **Telemetry & Core Memory** system (`scripts/memory_manager.py`) utilizing the `@audit_logger` decorator to capture actions and condense them into `.agent/memory/project_state.md`.

- **Methodology Prompts:**
  - Authored the authoritative `skills/methodology/planning.md` skill to enforce Test-Driven Development (TDD), the Red-Green-Refactor cycle, and critical anti-looping rules (stopping after 2 terminal failures).

- **Advanced Framework Integrations:**
  - Deployed `GEMINI.md` as the global instruction set, embedding **Andrej Karpathy's LLM Coding Guidelines**:
    - Think Before Coding
    - Simplicity First
    - Surgical Changes
    - Goal-Driven Execution
  - Integrated **Claude Code** operational logic, enforcing awareness of Action Hooks and Subagent Delegation for high-volume tasks.
  - Established the **Agent Skills Framework Standard** by creating `skills/meta/skill_creator.md`, ensuring all future skills follow the rules of Progressive Disclosure and strict YAML metadata structuring.