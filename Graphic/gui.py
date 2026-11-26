import customtkinter as ctk
import Graphic.load_data_window as ldw
import Graphic.training_window as tw
import sys
import os


def resource_path(relative_path):
    try:base_path = sys._MEIPASS
    
    except AttributeError:
        base_path = os.path.abspath(".")
        
    return os.path.join(base_path,relative_path)



def start_app():

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("green")


    app = ctk.CTk()

    app.title(
        "Business Forecast AI"
    )

    app.geometry(
        "1200x750"
    )
    
    app.iconbitmap(resource_path("Assets/final-icon.ico"))


    ldw.create_load_data_window(app)


    app.mainloop()