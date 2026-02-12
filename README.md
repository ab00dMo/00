# Class 0 Task

## Requirements
- pydantic-settings==2.12.0

## Files
- settings.py: Settings class using .env
- main.py: basic logging + reading config
- .env: local environment variables (ignored)
- .gitignore: ignores .env and cache files

## Run
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py