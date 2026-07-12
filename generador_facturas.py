from fpdf import FPDF
from fpdf.enums import XPos, YPos

numeros_escritos = {
    "cero": 0, "uno": 1, "dos": 2, "tres": 3, "cuatro": 4,
    "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9,
    "diez": 10, "once": 11, "doce": 12, "trece": 13,
    "catorce": 14, "quince": 15, "veinte": 20
}

def convertir_a_numero(texto):
    texto = texto.lower().strip()
    try:
        return int(texto)
    except ValueError:
        if texto in numeros_escritos:
            return numeros_escritos[texto]
        else:
            print("Ese valor no es un número válido, se usará 0")
            return 0

cliente = input("Nombre del cliente: ")

productos = []
seguir = "s"

while seguir == "s":
    nombre = input("Nombre del producto: ")
    cantidad = convertir_a_numero(input("Cantidad: "))
    precio = convertir_a_numero(input("Precio unitario: "))

    productos.append({"nombre": nombre, "cantidad": cantidad, "precio": precio})

    seguir = input("¿Agregar otro producto? (s/n): ")

pdf = FPDF()
pdf.add_page()
pdf.set_font("Helvetica", size=16)
pdf.cell(0, 10, "Factura de Venta", new_x=XPos.LMARGIN, new_y=YPos.NEXT, align="C")

pdf.set_font("Helvetica", size=12)
pdf.cell(0, 10, f"Cliente: {cliente}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
pdf.ln(5)

total_general = 0
for producto in productos:
    subtotal = producto["cantidad"] * producto["precio"]
    total_general += subtotal
    linea = f"{producto['nombre']} - Cantidad: {producto['cantidad']} - Subtotal: ${subtotal}"
    pdf.cell(0, 10, linea, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.ln(5)
pdf.set_font("Helvetica", "B", size=14)
pdf.cell(0, 10, f"Total: ${total_general}", new_x=XPos.LMARGIN, new_y=YPos.NEXT)

pdf.output("factura_cliente.pdf")
print("Factura generada con éxito")