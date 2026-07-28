class PromptBuilder:

    def __init__(self):

        self.name = "Daria"

    def _format_memory(self, memory):

        lines = []

        for category, values in (memory or {}).items():

            if not values or not isinstance(values, dict):
                continue

            for key, value in values.items():

                if not value:
                    continue

                if isinstance(value, list):
                    string_items = [
                        str(item) for item in value
                        if isinstance(item, (str, int, float))
                    ]

                    value = ", ".join(string_items[:5])

                    if not value:
                        continue

                elif isinstance(value, dict):
                    continue

                lines.append(f"- {key}: {value}")

        return "\n".join(lines) if lines else "Nu am inca informatii despre utilizator."

    def _format_history(self, history):

        recent = [
            message for message in history[-6:]
            if message.get("message")
        ]

        if not recent:
            return "(nu exista conversatie anterioara)"

        return "\n".join(
            f"{message['sender']}: {message['message']}"
            for message in recent
        )

    def build_prompt(
            self,
            user_input,
            memory,
            history
    ):

        memory_text = self._format_memory(memory)
        history_text = self._format_history(history)

        prompt = f"""Esti {self.name}, un asistent AI personal prietenos. Raspunzi natural, concis si in limba romana.

Ce stii despre utilizator (foloseste doar daca e relevant, nu repeta totul):
{memory_text}

Conversatia recenta:
{history_text}

Mesajul nou al utilizatorului:
{user_input}

Raspunde direct la acest mesaj, natural si la obiect. Nu inventa informatii care nu apar mai sus si nu mentiona ca ai o "memorie" sau un "profil"."""

        return prompt
