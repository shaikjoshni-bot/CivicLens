import unittest
from unittest.mock import patch

from src.llm.assistant import answer_question


class TestCivicLensAssistant(unittest.TestCase):

    @patch("src.llm.assistant.generate_response")
    def test_complete_workflow(self, mock_generate):

        mock_generate.return_value = (
            "Noise - Residential is the top complaint."
        )

        database_results = {
            "total_requests": 10000,
            "top_complaint": "Noise - Residential"
        }

        question = "Which complaint is most common?"

        result = answer_question(question, database_results)

        self.assertEqual(
            result,
            "Noise - Residential is the top complaint."
        )

        mock_generate.assert_called_once()

    @patch("src.llm.assistant.generate_response")
    def test_ai_unavailable(self, mock_generate):

        mock_generate.side_effect = ValueError(
            "LLM configuration is incomplete."
        )

        result = answer_question(
            "Show complaint details.",
            {"total_requests": 100}
        )

        self.assertIn("currently unavailable", result)


if __name__ == "__main__":
    unittest.main()