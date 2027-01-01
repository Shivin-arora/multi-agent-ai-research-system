from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search,scrape_url,academic_search,news_research,statistics_research
from dotenv import load_dotenv

load_dotenv()

# Model setup
llm = ChatGoogleGenerativeAI(model="gemini-3.1-flash-lite",temperature=0)

# Wev Search Agent
def build_search_agent():
    return create_agent(
        model = llm,
        tools = [web_search]
    )

# Web Reader Agent
def build_reader_agent():
    return create_agent(
        model = llm,
        tools = [scrape_url]
    )

# Research Coordinator Agent
def build_research_coordinator():

    return create_agent(
        model=llm,
        tools=[
            academic_search,
            news_research,
            statistics_research
        ],
        system_prompt="""
        You are an autonomous research coordinator.

        You receive:
        1. User research topic.
        2. Initial web search results.

        Decide whether additional research is necessary.

        Available capabilities:

        - Academic search: scientific research and papers.
        - News research: recent events and developments.
        - Statistics research: numerical evidence and datasets.

        Rules:

        1. Do not repeat general web searches.
        2. Select only relevant research tools.
        3. You may select multiple tools.
        4. You may decide that no additional research is needed.
        5. Explain the relevance of additional findings.
        6. Preserve source URLs.
        """
    )

# Writer Chain
writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

        Topic: {topic}

        Research Gathered:
        {research}

        Structure the report as:
        - Introduction
        - Key Findings (minimum 3 well-explained points)
        - Conclusion
        - Sources (list all URLs found in the research)

        
        - Use all the provided research sources.
        - Do not invent facts, statistics or citations.
        - Distinguish established facts from uncertain claims.
        - Include source URLs alongside relevant findings.
        - Avoid repeating the same information.

        Be detailed, factual and professional."""
    )
])

writer_chain = writer_prompt | llm | StrOutputParser()

# Critic Chain
critic_prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a sharp and constructive research critic. Be honest and specific.  
        - Check whether important claims are supported
        by the provided research.
        - Identify unsupported statistics and factual claims.
        - Identify missing citations.
        - Check whether important research findings
        have been omitted.
    """),
    ("human", """Review the research report below and evaluate it strictly.

        Report:
        {report}
        
        Original Research:
        {research}

        Respond in this exact format:

        Score: X/10

        Strengths:
        - ...
        - ...

        Areas to Improve:
        - ...
        - ...

        One line verdict:
        ..."""
    )
])

critic_chain = critic_prompt | llm | StrOutputParser()