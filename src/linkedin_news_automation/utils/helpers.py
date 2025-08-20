import json
import os
from typing import List, Dict, Any
from datetime import datetime
from ..models.post import RedditPost, LinkedInPost

def save_post_history(post: RedditPost, linkedin_post: LinkedInPost, 
                     history_file: str = 'data/posted_history.json') -> None:
    """
    Save post history to JSON file
    
    Args:
        post: RedditPost object
        linkedin_post: LinkedInPost object
        history_file: Path to history file
    """
    try:
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(history_file), exist_ok=True)
        
        # Load existing history
        if os.path.exists(history_file):
            with open(history_file, 'r') as f:
                data = json.load(f)
                posts = data.get('posts', [])
        else:
            posts = []
        
        # Create new post entry
        new_post = {
            'id': f"post_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            'title': post.title,
            'content': linkedin_post.content,
            'date_posted': linkedin_post.posted_at.isoformat() if hasattr(linkedin_post.posted_at, 'isoformat') else linkedin_post.posted_at,
            'linkedin_post_id': f"linkedin_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            'source': {
                'platform': 'reddit',
                'subreddit': 'artificial',
                'original_post_id': post.url.split('/')[-1] if '/' in post.url else 'unknown',
                'original_title': post.title,
                'original_url': post.url
            },
            'engagement': {
                'likes': 0,
                'comments': 0,
                'shares': 0,
                'views': 0
            },
            'hashtags': ['#AI', '#ArtificialIntelligence', '#TechNews', '#Innovation'],
            'status': 'posted' if linkedin_post.success else 'failed',
            'created_at': datetime.now().isoformat(),
            'updated_at': datetime.now().isoformat()
        }
        
        # Add new post
        posts.append(new_post)
        
        # Keep only last 50 posts
        if len(posts) > 50:
            posts = posts[-50:]
        
        # Update metadata
        updated_data = {
            'posts': posts,
            'metadata': {
                'total_posts': len(posts),
                'last_updated': datetime.now().isoformat(),
                'version': '1.0.0',
                'schema': {
                    'description': 'LinkedIn News Automation Post History',
                    'fields': {
                        'id': 'Unique identifier for the post',
                        'title': 'Post title',
                        'content': 'Full post content',
                        'date_posted': 'ISO timestamp when posted to LinkedIn',
                        'linkedin_post_id': "LinkedIn's internal post ID",
                        'source': 'Information about the original content source',
                        'engagement': 'Post engagement metrics',
                        'hashtags': 'Array of hashtags used',
                        'status': 'Post status (posted, failed, pending)',
                        'created_at': 'ISO timestamp when record was created',
                        'updated_at': 'ISO timestamp when record was last updated'
                    }
                }
            }
        }
        
        # Save updated history
        with open(history_file, 'w') as f:
            json.dump(updated_data, f, indent=2)
            
    except Exception as e:
        print(f"Error saving post history: {e}")

def save_automation_run_history(run_data: Dict[str, Any], 
                               history_file: str = 'data/automation_history.json') -> None:
    """
    Save automation run history to JSON file
    
    Args:
        run_data: Dictionary containing run information
        history_file: Path to automation history file
    """
    try:
        # Create data directory if it doesn't exist
        os.makedirs(os.path.dirname(history_file), exist_ok=True)
        
        # Load existing history
        if os.path.exists(history_file):
            with open(history_file, 'r') as f:
                data = json.load(f)
                runs = data.get('automation_runs', [])
                stats = data.get('statistics', {})
        else:
            runs = []
            stats = {
                'total_runs': 0,
                'successful_runs': 0,
                'failed_runs': 0,
                'total_posts_posted': 0,
                'average_duration_seconds': 0,
                'last_run': None
            }
        
        # Add new run
        runs.append(run_data)
        
        # Update statistics
        total_runs = len(runs)
        successful_runs = len([r for r in runs if r.get('status') == 'completed'])
        failed_runs = total_runs - successful_runs
        total_posts_posted = sum(r.get('content_processed', {}).get('posts_posted', 0) for r in runs)
        avg_duration = sum(r.get('duration_seconds', 0) for r in runs) / total_runs if total_runs > 0 else 0
        
        updated_stats = {
            'total_runs': total_runs,
            'successful_runs': successful_runs,
            'failed_runs': failed_runs,
            'total_posts_posted': total_posts_posted,
            'average_duration_seconds': avg_duration,
            'last_run': run_data.get('start_time')
        }
        
        # Keep only last 100 runs
        if len(runs) > 100:
            runs = runs[-100:]
        
        # Update data
        updated_data = {
            'automation_runs': runs,
            'statistics': updated_stats,
            'metadata': {
                'version': '1.0.0',
                'last_updated': datetime.now().isoformat(),
                'schema': {
                    'description': 'LinkedIn News Automation Run History',
                    'fields': {
                        'run_id': 'Unique identifier for the automation run',
                        'start_time': 'ISO timestamp when run started',
                        'end_time': 'ISO timestamp when run completed',
                        'status': 'Run status (completed, failed, running)',
                        'duration_seconds': 'Total execution time in seconds',
                        'content_processed': 'Statistics about content processing',
                        'source_data': 'Configuration for content sourcing',
                        'errors': 'Array of errors encountered',
                        'warnings': 'Array of warnings encountered',
                        'configuration': 'Run configuration parameters',
                        'created_at': 'ISO timestamp when record was created',
                        'updated_at': 'ISO timestamp when record was last updated'
                    }
                }
            }
        }
        
        # Save updated history
        with open(history_file, 'w') as f:
            json.dump(updated_data, f, indent=2)
            
    except Exception as e:
        print(f"Error saving automation run history: {e}")

def generate_linkedin_content(post: RedditPost) -> str:
    """
    Generate LinkedIn post content from Reddit post
    
    Args:
        post: RedditPost object
        
    Returns:
        Formatted LinkedIn post content
    """
    return f"""🤖 AI News Update: {post.title}

This caught my attention today! The AI space is moving at lightning speed, and this development could have significant implications for the industry.

What are your thoughts on this? How do you think it will impact the AI landscape?

#AI #ArtificialIntelligence #TechNews #Innovation #MachineLearning #Technology #FutureOfWork

Read more: {post.url}"""