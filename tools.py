from langchain.tools import tool 
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os 
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool 
def web_search(query : str) -> str:
    """ Search the for recent and reliable information on a topic. Return Titles, URLs, and Snippets. """
    results = tavily.search(query = query, num_results=5)
    return results

print(web_search("What are the recent news on war ?"))