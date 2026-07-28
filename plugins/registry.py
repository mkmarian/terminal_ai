class PluginRegistry:


    def __init__(self):

        self.plugins = {}



    def register(self, plugin):

        self.plugins[
            plugin.name
        ] = plugin



    def execute(
            self,
            name,
            data
    ):

        plugin = self.plugins.get(
            name
        )


        if not plugin:

            return "Plugin necunoscut."


        return plugin.run(
            data
        )



    def get_plugins(self):

        return {
            name: plugin.description
            for name, plugin in self.plugins.items()
        }