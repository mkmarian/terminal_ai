import requests

from core.config import Config
from core.logger import Logger


class LLMClient:
    def __init__(self):
        self.url = Config.OLLAMA_URL
        self.model = Config.MODEL
        self.timeout = Config.OLLAMA_TIMEOUT
        self.temperature = Config.OLLAMA_TEMPERATURE
        self.logger = Logger()

    def generate(self, prompt):
        data = {
            "model": self.model,
            "prompt": prompt,
            "stream": False,
            "options": {
                "temperature": self.temperature
            }
        }

        try:
            response = requests.post(self.url, json=data, timeout=self.timeout)
            response.raise_for_status()

        except requests.exceptions.ConnectionError as e:
            self.logger.log(f"LLMClient: nu ma pot conecta la Ollama: {e}")
            raise ConnectionError("Nu ma pot conecta la Ollama. Verifica daca serverul ruleaza.") from e

        except requests.exceptions.Timeout as e:
            self.logger.log(f"LLMClient: timeout la generare: {e}")
            raise TimeoutError("Modelul AI a raspuns prea incet.") from e

        except requests.exceptions.RequestException as e:
            self.logger.log(f"LLMClient: eroare la request: {e}")
            raise RuntimeError(f"Eroare la comunicarea cu modelul AI: {e}") from e

        try:
            result = response.json()
            return result["response"]

        except (ValueError, KeyError) as e:
            self.logger.log(f"LLMClient: raspuns invalid de la Ollama: {e}")
            raise RuntimeError("Raspuns invalid de la modelul AI.") from e