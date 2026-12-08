# Customer Complaint Handling Agents

A CrewAI project in which three AI agents analyze customer complaints, write a solution report, and draft a reply email.

## Agents

| Agent | Job |
|---|---|
| Customer Complaint Analyst | Finds categories, urgency levels and repeated patterns |
| Solution Report Writer | Writes a report with recommended actions |
| Customer Reply Email Specialist | Drafts a reply to the most urgent complaint |

## Workflow

`complaints.txt` → Analyst → Report Writer → Email Specialist

## Project Structure

```
├── agent.py          # Agent definitions and LLM setup
├── tasks.py          # Task for each agent
├── main.py           # Runs the crew
├── complaints.txt    # Sample complaints
├── requirements.txt  # Dependencies
├── .gitignore
└── .env              # API key (not uploaded to GitHub)
```

## Setup

1. Create and activate a virtual environment (Windows):

   ```
   python -m venv venv
   venv\Scripts\activate
   ```

   On macOS/Linux use `source venv/bin/activate`.

2. Install dependencies:

   ```
   pip install -r requirements.txt
   ```

3. Create a `.env` file:

   ```
   GROQ_API_KEY=your_api_key_here
   ```

4. Run the project:

   ```
   python main.py
   ```

## Output

- `report.md`: solution report
- `email.md`: draft reply email (it is not sent automatically)

## Tech Stack

Python, CrewAI, Groq (`openai/gpt-oss-120b`)