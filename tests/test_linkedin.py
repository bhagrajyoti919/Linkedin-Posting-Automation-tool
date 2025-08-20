import unittest
from unittest.mock import Mock, patch
from src.linkedin_news_automation.core.linkedin_client import LinkedInClient

class TestLinkedInClient(unittest.TestCase):
    
    @patch('src.linkedin_news_automation.core.linkedin_client.Linkedin')
    def test_connection(self, mock_linkedin):
        # Create a mock API instance
        mock_api = Mock()
        mock_api.get_profile.return_value = {
            'firstName': 'Test',
            'lastName': 'User',
            'id': 'test123'
        }
        mock_linkedin.return_value = mock_api
        
        # Create the client - the mock should prevent real authentication
        client = LinkedInClient("test@example.com", "testpass")
        
        # Verify the client was created successfully
        self.assertIsNotNone(client.api)
        self.assertEqual(client.email, "test@example.com")
        self.assertEqual(client.password, "testpass")
        
        # Verify the mock was called correctly
        mock_linkedin.assert_called_once_with("test@example.com", "testpass")
        mock_api.get_profile.assert_called_once()
    
    @patch('src.linkedin_news_automation.core.linkedin_client.Linkedin')
    def test_post_content(self, mock_linkedin):
        # Create a mock API instance
        mock_api = Mock()
        mock_api.get_profile.return_value = {
            'firstName': 'Test',
            'lastName': 'User',
            'id': 'test123'
        }
        mock_linkedin.return_value = mock_api
        
        # Create the client
        client = LinkedInClient("test@example.com", "testpass")
        
        # Test posting content
        test_content = "Test LinkedIn post content"
        result = client.post_content(test_content)
        
        # Verify the result
        self.assertTrue(result.success)
        self.assertEqual(result.content, test_content)
        self.assertIsNotNone(result.posted_at)

if __name__ == '__main__':
    unittest.main()