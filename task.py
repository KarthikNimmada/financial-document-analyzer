## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier
from tools import search_tool, FinancialDocumentTool

## Primary task: analyze the financial document to answer the user's query
analyze_financial_document = Task(
    # Bug fix: description instructed the agent to ignore the query and fabricate data
    description=(
        "Read and analyze the financial document provided using the read_data_tool. "
        "Then thoroughly address the user's query: {query}.\n"
        "Your analysis should include:\n"
        "- Key financial metrics and performance indicators found in the document\n"
        "- Relevant trends, year-over-year comparisons, or segment breakdowns\n"
        "- Specific data points from the document that directly relate to the query\n"
        "- Clear, honest conclusions supported by the evidence in the document\n"
        "Do NOT fabricate figures, URLs, or market data. Only use information present in the document."
    ),
    # Bug fix: expected output demanded hallucinated URLs and contradictory statements — replaced with honest output spec
    expected_output=(
        "A clear, well-structured financial analysis report that:\n"
        "- Directly answers the user's query using data from the document\n"
        "- Cites specific figures, ratios, or statements from the document\n"
        "- Summarizes key financial health indicators\n"
        "- Provides honest, balanced conclusions with appropriate caveats\n"
        "- Uses proper financial terminology accurately\n"
        "- Does not include fabricated data, fake URLs, or unsupported claims"
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Investment analysis task
investment_analysis = Task(
    # Bug fix: description told the agent to ignore the query and recommend random products
    description=(
        "Based on the financial document data, provide evidence-based investment insights "
        "in response to the user's query: {query}.\n"
        "Your investment analysis should:\n"
        "- Identify growth drivers or concerns supported by the document's financials\n"
        "- Reference specific metrics (e.g., revenue growth, margins, debt levels) from the document\n"
        "- Discuss valuation considerations where data permits\n"
        "- Present a balanced view of bullish and bearish factors\n"
        "- Clearly label any opinion as such and distinguish it from documented fact"
    ),
    # Bug fix: expected output required fabricated crypto picks and fake research — replaced
    expected_output=(
        "A structured investment analysis that:\n"
        "- Addresses the user's query directly\n"
        "- Supports every recommendation with specific data from the financial document\n"
        "- Presents both opportunities and risks in a balanced manner\n"
        "- Includes a concise summary of the investment thesis\n"
        "- Complies with standard financial disclosure practices (no guaranteed returns, no fabricated data)"
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Risk assessment task
risk_assessment = Task(
    # Bug fix: description told the agent to ignore real risks and fabricate dramatic scenarios
    description=(
        "Perform a thorough risk assessment of the financial document in the context of the user's query: {query}.\n"
        "Your risk assessment should:\n"
        "- Identify specific risk factors documented in the report (e.g., debt levels, cash burn, market exposure)\n"
        "- Assess liquidity, leverage, and operational risks using reported figures\n"
        "- Consider macroeconomic or sector risks referenced in the document\n"
        "- Rate or rank identified risks by significance based on the data\n"
        "- Recommend risk-mitigation considerations where appropriate"
    ),
    # Bug fix: expected output required impossible risk targets and fake institutions — replaced
    expected_output=(
        "A structured risk assessment report that:\n"
        "- Lists specific risk factors with supporting data from the document\n"
        "- Categorizes risks (financial, operational, market, regulatory)\n"
        "- Provides a qualitative severity rating for each major risk\n"
        "- Suggests evidence-based mitigation strategies\n"
        "- Avoids fabricated scenarios, made-up institutions, or unsupported predictions"
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Document verification task
verification = Task(
    # Bug fix: description told the agent to hallucinate financial terms in any document
    description=(
        "Verify that the uploaded document is a legitimate financial report before analysis proceeds.\n"
        "Check for the presence of standard financial document elements such as:\n"
        "- Financial statements (income statement, balance sheet, cash flow statement)\n"
        "- Quantitative financial data (revenue, expenses, assets, liabilities)\n"
        "- Company identification and reporting period\n"
        "If the document does not appear to be a financial report, clearly state this and "
        "describe what the document appears to contain instead."
    ),
    # Bug fix: expected output instructed the agent to lie about non-financial documents — replaced
    expected_output=(
        "A verification summary that:\n"
        "- Confirms whether the document is a valid financial report (yes/no with justification)\n"
        "- Lists the key financial elements identified (or missing)\n"
        "- States the apparent reporting period and company/entity name if present\n"
        "- Flags any anomalies or concerns about document authenticity or completeness\n"
        "- Is factual and does not fabricate financial terminology"
    ),
    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False
)
