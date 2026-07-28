from plugins.registry import PluginRegistry

from plugins.calculator.plugin import CalculatorPlugin
from plugins.notes.plugin import NotesPlugin
from plugins.time.plugin import TimePlugin
from plugins.chat.plugin import ChatPlugin
from plugins.profile_info.plugin import ProfileInfoPlugin



class PluginLoader:


    def load(self, llm_client=None, memory_manager=None, history_manager=None, prompt_builder=None):

        registry = PluginRegistry()


        plugins = [

            CalculatorPlugin(),

            NotesPlugin(),

            TimePlugin(),

            ProfileInfoPlugin(memory_manager),

            ChatPlugin(llm_client, memory_manager, history_manager, prompt_builder)

        ]


        for plugin in plugins:

            registry.register(
                plugin
            )


        return registry