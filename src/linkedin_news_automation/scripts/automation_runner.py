import schedule
import time
import logging
from datetime import datetime
from ..core.reddit_client import RedditClient
from ..core.content_selector import ContentSelector
from ..core.linkedin_client import LinkedInClient
from ..utils.config_loader import ConfigLoader
from ..utils.helpers import generate_linkedin_content, save_post_history, save_automation_run_history

class LinkedInNewsAutomation:
    """Main automation class for LinkedIn news posting"""
    
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        self.config_loader = ConfigLoader()
        
        # Load configurations
        self.reddit_config = self.config_loader.get_reddit_config()
        self.linkedin_config = self.config_loader.get_linkedin_config()
        self.automation_config = self.config_loader.get_automation_config()
        
        # Initialize clients
        self.reddit_client = RedditClient(**self.reddit_config)
        self.content_selector = ContentSelector()
        self.linkedin_client = LinkedInClient(**self.linkedin_config)
        
        self.logger.info("LinkedIn News Automation initialized successfully")
    
    def run_automation(self, use_real_posting: bool = False) -> None:
        """
        Run the complete automation process
        
        Args:
            use_real_posting: If True, use real Selenium-based posting
        """
        start_time = datetime.now()
        run_id = f"run_{start_time.strftime('%Y%m%d_%H%M%S')}"
        
        self.logger.info(f"Starting LinkedIn news automation... (Real posting: {use_real_posting})")
        
        # Initialize run data
        run_data = {
            'run_id': run_id,
            'start_time': start_time.isoformat(),
            'status': 'running',
            'content_processed': {
                'reddit_posts_scanned': 0,
                'posts_filtered': 0,
                'posts_selected': 0,
                'posts_posted': 0,
                'posts_failed': 0
            },
            'source_data': {
                'subreddit': self.automation_config['subreddit'],
                'time_range': '24h',
                'min_score': self.automation_config['minimum_score'],
                'min_comments': 5
            },
            'errors': [],
            'warnings': [],
            'configuration': {
                'max_posts_per_run': 1,
                'posting_time': self.automation_config['posting_schedule'],
                'timezone': 'UTC',
                'hashtag_limit': 5
            },
            'created_at': start_time.isoformat(),
            'updated_at': start_time.isoformat()
        }
        
        try:
            # Step 1: Fetch posts from Reddit
            posts = self.reddit_client.get_top_posts(
                subreddit=self.automation_config['subreddit'],
                min_score=self.automation_config['minimum_score']
            )
            
            run_data['content_processed']['reddit_posts_scanned'] = len(posts) if posts else 0
            
            if not posts:
                self.logger.warning("No suitable posts found")
                run_data['status'] = 'completed'
                run_data['warnings'].append("No suitable posts found")
                return
            
            # Step 2: Select the best post
            selected_post = self.content_selector.select_best_post(posts)
            run_data['content_processed']['posts_filtered'] = len(posts)
            
            if not selected_post:
                self.logger.warning("No post selected")
                run_data['status'] = 'completed'
                run_data['warnings'].append("No post selected")
                return
            
            run_data['content_processed']['posts_selected'] = 1
            
            # Step 3: Generate LinkedIn content
            linkedin_content = generate_linkedin_content(selected_post)
            
            # Step 4: Post to LinkedIn
            linkedin_post = self.linkedin_client.post_content(linkedin_content)
            
            # Step 5: Save history and update run data
            if linkedin_post.success:
                save_post_history(selected_post, linkedin_post)
                run_data['content_processed']['posts_posted'] = 1
                run_data['status'] = 'completed'
                self.logger.info("Automation completed successfully!")
            else:
                run_data['content_processed']['posts_failed'] = 1
                run_data['status'] = 'failed'
                run_data['errors'].append("LinkedIn posting failed")
                self.logger.error("Automation failed at posting step")
                
        except Exception as e:
            run_data['status'] = 'failed'
            run_data['errors'].append(str(e))
            self.logger.error(f"Automation error: {e}")
        
        finally:
            # Calculate duration and finalize run data
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            run_data['end_time'] = end_time.isoformat()
            run_data['duration_seconds'] = duration
            run_data['updated_at'] = end_time.isoformat()
            
            # Save automation run history
            save_automation_run_history(run_data)
    
    def start_scheduler(self) -> None:
        """Start the scheduled automation"""
        schedule_time = self.automation_config['posting_schedule']
        
        self.logger.info(f"Scheduling automation to run daily at {schedule_time}")
        schedule.every().day.at(schedule_time).do(self.run_automation)
        
        # Run immediately for testing
        self.run_automation()
        
        self.logger.info("Scheduler started. Press Ctrl+C to stop.")
        
        while True:
            schedule.run_pending()
            time.sleep(60)

def main():
    """Main function to run the automation"""
    # Set up logging
    from ..utils.logger import setup_logger
    logger = setup_logger(__name__, log_file='logs/automation.log')
    
    try:
        automation = LinkedInNewsAutomation()
        automation.start_scheduler()
    except Exception as e:
        logger.error(f"Failed to start automation: {e}")
        raise

if __name__ == "__main__":
    main()