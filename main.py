import requests
from requests.auth import HTTPBasicAuth
import json
import urllib3
import google.generativeai as genai

# SSL warnings bypass
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- CONFIGURATION ---
JIRA_URL = "https://bhargavirao0108.atlassian.net/rest/api/3/search/jql"
JIRA_EMAIL = "bhargavi.rao0108@gmail.com"
JIRA_TOKEN = "ATATT3xFfGF0SHkiG4oNL0ZBl_426NyD1Detq3WSUupAdJhOPqEyINN9v2kuzcJJF9H7qni1RRCLS3zaOhELmjCA_I5Yc4aJ9yLSOXUW0-U0gvS3SlkdUvxX9cIw4eLP68ENKWMsjecQZc1CHAh7YuCEYYAWwu1IiC6RcVfluYUqF9IvgS349ig=0BF63A52"
GEMINI_API_KEY = "AIzaSyAlZiZYwz0vkIVkWLgmenvsNjwFhs22rtQ" # <--- Jo key abhi generate ki

# Gemini Setup
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-pro')

def get_ai_message(task_summary, status):
    """Gemini se humanized message generate karwane ka function"""
    prompt = f"""
    You are a kind and supportive Growth Associate. 
    A team member is working on a Jira task: "{task_summary}" which is currently in "{status}".
    Write a short, warm, and professional follow-up message (max 2 sentences). 
    The tone should be 'humanized' and helpful, not robotic or pushy. 
    Use a friendly emoji.
    """
    try:
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return "Hi! Just checking in on this task. Let me know if you need any help! 😊"

def run_agent():
    auth = HTTPBasicAuth(JIRA_EMAIL, JIRA_TOKEN)
    headers = {"Accept": "application/json", "Content-Type": "application/json"}
    payload = json.dumps({
        "jql": "project = 'OD' AND status != 'Done' order by updated DESC", 
        "maxResults": 3,
        "fields": ["summary", "status"]
    })

    print("🤖 AI Agent is checking Jira tasks...\n")
    response = requests.request("POST", JIRA_URL, data=payload, headers=headers, auth=auth, verify=False)
    
    if response.status_code == 200:
        issues = response.json().get('issues', [])
        for issue in issues:
            summary = issue['fields']['summary']
            status = issue['fields']['status']['name']
            
            # AI Logic Call
            ai_draft = get_ai_message(summary, status)
            
            print(f"📍 Task: {issue['key']} | {summary}")
            print(f"✨ AI Suggested Message: {ai_draft}\n")
            print("-" * 30)
    else:
        print(f"Error: {response.status_code}")

if __name__ == "__main__":
    run_agent()