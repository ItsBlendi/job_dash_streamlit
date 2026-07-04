from dataclasses import dataclass, field
from typing import Optional, List

@dataclass
class Job:
    """Represents a Job Listing entity."""
    title: str
    company: str
    url: str
    location: str = "Remote"
    description: str = ""
    salary_min: Optional[int] = None
    salary_max: Optional[int] = None
    source: str = "Unknown"
    skills: List[str] = field(default_factory=list)
    posted_at: str = "Recent"

    def to_dict(self) -> dict:
        """Converts object to dictionary for database insertion."""
        return {
            "title": self.title,
            "company": self.company,
            "url": self.url,
            "location": self.location,
            "description": self.description,
            "salary_min": self.salary_min,
            "salary_max": self.salary_max,
            "source": self.source,
            "skills": ", ".join(self.skills),
            "posted_at": self.posted_at
        }