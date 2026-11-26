import customtkinter as ctk
from App import file_ingest
from tkinter import ttk
from tkinter import filedialog
from Data.column_keywords import date_keywords,sales_keywords
import Graphic.training_window as tw
import App.pipeline as pipeline


# -----------------------------
# Colores estilo Excel
# -----------------------------

GREEN = "#217346"
GREEN_DARK = "#185C37"

BACKGROUND = "#F3F3F3"
WHITE = "#FFFFFF"

TEXT = "#202020"
SECONDARY = "#606060"

BORDER = "#D0D0D0"


# -----------------------------
# Función principal
# -----------------------------

def create_load_data_window(parent):
    df = None
    #FUNCIONES AUXILIARES
    
    def select_file():
        nonlocal df
        path = filedialog.askopenfilename(

            title="Selecciona el historial de ventas",

            filetypes=[

                ("Archivos Excel", "*.xlsx *.xls"),

                ("Archivos CSV", "*.csv")

            ]
        )
        if not path:
            return 
        continue_button.configure(state="normal")
        file_label.configure(text = path)
        df = file_ingest.load_data(path)
        update_preview(tree,df)
        columns = list(df.columns)
        date_combo.configure(values= columns)
        sales_combo.configure(values=columns)
        date_guess = detect_columns(columns,date_keywords)
        if date_guess:
            date_combo.set(date_guess)
        sales_guess = detect_columns(columns,sales_keywords)
        if sales_guess:
            sales_combo.set(sales_guess)
        
    def update_preview(tree, df):

        # Eliminar filas anteriores
        for item in tree.get_children():
            tree.delete(item)

        # Definir columnas
        columns = list(df.columns)

        tree["columns"] = columns

        # Ocultar la primera columna vacía
        tree["show"] = "headings"

        # Crear encabezados
        for column in columns:

            tree.heading(
                column,
                text=column
            )
            
            max_length = max(

                len(str(column)),

                df[column].astype(str).str.len().max())

            tree.column(
                column,
                width=min(max(100,max_length*8),350),
                anchor="center"
            )

        # Insertar solo las primeras filas
        for _, row in df.head(20).iterrows():

            tree.insert(
                "",
                "end",
                values=list(row)
            )
    
    def detect_columns(columns,keywords):
        for column in columns:
            for keyword in keywords:
                print(f"comparando: {keyword} con {column.lower()}")
                if keyword in column.lower().replace("-"," ") or keyword in column.lower().replace("_"," "):
                    print(f"MATCH:{column}")
                    return column
        return None
    
    def jump_to_training(df):
        main_frame.pack_forget()
        columna_fecha = date_combo.get()
        columna_ventas = sales_combo.get()
        tw.create_training_window(parent,df,columna_fecha,columna_ventas)

    # Frame principal
    main_frame = ctk.CTkFrame(
        parent,
        fg_color=BACKGROUND
    )

    main_frame.pack(
        fill="both",
        expand=True
    )


    # -----------------------------
    # Título
    # -----------------------------

    title = ctk.CTkLabel(
        main_frame,
        text="Business Forecast AI",
        font=("Segoe UI", 28, "bold"),
        text_color=GREEN
    )

    title.pack(
        pady=(25, 5)
    )


    subtitle = ctk.CTkLabel(
        main_frame,
        text="Carga tu historial de ventas para generar un forecast",
        font=("Segoe UI", 14),
        text_color=SECONDARY
    )

    subtitle.pack(
        pady=(0, 20)
    )


    # -----------------------------
    # Panel principal
    # -----------------------------

    content = ctk.CTkFrame(
        main_frame,
        fg_color=WHITE,
        corner_radius=12
    )

    content.pack(
        padx=40,
        pady=10,
        fill="both",
        expand=True
    )


    # -----------------------------
    # Sección archivo
    # -----------------------------

    file_title = ctk.CTkLabel(
        content,
        text="Archivo de ventas",
        font=("Segoe UI", 15, "bold"),
        text_color=TEXT
    )

    file_title.pack(
        anchor="w",
        padx=25,
        pady=(20, 5)
    )


    file_frame = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    file_frame.pack(
        fill="x",
        padx=25
    )


    select_button = ctk.CTkButton(
        file_frame,
        text="Seleccionar archivo",
        width=180,
        fg_color=GREEN,
        command = select_file,
        hover_color=GREEN_DARK
    )

    select_button.pack(
        side="left"
    )


    file_label = ctk.CTkLabel(
        file_frame,
        text="Ningún archivo seleccionado",
        text_color=SECONDARY
    )

    file_label.pack(
        side="left",
        padx=20
    )


    # -----------------------------
    # Separador
    # -----------------------------

    separator = ttk.Separator(
        content
    )

    separator.pack(
        fill="x",
        padx=25,
        pady=20
    )


    # -----------------------------
    # Vista previa
    # -----------------------------

    preview_title = ctk.CTkLabel(
        content,
        text="Vista previa de datos",
        font=("Segoe UI", 15, "bold"),
        text_color=TEXT
    )

    preview_title.pack(
        anchor="w",
        padx=25
    )


    # Frame tabla

    table_frame = ctk.CTkFrame(
        content,
        fg_color=WHITE
    )

    table_frame.pack(
        fill="both",
        expand=True,
        padx=25,
        pady=10
    )


    # -----------------------------
    # Treeview estilo Excel
    # -----------------------------

    style = ttk.Style()

    style.theme_use("default")


    style.configure(
        "Treeview",
        background=WHITE,
        foreground=TEXT,
        rowheight=28,
        fieldbackground=WHITE,
        font=("Segoe UI", 11)
    )


    style.configure(
        "Treeview.Heading",
        font=("Segoe UI", 11, "bold"),
        background="#E8F1EC",
        foreground=TEXT
    )


    tree = ttk.Treeview(
        table_frame,
        show="headings"
    )


    # Scroll vertical

    vertical_scroll = ttk.Scrollbar(
        table_frame,
        orient="vertical",
        command=tree.yview
    )

    vertical_scroll.pack(
        side="right",
        fill="y"
    )


    # Scroll horizontal

    horizontal_scroll = ttk.Scrollbar(
        table_frame,
        orient="horizontal",
        command=tree.xview
    )

    horizontal_scroll.pack(
        side="bottom",
        fill="x"
    )


    tree.configure(
        yscrollcommand=vertical_scroll.set,
        xscrollcommand=horizontal_scroll.set
    )


    tree.pack(
        fill="both",
        expand=True
    )


    # -----------------------------
    # Selección columnas
    # -----------------------------

    separator2 = ttk.Separator(
        content
    )

    separator2.pack(
        fill="x",
        padx=25,
        pady=20
    )


    columns_frame = ctk.CTkFrame(
        content,
        fg_color="transparent"
    )

    columns_frame.pack(
        fill="x",
        padx=25,
        pady=(0,20)
    )


    # Fecha

    date_label = ctk.CTkLabel(
        columns_frame,
        text="Columna fecha",
        text_color=TEXT
    )

    date_label.grid(
        row=0,
        column=0,
        padx=10,
        pady=10
    )


    date_combo = ctk.CTkComboBox(
        columns_frame,
        values=["Seleccione"],
        width=200
    )

    date_combo.grid(
        row=0,
        column=1,
        padx=10
    )


    # Ventas

    sales_label = ctk.CTkLabel(
        columns_frame,
        text="Columna ventas",
        text_color=TEXT
    )

    sales_label.grid(
        row=1,
        column=0,
        padx=10,
        pady=10
    )


    sales_combo = ctk.CTkComboBox(
        columns_frame,
        values=["Seleccione"],
        width=200
    )

    sales_combo.grid(
        row=1,
        column=1,
        padx=10
    )


    # Botón continuar

    continue_button = ctk.CTkButton(
        columns_frame,
        text="Continuar",
        width=160,
        height=40,
        fg_color=GREEN,
        hover_color=GREEN_DARK,
        command =lambda: jump_to_training(df)
    )
    continue_button.configure(state="disabled")

    continue_button.grid(
        row=0,
        column=3,
        rowspan=2,
        padx=60
    )


    # Retornamos widgets importantes
    return {
        "frame": main_frame,
        "tree": tree,
        "file_label": file_label,
        "date_combo": date_combo,
        "sales_combo": sales_combo
    }
    
    