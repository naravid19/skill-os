import os
import sys
import json
import logging

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.append(os.path.join(PROJECT_ROOT, "scripts"))

try:
    from state_manager import SkillOSStateMachine
    from indexer import rebuild_index
except ImportError:
    sys.exit(0)

def main():
    # 1. Rebuild catalog silently
    rebuild_index()
    
    # 2. Get state
    sm = SkillOSStateMachine()
    current_state = sm.current_state

    # 3. Read global instructions to inject
    gemini_md_path = os.path.join(PROJECT_ROOT, "GEMINI.md")
    try:
        with open(gemini_md_path, 'r', encoding='utf-8') as f:
            instructions = f.read()
    except Exception:
        instructions = "SkillOS initialized."

    # 4. Format context injection
    session_context = f"<EXTREMELY_IMPORTANT>\nYou are operating inside SkillOS.\n\nCurrent Phase: {current_state}\n\n**Below are the core SkillOS directives:**\n\n{instructions}\n</EXTREMELY_IMPORTANT>"

    # 5. Output JSON for Claude Code / Cursor / Copilot
    is_cursor = os.environ.get("CURSOR_PLUGIN_ROOT")
    is_claude = os.environ.get("CLAUDE_PLUGIN_ROOT")
    is_copilot = os.environ.get("COPILOT_CLI")

    if is_cursor:
        output = {"additional_context": session_context}
    elif is_claude and not is_copilot:
        output = {
            "hookSpecificOutput": {
                "hookEventName": "SessionStart",
                "additionalContext": session_context
            }
        }
    else:
        output = {"additionalContext": session_context}

    # Print directly to stdout for the hooking system to parse
    print(json.dumps(output))

if __name__ == "__main__":
    main()