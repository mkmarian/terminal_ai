import json

from core.logger import Logger


class MemoryAnalyzer:

    def __init__(self, llm_client):
        self.llm_client = llm_client
        self.logger = Logger()


    def analyze(self, history):

        if len(history) < 10:
            return None


        text = ""

        for message in history[-20:]:

            text += (
                f"{message['sender']}: "
                f"{message['message']}\n"
            )


        prompt = f"""
Analizează conversația de mai jos.

Extrage doar informații importante despre utilizator.

Returnează DOAR JSON:

{{
    "facts": [],
    "preferences": [],
    "important": []
}}


Conversație:

{text}
"""


        response = self.llm_client.generate(prompt)


        try:
            return json.loads(response)

        except json.JSONDecodeError as e:
            self.logger.log(f"MemoryAnalyzer: raspuns JSON invalid: {e}")
            return None