import re

from core.logger import Logger


class Planner:
    """
    Decide ce actiune trebuie executata pentru un mesaj al utilizatorului.

    Ruteaza pe baza de reguli simple (rapid, deterministic, fara apel LLM)
    pentru comenzile clare (calculator, notite, ora), iar orice altceva
    este trimis catre "chat" pentru un raspuns conversational generat de LLM.
    Se evita astfel un apel LLM suplimentar doar pentru clasificare.
    """

    CALCULATOR_PATTERN = re.compile(
        r"[\d.]+\s*[\+\-\*/%]\s*[\d.\s\+\-\*/%()]*[\d.]"
    )

    NOTES_KEYWORDS = (
        "noteaza", "notează", "notez",
        "salveaza nota", "salvează nota",
        "adauga nota", "adaugă notă",
        "scrie o nota", "scrie o notă",
    )

    TIME_KEYWORDS = (
        "ce ora e", "ce oră e", "cat e ceasul", "cât e ceasul",
        "ora curenta", "ora curentă", "cate ore sunt", "câte ore sunt",
    )

    PROFILE_KEYWORDS = (
        "cati ani am", "câți ani am", "cate ani am",
        "ce varsta am", "ce vârstă am", "cat am eu ani",
        "in ce an sunt nascut", "în ce an sunt născut",
        "in ce an m-am nascut", "în ce an m-am născut",
        "in ce an am fost nascut", "în ce an am fost născut",
    )

    def __init__(self, llm_client=None):

        self.llm = llm_client

        self.logger = Logger()

    def create_plan(self, user_input):

        text = user_input.strip().lower()

        calc_match = self.CALCULATOR_PATTERN.search(user_input)

        if calc_match:
            return self._plan("calculator", calc_match.group().strip())

        note_keyword = next(
            (keyword for keyword in self.NOTES_KEYWORDS if keyword in text),
            None
        )

        if note_keyword:
            return self._plan("notes", self._strip_keyword(user_input, note_keyword))

        if any(keyword in text for keyword in self.TIME_KEYWORDS):
            return self._plan("time", user_input)

        if any(keyword in text for keyword in self.PROFILE_KEYWORDS):
            return self._plan("profile_info", user_input)

        return self._plan("chat", user_input)

    def _plan(self, action, data):

        return {
            "steps": [
                {
                    "action": action,
                    "data": data
                }
            ]
        }

    def _strip_keyword(self, text, keyword):

        lowered = text.lower()

        idx = lowered.find(keyword)

        if idx == -1:
            return text

        remainder = text[idx + len(keyword):].strip(" :,-")

        return remainder or text
