import os
import unittest
from unittest.mock import patch, Mock

from src.llm.llm_client import generate_response


class TestLLMClient(unittest.TestCase):

    @patch("src.llm.llm_client.requests.post")
    @patch.dict(os.environ, {
        "LLM_API_KEY": "mock-key",
        "LLM_MODEL": "mock-model",
        "LLM_BASE_URL": "https://example.com/mock"
    })
    def test_generate_response(self, mock_post):

        mock_response = Mock()

        mock_response.json.return_value = {
            "choices": [
                {
                    "message": {
                        "content": "The most common complaint is noise."
                    }
                }
            ]
        }

        mock_response.raise_for_status.return_value = None
        mock_post.return_value = mock_response

        result = generate_response(
            "You are CivicLens.",
            "Which complaint is most common?"
        )

        self.assertEqual(
            result,
            "The most common complaint is noise."
        )

        mock_post.assert_called_once()

    @patch.dict(os.environ, {}, clear=True)
    def test_missing_configuration(self):

        with self.assertRaises(ValueError):
            generate_response(
                "You are CivicLens.",
                "Show complaint statistics."
            )


if __name__ == "__main__":
    unittest.main()