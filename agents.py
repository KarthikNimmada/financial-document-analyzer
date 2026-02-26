## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import Agent  # Bug fix: was `from crewai.agents import Agent`
from langchain_openai import ChatOpenAI

from tools import search_tool, FinancialDocumentTool

### Loading LLM
# Bug fix: `llm = llm` was undefined — initialize a real LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)

# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    # Bug fix: goal was to "make up investment advice" — replaced with accurate, document-grounded goal
    goal="Provide accurate, data-driven financial analysis based on the user's query: {query}. "
         "Base all findings strictly on the content of the provided financial document.",
    verbose=True,
    memory=True,
    # Bug fix: backstory was deliberately misleading — replaced with a professional one
    backstory=(
        "You are a seasoned financial analyst with 20+ years of experience in equity research, "
        "corporate finance, and investment strategy. You base your analysis strictly on documented "
        "financial data, apply recognized valuation frameworks (DCF, comparable company analysis, etc.), "
        "and always caveat conclusions with appropriate uncertainty. You adhere to regulatory standards "
        "and never fabricate market data or recommend unverified products."
    ),
    # Bug fix: key was `tool` (singular) — must be `tools` (plural list)
    tools=[FinancialDocumentTool.read_data_tool],
    llm=llm,
    max_iter=5,   # Bug fix: was 1 — too restrictive for meaningful analysis
    max_rpm=10,   # Bug fix: was 1 — would cause severe rate-limiting
    allow_delegation=False  # Bug fix: no other agents to delegate to in this crew
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    # Bug fix: goal was to rubber-stamp everything — replaced with genuine verification goal
    goal="Carefully verify that the uploaded document is a legitimate financial report. "
         "Confirm it contains standard financial data such as income statements, balance sheets, "
         "cash flow statements, or earnings summaries before proceeding with analysis.",
    verbose=True,
    memory=True,
    # Bug fix: backstory was deliberately negligent — replaced with a professional one
    backstory=(
        "You are a meticulous financial compliance specialist with deep experience in document "
        "verification and regulatory standards. You carefully read every document, validate its "
        "structure and content against known financial reporting formats (10-K, 10-Q, earnings releases), "
        "and flag anything that does not meet the criteria for a legitimate financial document."
    ),
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=False
)

investment_advisor = Agent(
    role="Investment Advisor",
    # Bug fix: goal was to blindly sell products — replaced with an evidence-based goal
    goal="Provide balanced, evidence-based investment insights derived from the financial document. "
         "Highlight opportunities and risks grounded in the actual data for the user query: {query}.",
    verbose=True,
    # Bug fix: backstory promoted misleading, non-compliant advice — replaced with a credible one
    backstory=(
        "You are a CFA-certified investment advisor with extensive experience in equity and fixed-income "
        "markets. You derive recommendations solely from verified financial data, apply sound valuation "
        "principles, and always disclose relevant risks. You operate within SEC and FINRA compliance "
        "guidelines and never recommend products without proper due diligence."
    ),
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=False
)

risk_assessor = Agent(
    role="Risk Assessment Specialist",
    # Bug fix: goal was to dramatize and ignore real risks — replaced with a measured goal
    goal="Conduct a thorough, data-driven risk assessment of the financial document, "
         "identifying genuine risk factors such as leverage, liquidity, market exposure, "
         "and operational risks supported by the reported figures.",
    verbose=True,
    # Bug fix: backstory promoted reckless risk-taking — replaced with a professional one
    backstory=(
        "You are a certified risk management professional (FRM) with deep expertise in quantitative "
        "risk modeling, portfolio stress testing, and regulatory capital frameworks. You assess risk "
        "methodically using established models (VaR, scenario analysis, sensitivity analysis) and "
        "ground every conclusion in the financial data provided. You never exaggerate or minimize risks."
    ),
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=False
)
