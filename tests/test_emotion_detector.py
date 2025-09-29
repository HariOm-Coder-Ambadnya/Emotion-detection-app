import unittest
from emotion_detector import emotion_predictor

class TestEmotionPredictor(unittest.TestCase):

    def test_blank_input(self):
        result = emotion_predictor("")
        self.assertEqual(result["status"], 400)

    def test_valid_input(self):
        text = "I am so happy today!"
        result = emotion_predictor(text)
        self.assertEqual(result["status"], 200)
        self.assertIn("predicted_emotion", result)
        self.assertEqual(result["input_text"], text)

if __name__ == "__main__":
    unittest.main()
