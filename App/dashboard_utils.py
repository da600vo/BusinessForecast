import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import pandas as pd
from reportlab.platypus import (SimpleDocTemplate,Table,TableStyle,Paragraph,Spacer)
from reportlab.lib.styles import getSampleStyleSheet
from io import BytesIO
from reportlab.lib.utils import ImageReader
from reportlab.platypus import Image
from reportlab.lib.units import inch




def update_forecast_table(forecast_table,best_model):
    forecast = best_model["forecast"]
    # Limpiar la tabla por si ya tenía datos
    for item in forecast_table.get_children():
        forecast_table.delete(item)

    # Insertar forecast
    for _, row in forecast.iterrows():
        forecast_table.insert(
            "",
            "end",
            values=(
                row["ds"].strftime("%Y-%m-%d"),
                round(row["yhat"], 2)
            )
        )
        
def create_figure(best_model):

    plt.style.use("ggplot")

    history = best_model["history"]
    forecast = best_model["forecast"]

    fig, ax = plt.subplots(
        figsize=(9,4)
    )

    # -------------------------
    # Histórico
    # -------------------------

    ax.plot(
        history["fecha"],
        history["ventas"],
        linewidth=2,
        label="Histórico"
    )

    # -------------------------
    # Forecast
    # -------------------------

    forecast_x = [history["fecha"].iloc[-1]]
    forecast_x += forecast["ds"].tolist()

    forecast_y = [history["ventas"].iloc[-1]]
    forecast_y += forecast["yhat"].tolist()

    ax.plot(
        forecast_x,
        forecast_y,
        linewidth=2,
        label="Forecast"
    )

    # -------------------------
    # Línea divisoria
    # -------------------------

    ax.axvline(
        history["fecha"].max(),
        linestyle="--"
    )

    # -------------------------
    # Estilo
    # -------------------------

    ax.set_title("Ventas históricas y predicción")
    ax.set_xlabel("Fecha")
    ax.set_ylabel("Ventas")
    ax.grid(alpha=0.3)
    ax.legend()

    fig.tight_layout()

    return fig


def update_graph(best_model, graph_canvas_frame):

    # -------------------------
    # Limpiar gráfico anterior
    # -------------------------

    for widget in graph_canvas_frame.winfo_children():
        widget.destroy()

    fig = create_figure(best_model)

    canvas = FigureCanvasTkAgg(
        fig,
        master=graph_canvas_frame
    )

    canvas.draw()

    canvas.get_tk_widget().pack(
        fill="both",
        expand=True
    )    
    
def export_csv(best_model, path):

    forecast = best_model["forecast"]
    forecast = forecast.rename(
    columns={
        "ds": "Fecha",
        "yhat": "Ventas"
    }
    )

    forecast.to_csv(
        path,
        index=False,
        encoding = "utf-8-sig"
    )    





def export_excel(best_model,path):

    with pd.ExcelWriter(path) as writer:
        
        forecast = best_model["forecast"]
        forecast = forecast.rename(columns={"ds": "Fecha","yhat": "Ventas proyectadas"})
        history = best_model["history"]
        history = history.rename(columns={"ds": "Fecha","yhat": "Ventas pasadas"})
        forecast.to_excel(
            writer,
            sheet_name="Forecast",
            index=False
        )

        best_model["history"].to_excel(
            writer,
            sheet_name="Historico",
            index=False
        )

        pd.DataFrame(
            [best_model["evaluation"]]
        ).to_excel(
            writer,
            sheet_name="Metricas",
            index=False
        )


def export_pdf(best_model,path):

    doc = SimpleDocTemplate(path)

    elements=[]

    styles = getSampleStyleSheet()


    title = Paragraph(
        "Business Forecast Report",
        styles["Title"]
    )

    elements.append(title)

    elements.append(
        Spacer(1,20)
    )


    # Métricas

    evaluation = best_model["evaluation"]

    metrics = [
        ["MAE", evaluation["mae"]],
        ["RMSE", evaluation["rmse"]],
        ["MAPE", evaluation["mape"]]
    ]


    table = Table(metrics)

    table.setStyle(
        TableStyle([
            ("GRID",(0,0),(-1,-1),1,None)
        ])
    )


    elements.append(table)

    elements.append(
        Spacer(1,20)
    )


    # Forecast primeros registros

    forecast = best_model["forecast"].head(10)


    data = [
        list(forecast.columns)
    ]


    for row in forecast.values:
        data.append(
            list(row)
        )


    forecast_table = Table(data)

    forecast_table.setStyle(
        TableStyle([
            ("GRID",(0,0),(-1,-1),1,None)
        ])
    )


    elements.append(
        forecast_table
    )
    
    #Grafico
    fig = create_figure(best_model)

    image_buffer = BytesIO()

    fig.savefig(
        image_buffer,
        format="png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.close(fig)

    image_buffer.seek(0)
    
    elements.append(Image(image_buffer,width=6.5 * inch , height=3 * inch))


    doc.build(elements)