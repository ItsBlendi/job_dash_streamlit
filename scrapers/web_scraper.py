import requests
from bs4 import BeautifulSoup
from typing import List
from models.job import Job
from utils.exceptions import ScrapingError
from config import HEADERS

class PythonOrgScraper:
    """Extracts job data via Web Scraping (BeautifulSoup)."""

    def __init__(self):
        self.url = "https://www.python.org/jobs/"

    def scrape(self) -> List[Job]:
        """Scrapes the Python.org job board."""
        try:
            response = requests.get(self.url, headers=HEADERS, timeout=10)
            response.raise_for_status()
            soup = BeautifulSoup(response.text, "html.parser")
            
            job_listings = []
            # Selector for the job list on Python.org
            items = soup.select("ol.listing_group li")
            
            for item in items:
                title_node = item.select_one("h2.listing-company a")
                if not title_node:
                    continue
                
                title = title_node.text.strip()
                link = "https://www.python.org" + title_node["href"]
                company = item.select_one("span.listing-company-name").text.split("\n")[-2].strip()
                location = item.select_one("span.listing-location").text.strip()
                
                job_listings.append(Job(
                    title=title,
                    company=company,
                    url=link,
                    location=location,
                    description="Python Specific Role gathered from Python.org",
                    source="Python.org Scraper"
                ))
            return job_listings
        except Exception as e:
            raise ScrapingError(f"Scraping failed: {e}")