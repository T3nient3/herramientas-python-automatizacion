import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from fpdf import FPDF
from fpdf.enums import XPos, YPos
import os

productos = []


def agregar_producto():
    nombre = entrada_nombre.get().strip()
    cantidad_texto = entrada_cantidad.get().strip()
    precio_texto = entrada_precio.get().strip()

    if not nombre:
        messagebox.showwarning("Falta información", "Escribe el nombre del producto.")
        return

    try:
        cantidad = int(cantidad_texto)
        precio = int(precio_texto)
    except ValueError:
        messagebox.showwarning("Datos inválidos", "Cantidad y Precio deben ser números.")
        return

    if cantidad <= 0 or precio < 0:
        messagebox.showwarning("Datos inválidos", "La cantidad debe ser mayor a 0 y el precio no puede ser negativo.")
        return

    subtotal = cantidad * precio
    productos.append({"nombre": nombre, "cantidad": cantidad, "precio": precio})

    tabla.insert("", "end", values=(nombre, cantidad, f"${precio:,}", f"${subtotal:,}"))

    entrada_nombre.delete(0, tk.END)
    entrada_cantidad.delete(0, tk.END)
    entrada_precio.delete(0, tk.END)
    entrada_nombre.focus()

    actualizar_total()


def eliminar_seleccionado():
    seleccion = tabla.selection()
    if not seleccion:
        messagebox.showwarning("Nada seleccionado", "Selecciona un producto de la lista para eliminarlo.")
        return

    indice = tabla.index(seleccion[0])
    tabla.delete(seleccion[0])
    del productos[indice]
    actualizar_total()


def actualizar_total():
    total = sum(p["cantidad"] * p["precio"] for p in productos)
    etiqueta_total.config(text=f"Total: ${total:,}")


