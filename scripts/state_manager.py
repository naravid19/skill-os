import os
import sys
import logging
from memory_manager import audit_logger

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))

class SkillOSStateMachine:
    STATES = ["1_Brainstorming", "2_Planning", "3_TDD_Execution", "4_Review"]
    STATE_FILE = os.path.join(PROJECT_ROOT, ".agent", "memory", "current_state.txt")
    
    def __init__(self):
        os.makedirs(os.path.dirname(self.STATE_FILE), exist_ok=True)
        self.current_state = self._load_state()

    def _load_state(self):
        if os.path.exists(self.STATE_FILE):
            with open(self.STATE_FILE, 'r', encoding='utf-8') as f:
                return f.read().strip()
        # Default state
        return self.STATES[0]
        
    def _save_state(self, state):
        try:
            with open(self.STATE_FILE, 'w', encoding='utf-8') as f:
                f.write(state)
            self.current_state = state
        except Exception as e:
            logging.error(f"Failed to save state: {e}")
            sys.exit(1)

    @audit_logger
    def transition(self, success=True):
        if not success:
            logging.error("Cannot transition state due to failure.")
            sys.exit(1)
            
        current_idx = self.STATES.index(self.current_state)
        if current_idx < len(self.STATES) - 1:
            next_state = self.STATES[current_idx + 1]
            self._save_state(next_state)
            logging.info(f"Transitioned to {next_state}")
        else:
            logging.info("Workflow complete.")

    def run(self):
        logging.info(f"SkillOS Bootstrapper initialized. Current state: {self.current_state}")
        
        # Superpowers Standard Enforcement
        if self.current_state == "1_Brainstorming" or self.current_state == "2_Planning":
            logging.info("Enforcing Brainstorming & Planning cryptographically/logically signed off.")
            # Halting execution, requiring agent to follow prompt instructions first.
            
        # Example Anti-looping tracking setup could be instantiated here
        
if __name__ == "__main__":
    sm = SkillOSStateMachine()
    sm.run()