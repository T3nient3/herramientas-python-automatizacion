import pandas as pd

df = pd.read_excel("ventas_ejemplo.xlsx")
df["Total"] = df["Precio Unitario"] * df["Cantidad"]
df["Vendedor"] = df["Vendedor"].str.capitalize()
df = df.drop_duplicates()

resumen = df.groupby("Vendedor")["Total"].sum()
print(resumen)

resumen.to_excel("reporte_final.xlsx")
print("Reporte generado con éxito")