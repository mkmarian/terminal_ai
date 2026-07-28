from core.config import Config
from core.logger import Logger

from core.planner import Planner
from core.executor import Executor

from memory.history import HistoryManager
from memory.memory_manager import MemoryManager
from memory.memory_analyzer import MemoryAnalyzer

from core.information_extractor import InformationExtractor

from ai.prompt_builder import PromptBuilder
from ai.response_generator import ResponseGenerator

from plugins.loader import PluginLoader



class Assistant:


    def __init__(self):

        self.name = Config.ASSISTANT_NAME


        self.logger = Logger()


        self.history = HistoryManager()

        self.memory = MemoryManager()


        self.extractor = InformationExtractor()


        self.prompt_builder = PromptBuilder()


        self.response_generator = ResponseGenerator()


        self.memory_analyzer = MemoryAnalyzer(
            self.response_generator.llm_client
        )


        self.plugins = PluginLoader().load(
            self.response_generator.llm_client,
            self.memory,
            self.history,
            self.prompt_builder
        )



        self.planner = Planner(
            self.response_generator.llm_client
        )



        self.executor = Executor(
            self.plugins
        )



    def get_response(
            self,
            user_input
    ):


        self.history.add_message(
            "user",
            user_input
        )


        extracted = self.extractor.extract_information(user_input)

        for key, value in extracted.items():
            self.memory.set("profile", key, value)


        plan = self.planner.create_plan(
            user_input
        )


        results = self.executor.execute_plan(
            plan
        )


        response = "\n".join(
            results
        )


        self.history.add_message(
            self.name,
            response
        )


        self._update_memory_from_history()


        return response


    def _update_memory_from_history(self):

        history = self.history.get_history()

        if len(history) % 10 != 0:
            return

        analysis = self.memory_analyzer.analyze(history)

        if not analysis:
            return

        for fact in analysis.get("facts", []):
            self.memory.add_to_list("facts", "items", fact)

        for preference in analysis.get("preferences", []):
            self.memory.add_to_list("preferences", "items", preference)

        for important in analysis.get("important", []):
            self.memory.add_to_list("facts", "important", important)