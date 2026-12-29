from fastapi import FastAPI
from github_client import fetch_repo


app = FastAPI() 


@app.get("/repo/inspect/{owner}/{name}")
def inspect_repo(owner: str, name: str):

    response = fetch_repo(owner, name)
    return response


@app.get("/health")
def health_check():
    return {"message" : "ok"}