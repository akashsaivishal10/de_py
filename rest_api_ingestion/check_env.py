
from pathlib import Path
from dotenv import dotenv_values

env_path = Path(".env")

print("File exists:", env_path.exists())

config = dotenv_values(env_path)

print("Available variable names:", list(config.keys()))
print("Token present:", bool(config.get("EV_API_TOKEN")))
