from datetime import datetime


class ProfileInfoPlugin:
    """
    Raspunde la intrebari despre varsta/anul nasterii calculand direct din
    memorie (Python), fara sa lase LLM-ul sa "ghiceasca" aritmetica -
    modelele mici gresesc frecvent astfel de calcule.
    """

    name = "profile_info"

    description = "Raspunde la intrebari despre varsta sau anul nasterii"

    def __init__(self, memory_manager=None):
        self.memory_manager = memory_manager

    def run(self, data):

        if not self.memory_manager:
            return "Nu am acces la datele tale momentan."

        profile = self.memory_manager.get_all().get("profile", {})

        birth_year = profile.get("birth_year")

        text = (data or "").lower()

        asks_birth_year = "an" in text and ("nascut" in text or "născut" in text)

        if asks_birth_year:
            if birth_year:
                return f"Te-ai nascut in anul {birth_year}."
            return "Nu stiu inca in ce an te-ai nascut. Poti sa-mi spui?"

        if birth_year:
            age = datetime.now().year - birth_year
            return f"Ai {age} de ani."

        age = profile.get("age")

        if age:
            return f"Ai {age} de ani, dupa ultima informatie pe care mi-ai dat-o."

        return "Nu stiu inca varsta ta. Poti sa-mi spui cati ani ai?"
