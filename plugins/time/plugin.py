from datetime import datetime


class TimePlugin:

    name = "time"

    description = "Returneaza ora curenta"


    def run(self, data):

        return (
            "Ora curenta este "
            + datetime.now().strftime("%H:%M")
        )