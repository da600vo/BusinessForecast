import customtkinter as ctk
from tkinter import ttk
import App.dashboard_utils as du
import App.ai_analisis as ai
import Graphic.training_window as tw
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from tkinter import filedialog
GREEN = "#217346"
GREEN = "#217346"
GREEN_DARK = "#185C37"
BACKGROUND = "#F3F3F3"
WHITE = "#FFFFFF"
TEXT = "#202020"
import threading

def create_dashboard_window(parent,best_model,columna_ventas,columna_fecha):
    chat_frame = None
    message_entry = None
    send_button = None
        
        
    ### DEFINICION DE FUNCIONES:
    def save_excel():

        path = filedialog.asksaveasfilename(
            title="Guardar forecast",
            defaultextension=".xlsx",
            filetypes=[
                ("Excel files","*.xlsx")
            ]
        )


        if path:
            du.export_excel(best_model,path)
    
    def save_csv():

        path = filedialog.asksaveasfilename(
            title="Guardar forecast",
            defaultextension=".csv",
            filetypes=[
                ("CSV files","*.csv")
            ]
        )

        if path:
            du.export_csv(best_model,path)
    
    def save_pdf():

        path = filedialog.asksaveasfilename(
            title="Guardar reporte PDF",
            defaultextension=".pdf",
            filetypes=[
                ("PDF files","*.pdf")
            ]
        )


        if path:
            du.export_pdf(best_model,path)
    
    def save_key():
        api_key = api_entry.get()
        ai.save_api_key(api_key)
    
    def detectar_cambio(*args):
        if api_var.get():
            analyze_button.configure(state="normal")
            
    def send_message(message,best_model):

        if message.strip() == "":
            return

        # Mostrar inmediatamente el mensaje del usuario
        add_user_message(message)


        # Deshabilitar botón mientras responde
        send_button.configure(
            state="disabled"
        )
        
        message_entry.delete(0,"end")


        def process_ai_response(message,best_model):

            forecast = best_model["forecast"]
            model = best_model["id"]

            prompt = f"""
            Eres un analista de negocios.

            El usuario tiene la siguiente pregunta:
            {message}

            Acerca del forecast:
            {forecast}

            Generado usando el modelo:
            {model}

            Limítate a una respuesta de 300 caracteres.
            No saludes ni te despidas.
            
            Si la pregunta del usuario contiene:
            
            Un saludo, tienes permitido saludar. 
            
            Un agradecimiento, responde cordialmente y despidete.
            
            unicamente una despedida, despidete sin analizar nada mas.
            """

            ai_message = add_ai_message("Analizando...")
            full_response = ""
            
            for chunk in ai.send_message(prompt):
                full_response+= chunk
                ai_frame.after(0,lambda text=full_response:ai_message.configure(text=text))

            # Volver al hilo principal
            ai_frame.after(
                0,
                lambda: finish_ai_response()
            )
    
        threading.Thread(
            target=lambda:process_ai_response(message,best_model),
            daemon=True
        ).start()
        
    def finish_ai_response():

        send_button.configure(
            state="normal"
        )
        
    def add_user_message(text):
        message = ctk.CTkLabel(
        chat_frame,
        text=text,
        justify="left",
        wraplength=320,
        anchor="w",
        corner_radius=10,
        padx=12,
        pady=8,
        fg_color="#D9EAD3",
        text_color=TEXT)
        
        message.pack(
            anchor="e",
            pady=8,
            padx=8
        )
        
    def add_ai_message(text):

        message = ctk.CTkLabel(
            chat_frame,
            text=text,
            justify="left",
            wraplength=320,
            anchor="w",
            corner_radius=10,
            padx=12,
            pady=8,
            fg_color="white",
            text_color=TEXT
        )

        message.pack(
            anchor="w",
            pady=8,
            padx=8
        )
        return message
    
    def jump_to_analisis():
        
        nonlocal chat_frame, message_entry, send_button
        save_key()
        for widget in ai_frame.winfo_children():
            widget.destroy()
        chat_frame, message_entry, send_button = create_chat_widgets(ai_frame,send_message,best_model)
        return chat_frame, message_entry, send_button
            
    def create_setup_widgets(ai_frame,jump_to_analisis,detectar_cambio):

        ai_title = ctk.CTkLabel(
            ai_frame,
            text="AI Business Analysis",
            font=("Segoe UI",18,"bold")
        )

        ai_title.pack(pady=(15,5))


        description = ctk.CTkLabel(
            ai_frame,
            text=(
                "Introduce una API Key de OpenAI para obtener\n"
                "un análisis inteligente del forecast,\n"
                "tendencias y recomendaciones."
            ),
            justify="center"
        )

        description.pack(pady=10)


        api_var = ctk.StringVar()


        api_entry = ctk.CTkEntry(
            ai_frame,
            width=350,
            placeholder_text="OpenAI API Key",
            textvariable=api_var
        )

        api_entry.pack(pady=10)

        api_var.trace_add(
            "write",
            detectar_cambio
        )


        analyze_button = ctk.CTkButton(
            ai_frame,
            text="Guardar API Key",
            command=jump_to_analisis
        )

        analyze_button.pack(pady=15)

        analyze_button.configure(
            state="disabled"
        )

        return api_entry, api_var, analyze_button
    
    def create_chat_widgets(ai_frame, send_message,best_model):

        # ----------------------------------------
        # Título
        # ----------------------------------------

        title = ctk.CTkLabel(
            ai_frame,
            text="Analista Inteligente",
            font=("Segoe UI",18,"bold")
        )

        title.grid(
            row=0,
            column=0,
            pady=(15,5)
        )


        subtitle = ctk.CTkLabel(
            ai_frame,
            text="Pregunta cualquier cosa sobre tu forecast.",
            text_color="gray"
        )

        subtitle.grid(
            row=1,
            column=0,
            pady=(0,10)
        )


        # ----------------------------------------
        # Historial
        # ----------------------------------------

        chat_frame = ctk.CTkScrollableFrame(
            ai_frame,
            fg_color="#F8F8F8",
            corner_radius=8
        )

        chat_frame.grid(
            row=2,
            column=0,
            sticky="nsew",
            padx=15,
            pady=(0,10)
        )


        welcome = ctk.CTkLabel(
            chat_frame,
            text=(
                "👋 Hola.\n\n"
                "Ya analicé el forecast de tu empresa. " 
                "Puedes preguntarme sobre:\n"
                "• Tendencias "
                "• Riesgos\n"
                "• Estacionalidad "
                "• Recomendaciones"
            ),
            justify="left",
            wraplength=320,
            anchor="w",
            fg_color="white",
            corner_radius=10,
            padx=12,
            pady=10
        )

        welcome.pack(
            anchor="w",
            padx=8,
            pady=8
        )


        # ----------------------------------------
        # Barra inferior
        # ----------------------------------------

        bottom_frame = ctk.CTkFrame(
            ai_frame,
            fg_color="transparent"
        )

        bottom_frame.grid(
            row=3,
            column=0,
            sticky="ew",
            padx=15,
            pady=(0,15)
        )

        bottom_frame.grid_columnconfigure(0, weight=1)


        message_entry = ctk.CTkEntry(
            bottom_frame,
            placeholder_text="Escribe tu pregunta..."
        )

        message_entry.grid(
            row=0,
            column=0,
            sticky="ew",
            padx=(0,10)
        )


        send_button = ctk.CTkButton(
            bottom_frame,
            text="Enviar",
            width=90,
            command=lambda:send_message(message_entry.get(),best_model)
        )

        send_button.grid(
            row=0,
            column=1
        )


        return chat_frame, message_entry, send_button
    
    
    def go_back():
        tw.create_training_window(parent,best_model["history"],"fecha","ventas")
        main_frame.destroy()
        
        
    # ------------------------------------------------
    # Frame principal
    # ------------------------------------------------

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



    # ------------------------------------------------
    # Título
    # ------------------------------------------------

    title = ctk.CTkLabel(
        main_frame,
        text="Business Forecast Dashboard",
        font=("Segoe UI", 28, "bold"),
        text_color=GREEN
    )

    title.pack(
        pady=(30,20)
    )  
    
    # ------------------------------------------------
    # Grid principal
    # ------------------------------------------------

    grid = ctk.CTkFrame(
        main_frame,
        fg_color="transparent"
    )

    grid.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=20
    )

    grid.grid_columnconfigure(0, weight=1)
    grid.grid_columnconfigure(1, weight=1)

    grid.grid_rowconfigure(0, weight=1)
    grid.grid_rowconfigure(1, weight=1)


    # ==================================================
    # 1 Forecast Table
    # ==================================================

    table_frame = ctk.CTkFrame(
        grid,
        fg_color=WHITE
    )

    table_frame.grid(
        row=0,
        column=0,
        padx=10,
        pady=10,
        sticky="nsew"
    )


    table_title = ctk.CTkLabel(
        table_frame,
        text="Forecast",
        font=("Segoe UI",18,"bold")
    )

    table_title.pack(
        pady=10
    )


    style = ttk.Style()

    style.theme_use("clam")

    style.configure(
        "Treeview",
        rowheight=28,
        font=("Segoe UI",11)
    )

    style.configure(
        "Treeview.Heading",
        font=("Segoe UI",11,"bold")
    )


    columns = ("Fecha", "Predicción")

    forecast_table = ttk.Treeview(
        table_frame,
        columns=columns,
        show="headings",
        height=15
    )


    forecast_table.heading(
        "Fecha",
        text="Fecha"
    )

    forecast_table.heading(
        "Predicción",
        text="Predicción"
    )


    forecast_table.column(
        "Fecha",
        width=150,
        anchor="center"
    )

    forecast_table.column(
        "Predicción",
        width=140,
        anchor="center"
    )


    scrollbar = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=forecast_table.yview
    )


    forecast_table.configure(
        yscrollcommand=scrollbar.set
    )


    forecast_table.pack(
        side="left",
        fill="both",
        expand=True,
        padx=(15,0),
        pady=(0,15)
    )


    scrollbar.pack(
        side="right",
        fill="y",
        padx=(0,15),
        pady=(0,15)
    )



    # ==================================================
    # 2 Gráfico
    # ==================================================

    graph_section = ctk.CTkFrame(
        grid,
        fg_color=WHITE,
        corner_radius=10
    )


    graph_section.grid(
        row=0,
        column=1,
        padx=10,
        pady=10,
        sticky="nsew"
    )


    graph_title = ctk.CTkLabel(
        graph_section,
        text="Histórico y predicción",
        font=("Segoe UI",16,"bold"),
        text_color=TEXT
    )


    graph_title.pack(
        pady=(15,10)
    )


    graph_canvas_frame = ctk.CTkFrame(
        graph_section,
        fg_color="transparent"
    )


    graph_canvas_frame.pack(
        fill="both",
        expand=True,
        padx=10,
        pady=(0,10)
    )



    # ==================================================
    # CONTENEDOR INFERIOR
    # ==================================================

    bottom_frame = ctk.CTkFrame(
        grid,
        fg_color="transparent"
    )


    bottom_frame.grid(
        row=1,
        column=0,
        columnspan=2,
        sticky="nsew"
    )


    bottom_frame.grid_columnconfigure(
        0,
        weight=1
    )

    bottom_frame.grid_columnconfigure(
        1,
        weight=3
    )

    bottom_frame.grid_rowconfigure(
        0,
        weight=1
    )



    # ==================================================
    # 3 Export
    # ==================================================

    export_frame = ctk.CTkFrame(
        bottom_frame,
        fg_color=WHITE
    )


    export_frame.grid(
        row=0,
        column=0,
        padx=7,
        pady=10,
        sticky="nsew"
    )


    export_title = ctk.CTkLabel(
        export_frame,
        text="Export Results",
        font=("Segoe UI",18,"bold")
    )


    export_title.pack(
        pady=15
    )


    excel_button = ctk.CTkButton(
        export_frame,
        text="Export to Excel",
        command=save_excel
    )

    excel_button.pack(
        pady=8
    )


    pdf_button = ctk.CTkButton(
        export_frame,
        text="Export to PDF",
        command=save_pdf
    )

    pdf_button.pack(
        pady=8
    )


    csv_button = ctk.CTkButton(
        export_frame,
        text="Export to CSV",
        command=save_csv
    )

    csv_button.pack(
        pady=8
    )



    # ==================================================
    # 4 AI Analysis
    # ==================================================

    ai_frame = ctk.CTkFrame(
        bottom_frame,
        fg_color=WHITE
    )


    ai_frame.grid(
        row=0,
        column=1,
        padx=10,
        pady=10,
        sticky="nsew"
    )


    ai_frame.grid_rowconfigure(
        2,
        weight=1
    )

    ai_frame.grid_columnconfigure(
        0,
        weight=1
    )


    if ai.find_api_key():
        chat_frame, message_entry, send_button = create_chat_widgets(ai_frame,send_message,best_model)
    else:
        api_entry, api_var, analyze_button = create_setup_widgets(ai_frame,jump_to_analisis,detectar_cambio)
    
    #LLAMADOS A GENERAR DASHBOARD:
    du.update_forecast_table(forecast_table,best_model)
    du.update_graph(best_model, graph_canvas_frame)
    
    

    return {
        "frame": main_frame,
        "forecast_table":forecast_table,
        "chart": graph_canvas_frame,
        "excel": excel_button,
        "pdf": pdf_button,
        "csv": csv_button
    }