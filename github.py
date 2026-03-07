import os
from http.client import responses

import requests
from dotenv import load_dotenv
from langchain_core.documents import Document


load_dotenv()
github_token = os.getenv("GITHUB_TOKEN")

def fetch_github(owner, repo, endpoint):
    url= f"https://api.github.com/repos/{owner}/{repo}/{endpoint}"
    print(url)
    headers={
        "Authorization":f"Bearer {github_token}",
        "Accept": "application/vnd.github+json"
    }
    response = requests.get(url, headers=headers)
    if response.status_code==200:
        data =response.json()
    else:
        print("Failed calling github",response.status_code)
        return []
    return data

def load_issues(issues):
    docs=[]
    for entry in issues:
        metadata = {
            "author": entry["user"]["login"],
            "comments": entry["comments"],
            "body": entry["body"],
            "labels": entry["labels"],
            "Created_at": entry["created_at"]
        }
        data = entry["title"]
        if entry["body"]:
            data+=entry["body"]
        doc = Document(page_content=data, metadata=metadata)
        docs.append(doc)
    return docs

def fetch_github_issues(owner, repo):
    data = fetch_github(owner,repo,"issues")
    return load_issues(data)


# repo = "github_ai_agent"
# print(fetch_github(os.getenv("OWNER"),repo))