'''
Script to create sub-tasks in Jira under a specified parent issue.

Author: Tariq Imtinan
Date: 2024-06-20
'''
import os
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

# --- Load secrets from .env ---
load_dotenv()

JIRA_DOMAIN = os.getenv("JIRA_DOMAIN")
EMAIL = os.getenv("JIRA_EMAIL")
API_TOKEN = os.getenv("JIRA_API_TOKEN")
PARENT_ISSUE_KEY = os.getenv("JIRA_PARENT_KEY")

'''
--- Sub-tasks list (could be loaded from CSV later) ---
subtasks = [
    {"summary": "Child task 1", "description": "Details about child task 1", "timetracking": "30m"},
    {"summary": "Child task 2", "description": "Details about child task 2", "timetracking": "30m"},
]
'''
subtasks = []

# --- Jira API endpoint ---
URL = f"https://{JIRA_DOMAIN}/rest/api/3/issue"

# Auth
auth = HTTPBasicAuth(EMAIL, API_TOKEN)

# Headers
headers = {
    "Accept": "application/json",
    "Content-Type": "application/json"
}

# --- Create subtasks ---
for subtask in subtasks:
    payload = {
        "fields": {
            "project": {"key": PARENT_ISSUE_KEY.split("-")[0]},  # project prefix
            "parent": {"key": PARENT_ISSUE_KEY},
            "summary": subtask["summary"],
            "description": {
                "type": "doc",
                "version": 1,
                "content": [
                    {
                        "type": "paragraph",
                        "content": [
                            {
                                "type": "text",
                                "text": subtask["description"]
                            }
                        ]
                    }
                ]
            },
            "timetracking": {
                "originalEstimate": subtask["timetracking"]
            },
            "issuetype": {"name": "Sub-task"}
        }
    }

    response = requests.post(URL, json=payload, headers=headers, auth=auth, timeout=10)

    if response.status_code == 201:
        issue_key = response.json().get("key")
        print(f"✅ Created sub-task {issue_key} under {PARENT_ISSUE_KEY}")
    else:
        print(f"❌ Failed: {response.status_code} - {response.text}")