def generar_pdf():
    cliente = entrada_cliente.get().strip()

    if not cliente:
        messagebox.showwarning("Falta información", "Escribe el nombre del cliente.")
        return

    if not productos:
        messagebox.showwarning("Sin productos", "Agrega al menos un producto antes de generar la factura.")
        return

    ruta_guardado = filedialog.asksaveasfilename(
        title="Guardar factura como",
        defaultextension=".pdf",
        filetypes=[("Archivo PDF", "*.pdf")],
        initialfile=f"factura_{cliente.replace(' ', '_')}.pdf"
    )

    if not ruta_guardado:
        return

    try:
        pdf = FPDF()
        pdf.add_page()

        pdf.set_font("Helvetica", "B", size=18)
        pdf.set_text_color(25, 118, 210)
        pdf.cell(0, 12, "FACTURA DE VENTA", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")
        pdf.ln(4)

        pdf.set_text_color(0, 0, 0)
        pdf.set_font("Helvetica", size=12)
        pdf.cell(0, 8, f"Cliente: {cliente}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(6)

        pdf.set_font("Helvetica", "B", size=11)
        pdf.set_fill_color(25, 118, 210)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(80, 9, "Producto", border=1, fill=True)
        pdf.cell(30, 9, "Cantidad", border=1, fill=True, align="C")
        pdf.cell(35, 9, "Precio Unit.", border=1, fill=True, align="C")
        pdf.cell(35, 9, "Subtotal", border=1, fill=True, align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        pdf.set_font("Helvetica", size=11)
        pdf.set_text_color(0, 0, 0)
        total_general = 0
        for producto in productos:
            subtotal = producto["cantidad"] * producto["precio"]
            total_general += subtotal
            pdf.cell(80, 9, producto["nombre"], border=1)
            pdf.cell(30, 9, str(producto["cantidad"]), border=1, align="C")
            pdf.cell(35, 9, f"${producto['precio']:,}", border=1, align="R")
            pdf.cell(35, 9, f"${subtotal:,}", border=1, align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        pdf.ln(4)
        pdf.set_font("Helvetica", "B", size=13)
        pdf.cell(145, 10, "TOTAL", border=0, align="R")
        pdf.cell(35, 10, f"${total_general:,}", border=1, align="R", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

        pdf.output(ruta_guardado)

        respuesta = messagebox.askyesno(
            "Factura generada",
            f"¡Listo! La factura se guardó en:\n{ruta_guardado}\n\n¿Quieres comenzar una nueva factura?"
        )

        if respuesta:
            reiniciar_formulario()

    except Exception as error:
        messagebox.showerror("Ocurrió un error", f"No se pudo generar la factura:\n{error}")


def reiniciar_formulario():
    global productos
    productos = []
    for fila in tabla.get_children():
        tabla.delete(fila)
    entrada_cliente.delete(0, tk.END)
    actualizar_total()
    entrada_cliente.focus()


ventana = tk.Tk()
ventana.title("Generador de Facturas")
ventana.geometry("560x520")
ventana.configure(bg="#f5f5f5")
ventana.resizable(False, False)

titulo = tk.Label(
    ventana, text="🧾 Generador de Facturas",
    font=("Helvetica", 16, "bold"), bg="#f5f5f5", fg="#1a1a1a"
)
titulo.pack(pady=(15, 5))

frame_cliente = tk.Frame(ventana, bg="#f5f5f5")
frame_cliente.pack(pady=5, padx=20, fill="x")
tk.Label(frame_cliente, text="Cliente:", font=("Helvetica", 10, "bold"), bg="#f5f5f5").pack(side="left")
entrada_cliente = tk.Entry(frame_cliente, font=("Helvetica", 10), width=40)
entrada_cliente.pack(side="left", padx=10)

frame_producto = tk.LabelFrame(ventana, text="Agregar producto", bg="#f5f5f5", font=("Helvetica", 9, "bold"), padx=10, pady=10)
frame_producto.pack(pady=10, padx=20, fill="x")

tk.Label(frame_producto, text="Producto", bg="#f5f5f5", font=("Helvetica", 9)).grid(row=0, column=0, sticky="w")
tk.Label(frame_producto, text="Cantidad", bg="#f5f5f5", font=("Helvetica", 9)).grid(row=0, column=1, sticky="w")
tk.Label(frame_producto, text="Precio Unit.", bg="#f5f5f5", font=("Helvetica", 9)).grid(row=0, column=2, sticky="w")

entrada_nombre = tk.Entry(frame_producto, font=("Helvetica", 10), width=22)
entrada_cantidad = tk.Entry(frame_producto, font=("Helvetica", 10), width=8)
entrada_precio = tk.Entry(frame_producto, font=("Helvetica", 10), width=10)

entrada_nombre.grid(row=1, column=0, padx=(0, 8))
entrada_cantidad.grid(row=1, column=1, padx=(0, 8))
entrada_precio.grid(row=1, column=2, padx=(0, 8))

boton_agregar = tk.Button(
    frame_producto, text="➕ Agregar", font=("Helvetica", 9, "bold"),
    bg="#1976d2", fg="white", relief="flat", padx=10,
    command=agregar_producto
)
boton_agregar.grid(row=1, column=3, padx=(5, 0))

columnas = ("producto", "cantidad", "precio", "subtotal")
tabla = ttk.Treeview(ventana, columns=columnas, show="headings", height=8)
tabla.heading("producto", text="Producto")
tabla.heading("cantidad", text="Cantidad")
tabla.heading("precio", text="Precio Unit.")
tabla.heading("subtotal", text="Subtotal")
tabla.column("producto", width=200)
tabla.column("cantidad", width=80, anchor="center")
tabla.column("precio", width=110, anchor="e")
tabla.column("subtotal", width=110, anchor="e")
tabla.pack(pady=10, padx=20, fill="x")

boton_eliminar = tk.Button(
    ventana, text="🗑️ Eliminar seleccionado", font=("Helvetica", 9),
    bg="#e0e0e0", fg="#333333", relief="flat", padx=8,
    command=eliminar_seleccionado
)
boton_eliminar.pack(pady=(0, 10))

etiqueta_total = tk.Label(
    ventana, text="Total: $0", font=("Helvetica", 13, "bold"),
    bg="#f5f5f5", fg="#2e7d32"
)
etiqueta_total.pack(pady=5)

boton_generar = tk.Button(
    ventana, text="✅ Generar Factura PDF", font=("Helvetica", 11, "bold"),
    bg="#2e7d32", fg="white", relief="flat", padx=10, pady=8,
    command=generar_pdf
)
boton_generar.pack(pady=10)

ventana.mainloop()