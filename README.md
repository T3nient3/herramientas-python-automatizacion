# Herramientas de Automatización en Python

Colección de scripts que automatizan tareas repetitivas para pequeños negocios: 
limpieza de datos, generación de reportes, organización de archivos y atención al cliente.

## 🧰 Herramientas incluidas

### 1. Automatizador de reportes de ventas (`automatizador_ventas.py`)
Versión con ventana visual del automatizador de Excel. El usuario selecciona 
su archivo con un explorador de archivos, y el sistema genera un reporte con 
formato profesional (colores, negrita, bordes, números formateados) en 2 
pestañas: datos limpios y resumen por vendedor.
**Librerías:** pandas, openpyxl, tkinter


### 2. Organizador automático de archivos (`organizador_archivos.py`)
Clasifica archivos de una carpeta desordenada en subcarpetas según su tipo 
(PDFs, Imágenes, Excel, Documentos).
**Librerías:** os, shutil

### 3. Generador de facturas en PDF (`generador_facturas.py`)
Versión con ventana visual del automatizador de Excel. 
Genera facturas profesionales en PDF de forma interactiva, pidiendo cliente y 
productos por consola y el precio de estos.
Reconoce números sin puntos ni guión
**Librerías:** fpdf2

### 4. Verificador de contraseñas seguras (`verificador_contraseñas.py`)
Evalúa la fortaleza de una contraseña (longitud, mayúsculas, números, símbolos) 
y da retroalimentación específica de qué mejorar.
**Librerías:** Python estándar

### 5. Bot de preguntas frecuentes (`bot_faq.py`)
Responde automáticamente preguntas comunes de clientes (horarios, envíos, pagos, 
ubicación, precios) usando reconocimiento de palabras clave.
**Librerías:** Python estándar

## 🚀 Cómo usar

1. Clona este repositorio: `git clone https://github.com/T3nient3/herramientas-python-automatizacion.git`
2. Instala las dependencias necesarias: `pip install pandas openpyxl fpdf2`
3. Corre el script que necesites: `python nombre_del_script.py`

## 📫 Contacto

¿Necesitas una herramienta de automatización personalizada para tu negocio? 
Contáctame para conversar tu proyecto.
