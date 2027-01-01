from langchain.tools import tool
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os
from dotenv import load_dotenv

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

# Web Search Tool for URLs
@tool
def web_search(query:str)->str:
    """Search the web for recent and reliable information on a topic. Returns Titles,URLs and Snippets."""
    try:
        results = tavily.search(query=query,max_results=5)

        out=[]
        for r in results["results"]:
            out.append(
                f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
            )

        return "\n-----\n".join(out)
    except Exception as e:
        return "Could not search the web!!"

# Web Scraping Tool
@tool
def scrape_url(url:str)->str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url,timeout=8,headers={"User-Agent":"Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"

# Academic Research Papers Tool
@tool
def academic_search(query: str) -> str:
    """Search academic research papers and scientific studies."""

    url = "https://api.semanticscholar.org/graph/v1/paper/search"

    params = {
        "query": query,
        "limit": 5,
        "fields": "title,abstract,year,url,citationCount,openAccessPdf"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=15
        )
        response.raise_for_status()

        papers = response.json().get("data", [])

        results = []

        for paper in papers:
            results.append(
                f"""
                Title: {paper.get('title')}
                Year: {paper.get('year')}
                Abstract: {paper.get('abstract')}
                URL: {paper.get('url')}
                Citations: {paper.get('citationCount')}
                """
            )

        return "\n---\n".join(results)

    except requests.RequestException as e:
        return f"Academic search failed: {e}"

# NEWS Search Tool
@tool
def news_research(query: str) -> str:
    """Search for recent news, announcements,
    industry developments and current events."""
    try:
        results = tavily.search(
            query=query,
            topic="news",
            time_range="month",
            max_results=5
        )
        out=[]
        for r in results["results"]:
            out.append(
                f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
            )
            
        return "\n-----\n".join(out)
    except Exception as e:
        return "Could not search for news!!"

# Statistics Research Tool
@tool
def statistics_research(indicator: str, country: str = "WLD") -> str:
    """Retrieve structured economic and development
    statistics from the World Bank API."""

    url = f"https://api.worldbank.org/v2/country/{country}/indicator/{indicator}"

    try:
        response = requests.get(
            url,
            params={"format": "json", "per_page": 10},
            timeout=15
        )

        response.raise_for_status()
        result = response.json()

        if len(result) < 2 or not result[1]:
            return "No statistical data found."

        data = result[1]

        return "\n".join(
            f"Year: {x['date']} | Value: {x['value']}"
            for x in data if x["value"] is not None
        )

    except Exception as e:
        return f"Error fetching statistics: {e}"