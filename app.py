import customtkinter as ctk

from core.assistant import Assistant
from interface.chat_window import ChatWindow


def main():
    ctk.set_appearance_mode("dark")
    ctk.set_default_color_theme("blue")

    assistant = Assistant()

    app = ChatWindow(assistant)

    app.mainloop()


if __name__ == "__main__":
    main()