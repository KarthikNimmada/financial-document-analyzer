## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

# Bug fix: `from crewai_tools import tools` is wrong — import the specific tool class
from crewai_tools import SerperDevTool
from langchain_community.document_loaders import PyPDFLoader  # Bug fix: `Pdf` is undefined; use PyPDFLoader
from crewai.tools import tool  # Bug fix: need the @tool decorator to register tools with crewai

## Creating search tool
search_tool = SerperDevTool()

## Creating custom pdf reader tool
class FinancialDocumentTool:

    @tool("Read Financial Document")  # Bug fix: missing @tool decorator — without it crewai can't use this as a tool
    def read_data_tool(path: str = 'data/sample.pdf') -> str:
        """Tool to read data from a PDF file at the given path.

        Args:
            path (str): Path of the PDF file. Defaults to 'data/sample.pdf'.

        Returns:
            str: Full text content of the financial document.
        """
        # Bug fix: was `Pdf(file_path=path).load()` — `Pdf` doesn't exist; use PyPDFLoader
        loader = PyPDFLoader(file_path=path)
        docs = loader.load()

        full_report = ""
        for data in docs:
            content = data.page_content

            # Remove extra whitespace and format properly
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")

            full_report += content + "\n"

        return full_report

    # Bug fix: was `async def` — crewai tools must be synchronous (no async)
    @tool("Analyze Investment Data")
    def analyze_investment_tool(financial_document_data: str) -> str:
        """Analyzes cleaned financial document data.

        Args:
            financial_document_data (str): Raw text from the financial document.

        Returns:
            str: Cleaned and processed financial data ready for analysis.
        """
        processed_data = financial_document_data

        # Clean up double spaces in the data
        i = 0
        while i < len(processed_data):
            if processed_data[i:i+2] == "  ":
                processed_data = processed_data[:i] + processed_data[i+1:]
            else:
                i += 1

        return processed_data  # Bug fix: was returning a placeholder string instead of actual data

    @tool("Create Risk Assessment")
    def create_risk_assessment_tool(financial_document_data: str) -> str:
        """Prepares financial document data for risk assessment.

        Args:
            financial_document_data (str): Raw text from the financial document.

        Returns:
            str: Financial data formatted for risk analysis.
        """
        # Bug fix: was `async def` — crewai tools must be synchronous
        # Returns the document data so the risk_assessor agent can analyze it
        return financial_document_data

## Creating Investment Analysis Tool (standalone for use outside the class if needed)
class InvestmentTool:
    @tool("Investment Tool")
    def analyze_investment_tool(financial_document_data: str) -> str:
        """Analyze investment data from a financial document."""
        return financial_document_data

## Creating Risk Assessment Tool
class RiskTool:
    @tool("Risk Tool")
    def create_risk_assessment_tool(financial_document_data: str) -> str:
        """Create a risk assessment from financial document data."""
        return financial_document_data
