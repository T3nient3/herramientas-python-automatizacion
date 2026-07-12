import tkinter as tk
from tkinter import filedialog, messagebox
import pandas as pd
import os
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.utils import get_column_letter

archivo_seleccionado = None


def seleccionar_archivo():
    global archivo_seleccionado
    ruta = filedialog.askopenfilename(
        title="Selecciona tu archivo Excel",
        filetypes=[("Archivos Excel", "*.xlsx *.xls")]
    )
    if ruta:
        archivo_seleccionado = ruta
        nombre_archivo = os.path.basename(ruta)
        etiqueta_archivo.config(text=f"Archivo: {nombre_archivo}", fg="#2e7d32")
        boton_generar.config(state="normal")


def dar_formato_hoja(hoja, color_encabezado):
    """Aplica formato profesional a una hoja: encabezados en negrita con color,
    bordes, alineación centrada y ancho de columna automático."""

    fuente_encabezado = Font(bold=True, color="FFFFFF", size=11)
    relleno_encabezado = PatternFill(start_color=color_encabezado, end_color=color_encabezado, fill_type="solid")
    alineacion_centrada = Alignment(horizontal="center", vertical="center")
    borde_fino = Border(
        left=Side(style="thin", color="D9D9D9"),
        right=Side(style="thin", color="D9D9D9"),
        top=Side(style="thin", color="D9D9D9"),
        bottom=Side(style="thin", color="D9D9D9"),
    )

    for celda in hoja[1]:
        celda.font = fuente_encabezado
        celda.fill = relleno_encabezado
        celda.alignment = alineacion_centrada
        celda.border = borde_fino

    for fila in hoja.iter_rows(min_row=2):
        for celda in fila:
            celda.border = borde_fino
            if isinstance(celda.value, (int, float)):
                celda.number_format = "#,##0"

    for columna in hoja.columns:
        letra_columna = get_column_letter(columna[0].column)
        ancho_maximo = 0
        for celda in columna:
            valor = str(celda.value) if celda.value is not None else ""
            ancho_maximo = max(ancho_maximo, len(valor))
        hoja.column_dimensions[letra_columna].width = ancho_maximo + 4

    hoja.freeze_panes = "A2"


def generar_reporte():
    if not archivo_seleccionado:
        messagebox.showwarning("Falta archivo", "Primero selecciona un archivo Excel.")
        return

    try:
        df = pd.read_excel(archivo_seleccionado)

        columnas_esperadas = ["Precio Unitario", "Cantidad", "Vendedor"]
        for columna in columnas_esperadas:
            if columna not in df.columns:
                messagebox.showerror(
                    "Columnas no encontradas",
                    f"El archivo debe tener una columna llamada '{columna}'."
                )
                return

        df["Total"] = df["Precio Unitario"] * df["Cantidad"]
        df["Vendedor"] = df["Vendedor"].astype(str).str.capitalize()
        df = df.drop_duplicates()

        resumen = df.groupby("Vendedor")["Total"].sum().reset_index()
        resumen.columns = ["Vendedor", "Total Vendido"]
        resumen = resumen.sort_values("Total Vendido", ascending=False)

        carpeta_origen = os.path.dirname(archivo_seleccionado)
        ruta_salida = os.path.join(carpeta_origen, "reporte_final.xlsx")

        with pd.ExcelWriter(ruta_salida, engine="openpyxl") as writer:
            df.to_excel(writer, sheet_name="Datos Limpios", index=False)
            resumen.to_excel(writer, sheet_name="Resumen por Vendedor", index=False)

            dar_formato_hoja(writer.sheets["Datos Limpios"], "1976D2")
            dar_formato_hoja(writer.sheets["Resumen por Vendedor"], "2E7D32")

        messagebox.showinfo(
            "Reporte generado",
            f"¡Listo! Tu reporte se guardó en:\n{ruta_salida}"
        )

    except Exception as error:
        messagebox.showerror("Ocurrió un error", f"No se pudo procesar el archivo:\n{error}")


ventana = tk.Tk()
ventana.title("Automatizador de Reportes de Ventas")
ventana.geometry("450x300")
ventana.configure(bg="#f5f5f5")
ventana.resizable(False, False)

titulo = tk.Label(
    ventana,
    text="📊 Automatizador de Reportes",
    font=("Helvetica", 16, "bold"),
    bg="#f5f5f5",
    fg="#1a1a1a"
)
titulo.pack(pady=20)

subtitulo = tk.Label(
    ventana,
    text="Limpia tus datos y genera un resumen de ventas\ncon formato profesional",
    font=("Helvetica", 10),
    bg="#f5f5f5",
    fg="#555555",
    justify="center"
)
subtitulo.pack(pady=(0, 20))

boton_seleccionar = tk.Button(
    ventana,
    text="📂 Seleccionar Archivo Excel",
    font=("Helvetica", 11),
    bg="#1976d2",
    fg="white",
    activebackground="#1565c0",
    activeforeground="white",
    relief="flat",
    padx=10,
    pady=8,
    command=seleccionar_archivo
)
boton_seleccionar.pack(pady=5)

etiqueta_archivo = tk.Label(
    ventana,
    text="Ningún archivo seleccionado",
    font=("Helvetica", 9),
    bg="#f5f5f5",
    fg="#999999"
)
etiqueta_archivo.pack(pady=5)

boton_generar = tk.Button(
    ventana,
    text="✅ Generar Reporte",
    font=("Helvetica", 11, "bold"),
    bg="#2e7d32",
    fg="white",
    activebackground="#1b5e20",
    activeforeground="white",
    relief="flat",
    padx=10,
    pady=8,
    state="disabled",
    command=generar_reporte
)
boton_generar.pack(pady=15)

ventana.mainloop()