from ai.llm_client import LLMClient


class ResponseGenerator:
    def __init__(self):
        self.llm_client = LLMClient()

    def generate_response(self, prompt):
        response = self.llm_client.generate(prompt)

        return response