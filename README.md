# Jira Sub-task Creator

A simple Python script to **create Jira sub-tasks under an existing parent task** using the Jira Cloud REST API.  
Credentials and configuration are securely loaded from a `.env` file.

---

## ✨ Features
- ✅ Create one or more sub-tasks under a given parent Jira issue  
- 🔑 Securely load Jira credentials and settings from `.env`  
- 🌐 Uses [Atlassian REST API v3](https://developer.atlassian.com/cloud/jira/platform/rest/v3/)

---

## 📦 Requirements
- Python **3.8+**
- Jira Cloud account with API token
- Enabled **Sub-task** issue type in your Jira project

Install dependencies:

```bash
pip install -r requirements.txt
```

## ⚙️ Setup

1. Clone this repository:

```bash
git clone https://github.com/your-username/jira-subtask-creator.git
cd jira-subtask-creator
```
2. Create a .env file in the project root (based on .env.example):

```bash
cp .env.example .env
```

3. Fill in your Jira credentials in .env:

```
JIRA_DOMAIN=your-domain.atlassian.net # Your Jira Cloud domain (e.g., company.atlassian.net)
JIRA_EMAIL=your-email@example.com # Your Atlassian account email
JIRA_API_TOKEN=your-api-token # Generate at https://id.atlassian.com/manage-profile/security/api-tokens
JIRA_PARENT_KEY=PROJ-123 # the parent issue key where sub-tasks will be created (for example PROJ-123)
```

4. Edit create_subtasks.py to define the sub-tasks you want to create. Example snippet inside that file:

```python
subtasks = [
    {"summary": "Child task 1", "description": "Details about child task 1"},
    {"summary": "Child task 2", "description": "Details about child task 2"},
]
```

## ▶️ Usage
Run the script:
```bash
python create_subtasks.py
```
Example output:
```bash
✅ Created sub-task PROJ-124 under PROJ-123
✅ Created sub-task PROJ-125 under PROJ-123
```
## 📂 Project Structure
```text
jira-subtask-creator/
    ├── create_subtasks.py   # Main script to create sub-tasks
    ├── .env.example         # Example environment config
    ├── requirements.txt     # Python dependencies
    ├── .gitignore           # Ignore rules
    └── README.md            # Documentation
```
## 🔒 Security Notes

❌ Never commit .env with real credentials

- ✅ .env is already listed in .gitignore
- 🔄 Rotate your Jira API token if it leaks
- 🔐 Prefer using a separate automation account for API access

## 🚀 Future Improvements

- 📑 Load sub-tasks from CSV/JSON files for bulk creation
- 💻 Add CLI arguments (e.g., --parent PROJ-123 --csv subtasks.csv)
- 📊 Improve error handling, logging, and reporting

## 📖 References

- [Jira Cloud REST API](https://developer.atlassian.com/cloud/jira/platform/rest/v3/)
- [Generate Atlassian API Tokens](https://id.atlassian.com/manage-profile/security/api-tokens)
- [python-dotenv](https://pypi.org/project/python-dotenv/)