import customtkinter as ctk
from tkinter import ttk
import App.pipeline as pipeline
import Graphic.dashboard_window as dw
import Graphic.load_data_window as ldw
import threading
from CTkToolTip import CTkToolTip


# -----------------------------
# Colores estilo Excel
# -----------------------------

GREEN = "#217346"
GREEN_DARK = "#185C37"

BACKGROUND = "#F3F3F3"
WHITE = "#FFFFFF"

TEXT = "#202020"
SECONDARY = "#606060"



# -----------------------------
# Crear ventana entrenamiento
# -----------------------------

def create_training_window(parent,df,columna_fecha,columna_ventas):
    best_model = None

    # -----------------------------
    # Funciones internas
    # -----------------------------
    def start_training():
        model_header.pack_forget()
        model_label.pack_forget()
        result_button.pack_forget()

        status_label.configure(
            text="Entrenando modelo..."
        )
        progress.pack(pady=20) 
        progress.set(0)


        training_thread = threading.Thread(
            target=run_pipeline
        )


        training_thread.start()


    def go_back():
        main_frame.destroy()
        ldw.create_load_data_window(parent)

    def finish_training():

        progress.stop()

        progress.pack_forget()



        result_button.pack(
            pady=20
        )
        
    def detectar_cambio(*args):
        if periods_var.get():
            start_button.configure(state="normal")

    def run_pipeline():
        nonlocal best_model
        periods = periods_entry.get()
        frequency_equivalence = {"Diario":"D","Semanal":"W","Mensual":"MS"}
        frequency = frequency_equivalence[frequency_combo.get()]
        for event in pipeline.start_pipeline(df,periods,frequency,columna_fecha,columna_ventas):
            progress.set(event["progress"]/100)
            if event["type"] == "status":
                status_label.configure(text=event["message"])
            if event["type"] == "result":
                status_label.configure(text=event["message"])
                best_model = event["best_model"]
                model_header.pack(pady=(20, 5))
                model_label.pack(pady=(0, 20))
                result_button.pack()
                model_label.configure(text=f"{best_model['id'].upper()} (Error MAPE: {best_model['evaluation']['mape']:.2f}%)")
                history = event["history"]
                results = event["results"]
    
    def jump_to_dashboard():
        main_frame.pack_forget()
        dw.create_dashboard_window(parent,best_model,columna_ventas,columna_fecha)
        
        
        
    # -----------------------------
    # Frame principal
    # -----------------------------

    main_frame = ctk.CTkFrame(
        parent,
        fg_color=BACKGROUND
    )

    main_frame.pack(
        fill="both",
        expand=True
    )
    
    #---------------------------------
    #Botón volver
    #----------------------------------
    
    top_bar = ctk.CTkFrame(
    main_frame,
    fg_color="transparent"
    )

    top_bar.pack(
        fill="x",
        padx=20,
        pady=(5,0)
    )

    back_button = ctk.CTkButton(
        top_bar,
        text="← Volver",
        width=90,
        command=go_back,
        fg_color = GREEN,
        hover_color=GREEN_DARK
    )

    back_button.pack(
        side="left"
    )


    # -----------------------------
    # Título
    # -----------------------------

    title = ctk.CTkLabel(
        main_frame,
        text="Business Forecast AI",
        font=("Segoe UI",28,"bold"),
        text_color=GREEN
    )

    title.pack(
        pady=(40,5)
    )


    subtitle = ctk.CTkLabel(
        main_frame,
        text="Configuración y entrenamiento del modelo",
        font=("Segoe UI",14),
        text_color=SECONDARY
    )

    subtitle.pack(
        pady=(0,40)
    )



    # -----------------------------
    # Panel central
    # -----------------------------

    content = ctk.CTkFrame(
        main_frame,
        fg_color=WHITE,
        corner_radius=12
    )


    content.pack(
        padx=120,
        pady=20,
        fill="both",
        expand=True
    )



    # -----------------------------
    # Configuración forecast
    # -----------------------------


    config_title = ctk.CTkLabel(
        content,
        text="Configuración del forecast",
        font=("Segoe UI",16,"bold"),
        text_color=TEXT
    )


    config_title.pack(
        pady=(40,20)
    )



    # Periodos


    periods_frame = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    periods_frame.pack(
        pady=10
    )


    periods_label = ctk.CTkLabel(
        periods_frame,
        text="horizonte de prediccion:",
        text_color=TEXT
    )

    periods_label.grid(
        row=0,
        column=0,
        padx=15
    )

    periods_var = ctk.StringVar()
    periods_entry = ctk.CTkEntry(
        periods_frame,
        width=150,
        placeholder_text="Ej: 30",
        textvariable=periods_var
    )
    periods_var.trace_add("write", detectar_cambio)

    periods_entry.grid(
        row=0,
        column=1,
        padx=15
    )

    periods_info = ctk.CTkLabel(
        periods_frame,
        text="ⓘ",
        text_color=GREEN,
        cursor="hand2"
    )

    periods_info.grid(
        row=0,
        column=1,
        sticky="w"
    )

    CTkToolTip(
        periods_info,
        message=(
            "Cantidad de períodos futuros que serán pronosticados.\n\n"
            
            "Ejemplos:\n"
            "• Diario → 30 días\n"
            "• Semanal → 12 semanas\n"
            "• Mensual → 6 meses"
        )
    )   


    # Frecuencia


    frequency_frame = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    frequency_frame.pack(
        pady=10
    )


    frequency_label = ctk.CTkLabel(
        frequency_frame,
        text="Frecuencia:",
        text_color=TEXT
    )

    frequency_label.grid(
        row=0,
        column=0,
        padx=15
    )
    
    frequency_info = ctk.CTkLabel(
    frequency_frame,
    text="ⓘ",
    text_color=GREEN,
    cursor="hand2"
    )

    frequency_info.grid(
        row=0,
        column=1,
        sticky="w"
    )

    CTkToolTip(
        frequency_info,
        message=(
            "Indica cada cuánto tiempo deseas obtener una predicción\n"
            "Esta frequencia debe ser igual a la de tus registros.\n"
            
            "• Diario: Ventas diarias\n"
            "• Semanal: Ventas semanales\n"
            "• Mensual: ventas mensuales"
        )
    )


    frequency_combo = ctk.CTkComboBox(
        frequency_frame,
        width=150,
        values=[
            "Diario",
            "Semanal",
            "Mensual"
        ]
    )

    frequency_combo.set(
        "Diario"
    )


    frequency_combo.grid(
        row=0,
        column=1,
        padx=15
    )



    # -----------------------------
    # Botón iniciar
    # -----------------------------


    start_button = ctk.CTkButton(
        content,
        text="Iniciar entrenamiento",
        width=220,
        height=40,
        fg_color=GREEN,
        hover_color=GREEN_DARK,
        command=start_training
    )


    start_button.pack(
        pady=35
    )
    start_button.configure(state="disabled")



    # -----------------------------
    # Estado
    # -----------------------------


    status_label = ctk.CTkLabel(
        content,
        text="Esperando configuración...",
        font=("Segoe UI",16),
        text_color=TEXT
    )


    status_label.pack(
        pady=20
    )



    # -----------------------------
    # Barra progreso
    # -----------------------------


    progress = ctk.CTkProgressBar(
        content,
        width=450,
        height=20,
        progress_color=GREEN
    )


    progress.configure(
        mode="determinate"
    )
    progress.set(0)



    # -----------------------------
    # Información
    # -----------------------------


    info_label = ctk.CTkLabel(
        content,
        text="",
        font=("Segoe UI",12),
        text_color=SECONDARY
    )


    info_label.pack(
        pady=10
    )


    #----------------------------------
    #Mejor modelo:
    #--------------------------------
    # -----------------------------
    # Modelo seleccionado
    # -----------------------------

    model_header = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    model_title = ctk.CTkLabel(
        model_header,
        text="Modelo seleccionado:",
        font=("Segoe UI",16,"bold"),
        text_color=TEXT
    )

    model_title.pack(side="left")


    model_info = ctk.CTkLabel(
        model_header,
        text="ⓘ",
        text_color=GREEN,
        cursor="hand2"
    )

    model_info.pack(
        side="left",
        padx=(6,0)
    )

    CTkToolTip(
        model_info,
        message="Modelo con el menor error MAPE obtenido durante el entrenamiento.\n El indice MAPE indica el porcentaje promedio de erroes que puede cometer el modelo de predicción"
    )


    model_label = ctk.CTkLabel(
        content,
        text="Esperando entrenamiento...",
        font=("Segoe UI",15),
        text_color=GREEN
    )
    
    
    
    
    # -----------------------------
    # Botón resultados
    # -----------------------------


    result_button = ctk.CTkButton(
        content,
        text="Ver resultados",
        width=220,
        height=40,
        fg_color=GREEN,
        hover_color=GREEN_DARK,
        command = jump_to_dashboard
    )


    return {

        "frame": main_frame,

        "status": status_label,

        "progress": progress,

        "periods": periods_entry,

        "frequency": frequency_combo,

        "start_button": start_button,

        "result_button": result_button,

        "back_button": back_button
    }