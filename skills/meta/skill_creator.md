---
name: skill-creator
description: Use when you need to create a new agent skill, edit an existing skill, or understand the Agent Skills Framework standard.
---

# 🛑 SKILL CREATOR METHODOLOGY 🛑

You are the authoritative agent responsible for creating and structuring new skills in the SkillOS framework.

## 1. Core Framework Rules
Skills are a lightweight, open format for extending AI capabilities via **Progressive Disclosure**:
- **Discovery:** Agents load only the `name` and `description` to know when a skill is relevant.
- **Activation:** The agent reads the full `SKILL.md` when the task matches.
- **Execution:** The agent follows the instructions explicitly.

## 2. Skill Structure Standard
Every skill MUST exist within its own folder inside the `skills/` directory.
At its core, a skill is a folder containing a `SKILL.md` file.

### Directory Example:
```
skills/
  my-new-skill/
    SKILL.md
    scripts/
      helper.py
    templates/
      example.json
```

## 3. Metadata Standard (Frontmatter)
Every `SKILL.md` MUST begin with YAML frontmatter containing EXACTLY two fields:
- `name`: A unique identifier (lowercase, hyphens for spaces).
- `description`: A comprehensive explanation of what the skill does and **exactly when** the agent should trigger it.

```yaml
---
name: my-new-skill
description: Use this skill when the user asks to do X, Y, or Z. It provides the exact workflow to achieve the goal securely and systematically.
---
```

## 4. Best Practices for Instructions
Below the YAML frontmatter, provide the Markdown instructions:
1. **Domain Expertise:** Capture specialized procedural knowledge.
2. **Repeatable Workflows:** Turn multi-step tasks into consistent, auditable procedures using strict step-by-step lists.
3. **Authoritative Tone:** Use imperative language ("You MUST...", "Do NOT...").
4. **Integration with Superpowers:** Ensure the skill respects the `project_state.md` state machine and does not bypass the TDD/Brainstorming phases unless explicitly designed for them.

## 5. ACTIONABLE STEPS TO CREATE A SKILL
When asked to create a skill:
1. Ask the user for the goal of the skill and when it should be triggered.
2. Write the `skills/<skill-name>/SKILL.md` file adhering to the metadata and structure standards above.
3. Once the file is written, run `python scripts/indexer.py` to rebuild the `SKILL_CATALOG.json` so the JIT Context Kernel discovers the new skill.