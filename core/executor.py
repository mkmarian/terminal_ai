class Executor:


    def __init__(
            self,
            plugin_registry
    ):

        self.plugins = plugin_registry



    def execute_plan(
            self,
            plan
    ):

        results = []


        for step in plan.get("steps", []):

            action = step.get(
                "action"
            )

            data = step.get(
                "data"
            )


            result = self.plugins.execute(
                action,
                data
            )


            results.append(
                result
            )


        return results