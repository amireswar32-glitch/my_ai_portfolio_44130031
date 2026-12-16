# AI Mini-Project — AI Study Plan Generator

## Aim
Create a small web app that generates a practical study plan from a topic, available daily study time and number of days.

## Features
- Accepts a learning topic and study preferences.
- Uses an AI model when `OPENAI_API_KEY` is configured.
- Displays a clearly labelled sample plan if no API key is configured.
- Reminds the user to review and adapt the plan.

## Setup
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Optional AI setup
Set the `OPENAI_API_KEY` environment variable before launching the app. The app uses the OpenAI Python SDK and the Responses API. Keep the key private; do not paste it into source code or commit it to GitHub.

Windows PowerShell (current terminal only):
```powershell
$env:OPENAI_API_KEY="your_api_key_here"
streamlit run app.py
```

## Responsible use
The generated plan is a suggested starting point. Check that the topics and workload match your course and goals.
