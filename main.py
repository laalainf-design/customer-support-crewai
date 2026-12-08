from crewai import Crew, Process
from agent import complaint_analyst, solution_writer, email_agent
from tasks import analysis_task, report_task, email_task

with open("complaints.txt", "r", encoding="utf-8") as file:
    complaints = file.read()

crew = Crew(
    agents=[complaint_analyst, solution_writer, email_agent],
    tasks=[analysis_task, report_task, email_task],
    process=Process.sequential,
    verbose=True
)

result = crew.kickoff(inputs={"complaints": complaints})
print(result)