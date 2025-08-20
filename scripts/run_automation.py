#!/usr/bin/env python3
"""
LinkedIn News Automation Runner
Main entry point for the automation
"""

import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from linkedin_news_automation.scripts.automation_runner import LinkedInNewsAutomation
from linkedin_news_automation.utils.logger import setup_logger

def main():
    """Main function to run the automation"""
    logger = setup_logger(__name__, log_file='logs/automation.log')
    
    # Check command line arguments
    mode = "schedule"
    if len(sys.argv) > 1:
        mode = sys.argv[1].lower()
    
    try:
        automation = LinkedInNewsAutomation()
        
        if mode == "preview":
            logger.info("Running in preview mode (single run)")
            automation.run_automation()
        elif mode == "schedule":
            logger.info("Starting scheduled automation")
            automation.start_scheduler()
        else:
            logger.error(f"Invalid mode: {mode}. Use 'preview' or 'schedule'")
            
    except Exception as e:
        logger.error(f"Automation failed: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()