import json
from pathlib import Path

folder = Path(__file__).parent

with open(folder / "github_profile.json") as file:
    profile = json.load(file)

with open(folder / "posts.json") as file:
    posts = json.load(file)

print("GitHub Profile Analysis")
print("Username:", profile["login"])
print("Public Repositories:", profile["public_repos"])
print("Followers:", profile["followers"])
print("Following:", profile["following"])

print("\nAPI Data Analysis")
print("Total Posts:", len(posts))
print("Total Users:", len(set(p["userId"] for p in posts)))
print("First Post:", posts[0]["title"])
