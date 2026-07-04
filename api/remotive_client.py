import requests
from typing import List
from models.job import Job
from utils.exceptions import APIError
from config import REMOTIVE_API_URL, HEADERS

class RemotiveClient:
    """Consumes external Job APIs (API Development requirement)."""
    
    def __init__(self):
        self.url = REMOTIVE_API_URL
        self.headers = HEADERS

    def get_remote_jobs(self, limit: int = 10) -> List[Job]:
        """Fetches jobs and converts them into Job objects (OOP)."""
        try:
            response = requests.get(self.url, params={"limit": limit}, headers=self.headers, timeout=10)
            response.raise_for_status()
            data = response.json()
            
            job_objects = []
            for item in data.get("jobs", []):
                # Clean and transform the API data
                job_objects.append(Job(
                    title=item.get("title", "No Title"),
                    company=item.get("company_name", "Unknown"),
                    url=item.get("url", ""),
                    location=item.get("candidate_required_location", "Remote"),
                    description=item.get("description", ""),
                    source="Remotive API",
                    posted_at=item.get("publication_date", "N/A")
                ))
            return job_objects
        except Exception as e:
            raise APIError(f"API Fetch failed: {e}")