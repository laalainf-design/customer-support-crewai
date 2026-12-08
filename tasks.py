from crewai import Task
from agent import complaint_analyst, solution_writer, email_agent

analysis_task = Task(
    description=(
        "Analyze these customer complaints:\n{complaints}\n"
        "Find the category, urgency level, and repeated patterns."
    ),
    expected_output="A list of complaints with category, urgency, and patterns.",
    agent=complaint_analyst
)

report_task = Task(
    description=(
        "Write a short solution report based only on the complaint analysis. "
        "Do not invent statistics, baselines, dates, or discounts. "
        "Write every action as a suggestion, not as something already done. "
        "Keep it under 300 words."
    ),
    expected_output="A short report with summary, key issues, priorities, and suggested actions.",
    agent=solution_writer,
    context=[analysis_task],
    output_file="report.md"
)

email_task = Task(
    description=(
        "Write a reply email to the customer with the most urgent complaint. "
        "No action has been taken yet. Do not say a refund or replacement "
        "has been started, and do not offer discounts or deadlines. "
        "Only say that the issue has been received and will be reviewed."
    ),
    expected_output="A short professional email with subject and body.",
    agent=email_agent,
    context=[analysis_task],
    output_file="email.md"
)