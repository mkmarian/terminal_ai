from datetime import datetime


class Logger:

    def log(self, message):

        time = datetime.now().strftime(
            "%Y-%m-%d %H:%M:%S"
        )

        with open(
            "daria.log",
            "a",
            encoding="utf-8"
        ) as file:

            file.write(
                f"[{time}] {message}\n"
            )