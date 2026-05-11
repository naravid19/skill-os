import os
import json
import time
import functools
import logging
import sys

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
LOG_DIR = os.path.join(PROJECT_ROOT, ".agent", "logs")
MEMORY_FILE = os.path.join(PROJECT_ROOT, ".agent", "memory", "project_state.md")

os.makedirs(LOG_DIR, exist_ok=True)
os.makedirs(os.path.dirname(MEMORY_FILE), exist_ok=True)

def audit_logger(func):
    """Decorator to log function execution and state."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        session_id = str(int(time.time()))
        log_path = os.path.join(LOG_DIR, f"log_{session_id}.json")
        
        try:
            result = func(*args, **kwargs)
            status = "SUCCESS"
            error = None
        except Exception as e:
            status = "FAILED"
            error = str(e)
            result = None
            logging.error(f"Execution failed: {e}")
            
        log_entry = {
            "function": func.__name__,
            "args": str(args),
            "kwargs": str(kwargs),
            "status": status,
            "error": error,
            "timestamp": session_id
        }
        
        try:
            with open(log_path, 'w', encoding='utf-8') as f:
                json.dump(log_entry, f, indent=2)
        except Exception as write_err:
            logging.error(f"Failed to write audit log: {write_err}")
            sys.exit(1)
            
        update_project_state(log_entry)
        
        if error:
            # Explicit exit code on failure per Superpowers standard
            sys.exit(1)
            
        return result
    return wrapper

def update_project_state(log_entry):
    """Condenses logs into a lightweight markdown memory."""
    state_content = f"## Last Action: {log_entry['function']}\n"
    state_content += f"- **Status:** {log_entry['status']}\n"
    state_content += f"- **Timestamp:** {log_entry['timestamp']}\n"
    if log_entry['error']:
        state_content += f"- **Error:** {log_entry['error']}\n"
    state_content += "\n"
    
    try:
        with open(MEMORY_FILE, 'a', encoding='utf-8') as f:
            f.write(state_content)
    except Exception as e:
        logging.error(f"Failed to update project state: {e}")
        sys.exit(1)
        
if __name__ == "__main__":
    # Test execution
    @audit_logger
    def test_action():
        logging.info("Executing test action...")
    test_action()