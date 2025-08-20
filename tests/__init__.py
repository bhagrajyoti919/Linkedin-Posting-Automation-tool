"""
Test suite for LinkedIn News Automation.

This module contains all test cases and testing utilities:
- test_linkedin: Tests for LinkedIn API functionality
- test_reddit: Tests for Reddit API functionality
"""

# Test configuration
import os
import sys

# Add src to path for testing
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

# Test imports
from .test_linkedin import TestLinkedInClient
from .test_reddit import TestRedditClient

__all__ = [
    "TestLinkedInClient",
    "TestRedditClient"
]
