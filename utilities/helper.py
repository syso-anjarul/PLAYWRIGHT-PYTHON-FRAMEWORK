import json
from pathlib import Path
ROOT_DIR=Path(__file__).resolve().parent.parent

def load_json(relative_path:str)->dict:
    file_path=ROOT_DIR/ relative_path
    with open(file_path,"r",encoding="utf-8") as f:
        return json.load(f)
