# 🛑 MANDATORY METHODOLOGY: 2_PLANNING 🛑

**CONFIDENCE GATE:** If you are < 80% confident about the project's requirements or tech stack, you MUST pause and ask the user via terminal/chat for clarification before generating any plan.

## THE RULE
You MUST NOT write a single line of application code during this phase. 
Violation of this rule will corrupt the project state.

## STATE REQUIREMENT
1. Read `.agent/memory/project_state.md`.
2. Ensure `1_Brainstorming` is formally signed off.
3. If it is not signed off, HALT immediately.

## ACTIONABLE STEPS
1. Deconstruct the verified design into bite-sized micro-tasks (2-5 minutes each).
2. For each task, define exact file paths and the complete code expectations.
3. Enforce **RED-GREEN-REFACTOR**. Specify the failing test that must be written first. The AI must write the failing test first, run it, prove it fails, and ONLY THEN write the implementation code. Any implementation code written before its corresponding test must be automatically deleted.

## ANTI-LOOPING FAILSAFE (CRITICAL)
- If any autonomous terminal command you run during planning fails 2 times consecutively, you MUST HALT execution immediately. Do not attempt a 3rd time.
- Stop, list your assumptions, and ask the human for intervention. No infinite hallucination loops.

## APPROVAL GATE
Wait for the user to explicitly say "yes" or "approved" before transitioning the State Machine to the `3_TDD_Execution` state.