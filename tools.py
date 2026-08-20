from langchain.tools import tool
import requests
import os
from dotenv import load_dotenv
from bs4 import BeautifulSoup
from tavily import TavilyClient

load_dotenv()

tavily = TavilyClient(api_key = os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
    """ Search the web for recent and relaible information on a topic. Returns Title, URL and snippts. """
    results = tavily.search(query=query,max_results=5)

    out = []

    for r in results['results']:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )
    
    return "\n----\n".join(out)


@tool
def scrap_url(url: str) -> str:
    """Scrap and return clean text content from the given URL for deeper reading """

    try:
        resp = requests(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        for tag in soup(["script", "footer", "style", "nav"]):
            tag.decompose()

        return soup.getText(seperator= " ", strip=True)[:3000]    

    except Exception as e:
        f"Could not scrap url: {str(e)}"    
print(web_search.invoke("Which country has been more severely affected by the war between the United States and Iran—the United States or Iran?"))