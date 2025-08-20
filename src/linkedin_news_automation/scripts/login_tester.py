import logging
from ..utils.config_loader import ConfigLoader
from ..core.linkedin_client import LinkedInClient
from ..utils.logger import setup_logger

def test_linkedin_login():
    """Test LinkedIn login functionality"""
    logger = setup_logger(__name__)
    
    try:
        config_loader = ConfigLoader()
        linkedin_config = config_loader.get_linkedin_config()
        
        logger.info("Testing LinkedIn login...")
        
        # Try to connect to LinkedIn
        linkedin_client = LinkedInClient(**linkedin_config)
        
        logger.info("✅ LinkedIn login test passed!")
        return True
        
    except Exception as e:
        logger.error(f"LinkedIn login test failed: {e}")
        return False

if __name__ == "__main__":
    test_linkedin_login()