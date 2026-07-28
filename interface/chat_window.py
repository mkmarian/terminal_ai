import customtkinter as ctk
import threading
from tkinter import filedialog

from vision.vision_manager import VisionManager


class ChatWindow(ctk.CTk):

    def __init__(self, assistant):

        super().__init__()

        self.assistant = assistant
        self.vision = VisionManager()

        self.title("Daria AI Assistant")
        self.geometry("900x700")


        self.chat_area = ctk.CTkScrollableFrame(
            self,
            width=850,
            height=600
        )

        self.chat_area.pack(
            padx=20,
            pady=20,
            fill="both",
            expand=True
        )


        self.bottom_frame = ctk.CTkFrame(
            self
        )

        self.bottom_frame.pack(
            fill="x",
            padx=20,
            pady=10
        )


        self.entry = ctk.CTkEntry(
            self.bottom_frame,
            placeholder_text="Scrie un mesaj...",
            height=40
        )

        self.entry.pack(
            side="left",
            fill="x",
            expand=True,
            padx=10
        )


        self.entry.bind(
            "<Return>",
            lambda event: self.send_message()
        )


        self.send_button = ctk.CTkButton(
            self.bottom_frame,
            text="Trimite",
            command=self.send_message
        )

        self.send_button.pack(
            side="right",
            padx=5
        )


        self.image_button = ctk.CTkButton(
            self.bottom_frame,
            text="Imagine",
            command=self.select_image
        )

        self.image_button.pack(
            side="right",
            padx=5
        )


        self.add_message(
            "Daria",
            "Salut! Sunt Daria."
        )



    def add_message(
            self,
            sender,
            message
    ):

        is_user = sender == "Tu"

        row = ctk.CTkFrame(
            self.chat_area,
            fg_color="transparent"
        )

        row.pack(
            fill="x",
            padx=5,
            pady=6
        )

        bubble = ctk.CTkFrame(
            row,
            corner_radius=16,
            fg_color="#2563eb" if is_user else "#3a3a3a"
        )

        bubble.pack(
            anchor="e" if is_user else "w",
            padx=10
        )

        name_label = ctk.CTkLabel(
            bubble,
            text=sender,
            font=ctk.CTkFont(size=11, weight="bold"),
            text_color="#dbeafe" if is_user else "#a3a3a3"
        )

        name_label.pack(
            anchor="w",
            padx=14,
            pady=(8, 0)
        )

        message_label = ctk.CTkLabel(
            bubble,
            text=message,
            font=ctk.CTkFont(size=13),
            text_color="white",
            wraplength=520,
            justify="left"
        )

        message_label.pack(
            anchor="w",
            padx=14,
            pady=(2, 10)
        )

        self.after(
            100,
            self.scroll_down
        )




    def scroll_down(self):

        try:
            self.chat_area._parent_canvas.yview_moveto(
                1.0
            )

        except:
            pass



    def send_message(self):

        message = self.entry.get().strip()


        if not message:
            return


        self.entry.delete(
            0,
            "end"
        )


        self.add_message(
            "Tu",
            message
        )


        threading.Thread(
            target=self.get_response,
            args=(message,),
            daemon=True
        ).start()



    def get_response(
            self,
            message
    ):

        response = self.assistant.get_response(
            message
        )


        self.after(
            0,
            lambda:
            self.add_message(
                "Daria",
                response
            )
        )



    def select_image(self):

        path = filedialog.askopenfilename(
            filetypes=[
                (
                    "Images",
                    "*.png *.jpg *.jpeg"
                )
            ]
        )


        if not path:
            return


        self.add_message(
            "Tu",
            "Am încărcat o imagine."
        )


        threading.Thread(
            target=self.analyze_image,
            args=(path,),
            daemon=True
        ).start()



    def analyze_image(
            self,
            path
    ):

        result = self.vision.analyze_image(
            path
        )


        message = (
            f"{result['analysis']}\n\n"
            f"Text detectat:\n"
            f"{result['text']}"
        )


        self.after(
            0,
            lambda:
            self.add_message(
                "Daria",
                message
            )
        )