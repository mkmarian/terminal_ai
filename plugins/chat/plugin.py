from core.logger import Logger


class ChatPlugin:

    name = "chat"

    description = "Conversatie libera cu utilizatorul"

    def __init__(self, llm_client, memory_manager=None, history_manager=None, prompt_builder=None):
        self.llm_client = llm_client
        self.memory_manager = memory_manager
        self.history_manager = history_manager
        self.prompt_builder = prompt_builder
        self.logger = Logger()

    def run(self, data):

        if self.prompt_builder and self.memory_manager and self.history_manager:
            prompt = self.prompt_builder.build_prompt(
                data,
                self.memory_manager.get_all(),
                self.history_manager.get_history()
            )
        else:
            prompt = (
                "Esti Daria, un asistent AI personal prietenos. "
                "Raspunde natural, concis si in limba romana la mesajul urmator:\n\n"
                f"{data}"
            )

        try:
            return self.llm_client.generate(prompt)

        except Exception as e:
            self.logger.log(f"ChatPlugin: eroare la generare: {e}")
            return "Nu am putut genera un raspuns momentan. Verifica daca Ollama ruleaza."
