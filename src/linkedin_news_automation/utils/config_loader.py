import os
from typing import Dict, Any, List
from dotenv import load_dotenv
import logging

class ConfigLoader:
    """Load and validate configuration from environment variables"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.load_environment()
    
    def load_environment(self) -> None:
        """Load environment variables from .env file"""
        env_path = os.path.join(os.path.dirname(__file__), '..', '..', '..', '.env')
        if os.path.exists(env_path):
            load_dotenv(env_path)
            self.logger.info("Loaded environment variables from .env file")
        else:
            self.logger.warning(".env file not found, using system environment variables")
    
    def validate_required_vars(self, required_vars: List[str]) -> None:
        """
        Validate that required environment variables are set
        
        Args:
            required_vars: List of required environment variable names
            
        Raises:
            ValueError: If any required variables are missing
        """
        missing_vars = []
        for var in required_vars:
            if not os.getenv(var):
                missing_vars.append(var)
        
        if missing_vars:
            error_msg = f"Missing required environment variables: {', '.join(missing_vars)}"
            self.logger.error(error_msg)
            raise ValueError(error_msg)
    
    def get_reddit_config(self) -> Dict[str, str]:
        """Get Reddit API configuration"""
        required_vars = ['REDDIT_CLIENT_ID', 'REDDIT_CLIENT_SECRET']
        self.validate_required_vars(required_vars)
        
        return {
            'client_id': os.getenv('REDDIT_CLIENT_ID'),
            'client_secret': os.getenv('REDDIT_CLIENT_SECRET'),
            'user_agent': os.getenv('REDDIT_USER_AGENT', 'LinkedInNewsBot/1.0')
        }
    
    def get_linkedin_config(self) -> Dict[str, str]:
        """Get LinkedIn configuration"""
        required_vars = ['LINKEDIN_EMAIL', 'LINKEDIN_PASSWORD']
        self.validate_required_vars(required_vars)
        
        return {
            'email': os.getenv('LINKEDIN_EMAIL'),
            'password': os.getenv('LINKEDIN_PASSWORD')
        }
    
    def get_automation_config(self) -> Dict[str, Any]:
        """Get automation configuration"""
        return {
            'posting_schedule': os.getenv('POSTING_SCHEDULE', '11:00'),
            'minimum_score': int(os.getenv('MINIMUM_SCORE', '50')),
            'subreddit': os.getenv('SUBREDDIT', 'artificial')
        }