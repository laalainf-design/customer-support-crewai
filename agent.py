from dotenv import load_dotenv
from crewai import Agent, LLM

# Load API key from .env
load_dotenv()

# Groq LLM
llm = LLM(
    model="groq/openai/gpt-oss-120b",
    temperature=0.3
)


# =========================================================
# AGENT 1: COMPLAINT ANALYST
# =========================================================

complaint_analyst = Agent(
    role="Customer Complaint Analyst",

    goal=(
        "Analyze customer complaints accurately and identify the "
        "main problems, their categories, urgency levels, "
        "and repeated patterns."
    ),

    backstory=(
        "You are an experienced customer support analyst. "
        "You carefully read every complaint, group similar issues, "
        "highlight urgent cases, and never invent information "
        "that is not present in the complaints."
    ),

    llm=llm,
    verbose=True
)


# =========================================================
# AGENT 2: SOLUTION REPORT WRITER
# =========================================================

solution_writer = Agent(
    role="Solution Report Writer",

    goal=(
        "Convert the complaint analysis into a clear report "
        "with practical solutions for each problem."
    ),

    backstory=(
        "You are a customer experience expert. "
        "You present complaint findings in a structured way using "
        "a summary, key issues, priority levels, "
        "and realistic recommended actions."
    ),

    llm=llm,
    verbose=True
)


# =========================================================
# AGENT 3: CUSTOMER REPLY EMAIL SPECIALIST
# =========================================================

email_agent = Agent(
    role="Customer Reply Email Specialist",

    goal=(
        "Write a polite, concise, and professional reply email "
        "that acknowledges the customer's problem and explains "
        "the next steps."
    ),

    backstory=(
        "You are an expert in customer communication. "
        "You write calm and respectful emails, apologize when "
        "appropriate, and never promise refunds or deadlines "
        "that are not mentioned in the report."
    ),

    llm=llm,
    verbose=True
)