"""
LinkedIn News Automation Package

A Python automation tool that fetches AI news from Reddit and posts them to LinkedIn.
"""

__version__ = "1.0.0"
__author__ = "LinkedIn News Automation Team"
__description__ = "Automated LinkedIn posting of AI news from Reddit"

# Import main components for easy access
from .core.linkedin_client import LinkedInClient
from .core.reddit_client import RedditClient
from .core.content_selector import ContentSelector
from .models.post import LinkedInPost, RedditPost
from .scripts.automation_runner import LinkedInNewsAutomation

# Main exports
__all__ = [
    "LinkedInClient",
    "RedditClient", 
    "ContentSelector",
    "LinkedInPost",
    "RedditPost",
    "LinkedInNewsAutomation",
    "__version__",
    "__author__",
    "__description__"
]
