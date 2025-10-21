# Automations Starter

Reusable Python starter: Typer CLI, logging, dotenv, tenacity retries, tests.

v setup
sh
n -m venv .venv
e .venv/bin/activate
n -m pip install --upgrade pip
nstall -e ".[tests]"