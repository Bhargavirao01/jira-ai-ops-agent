# 🤖 Jira-Sentience: Autonomous AI Project Ops Agent

**Jira-Sentience** is an intelligent Python-based agent that seamlessly integrates the **Jira Cloud API** with **Google Gemini AI**. This tool was developed to bridge the gap between automated project tracking and empathetic team leadership, bringing a "Human Touch" back to project management.

---

## 🌟 Key Features

* **Smart Stuck-Task Detection:** Leverages advanced **JQL (Jira Query Language)** to automatically identify tasks that have been "In Progress" for more than 48 hours without a status update.
* **Humanized AI Follow-ups:** Utilizes **Gemini Pro AI** to analyze task context and generate warm, empathetic follow-up drafts, replacing cold, robotic automated reminders.
* **Growth-Centric Design:** Purpose-built for **Growth Associates** and PMO leads to maintain team velocity and accountability without creating "follow-up fatigue."

---

## 🛠️ Tech Stack

* **Language:** Python 3.9
* **AI Engine:** Google Gemini Pro (Generative AI)
* **API Integration:** Jira REST API (v3)
* **Environment:** macOS / Virtualenv

---

## 🚀 Getting Started

### 1. Prerequisites
- Python 3.9+
- A Jira Cloud Account & API Token
- A Google AI Studio API Key (Gemini)

### 2. Installation
```bash
# Clone the repository
git clone [https://github.com/Bhargavirao01/jira-ai-ops-agent.git](https://github.com/Bhargavirao01/jira-ai-ops-agent.git)

# Install dependencies
pip install requests google-generativeai python-dotenv
