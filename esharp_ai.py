import random

class ESharpAI:
    def __init__(self):
        self.knowledge = {
            "hello": "Greetings! I am the E# AI.",
            "status": "All systems operational.",
            "purpose": "To make E# the most powerful language."
        }

    def predict(self, input_text):
        input_text = input_text.lower()
        for key in self.knowledge:
            if key in input_text:
                return self.knowledge[key]
        return "I am learning more every day. Try asking about 'hello' or 'purpose'."

    def generate_random_data(self, n=10):
        return [random.uniform(0, 100) for _ in range(n)]

ai = ESharpAI()
