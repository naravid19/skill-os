import json
import os
import sys
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

CATALOG_PATH = "SKILL_CATALOG.json"

def rebuild_index(skill_dirs=None):
    """Scans the skills directory and rebuilds the SKILL_CATALOG.json"""
    if skill_dirs is None:
        skill_dirs = ["skills"]
        # Allow injecting external directories via environment variable to protect personal data
        env_dirs = os.environ.get("SKILLOS_EXTERNAL_DIRS")
        if env_dirs:
            skill_dirs.extend(env_dirs.split(","))

    catalog = {}
    
    for skills_dir in skill_dirs:
        if not os.path.exists(skills_dir):
            logging.warning(f"Skills directory {skills_dir} not found.")
            continue
            
        for root, _, files in os.walk(skills_dir):
            for file in files:
                if file.endswith(".md"):
                    # Simplified extraction for catalog
                    skill_name = os.path.splitext(file)[0]
                    
                    # Avoid adding non-skills like README.md
                    if skill_name.lower() in ['readme', 'gemini', 'claude']:
                        continue
                        
                    catalog[skill_name] = {
                        "path": os.path.join(root, file).replace("\\", "/"),
                        "tags": [skill_name, "methodology"],
                        "intent": f"Handles {skill_name} phase of the methodology."
                    }
                
    try:
        with open(CATALOG_PATH, 'w') as f:
            json.dump(catalog, f, indent=2)
        logging.info("Skill catalog rebuilt successfully.")
    except Exception as e:
        logging.error(f"Failed to write catalog: {e}")
        sys.exit(1)

def get_top_skills(query, max_skills=3):
    """Retrieves up to 3 relevant skills based on query (simulated JIT)."""
    try:
        with open(CATALOG_PATH, 'r') as f:
            catalog = json.load(f)
    except FileNotFoundError:
        logging.error("Catalog not found. Please rebuild index.")
        sys.exit(1)
        
    # JIT logic (simplified exact matching, normally requires > 80% confidence)
    matches = [name for name in catalog if name.lower() in query.lower()]
    return matches[:max_skills]

if __name__ == "__main__":
    rebuild_index()