import httpx


def fetch_repo(owner: str, name: str):

    try: 
        response = httpx.get(
            f"https://api.github.com/repos/{owner}/{name}",
            timeout=10.0
        )
        response.raise_for_status()
        data = response.json() 
        return {
            "owner": data["owner"]["login"], 
            "name": data["name"],
            "default_branch": data["default_branch"],
            "visibility": data["visibility"],
            "language": data["language"],
            "clone_url": data["clone_url"]
        }
    
    except httpx.HTTPStatusError as exc:
        print(exc.response.status_code)

    except httpx.RequestError as exc:
        print(str(exc))



print(fetch_repo("pritamahantaase", "cf-performance-mirror"))
