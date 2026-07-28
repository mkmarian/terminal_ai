import re


class InformationExtractor:
    def __init__(self):
        pass

    def extract_information(self, user_input):
        information = {}

        text = user_input.lower()

        # Detectare email
        emails = re.findall(
            r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            user_input
        )

        if emails:
            information["email"] = emails[0]

        # Detectare vârstă
        age = re.search(r'\bam\s+(\d{1,3})\s*(?:de\s+)?ani\b', text)

        if age:
            information["age"] = int(age.group(1))

        # Detectare an de nastere (ex: "sunt nascut in 1998", "m-am născut în 1998")
        birth_year = re.search(
            r'n[ăa]scut[ăa]?\s*(?:în|in)?\s*(?:anul\s+)?(\d{4})\b',
            text
        )

        if birth_year:
            information["birth_year"] = int(birth_year.group(1))

        # Detectare nume (doar din formule explicite de prezentare, nu din "sunt ...",
        # care e prea ambiguu si prinde orice cuvant, ex: "sunt nascut", "sunt obosit")
        name = re.search(
            r'(?:ma numesc|mă numesc|ma cheama|mă cheamă|numele meu este)\s+'
            r'([A-ZĂÂÎȘȚ][a-zăâîșț]+)',
            user_input
        )

        if name:
            information["name"] = name.group(1)

        return information