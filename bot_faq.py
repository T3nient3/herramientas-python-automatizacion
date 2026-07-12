def responder(pregunta):
    pregunta = pregunta.lower()

    if "horario" in pregunta or "hora" in pregunta:
        return "Nuestro horario de atención es de Lunes a Viernes, 9:00 a 18:00 hrs."
    
    elif "envio" in pregunta or "envío" in pregunta or "despacho" in pregunta:
        return "Sí, hacemos envíos a todo Chile. El costo depende de tu comuna."
    
    elif "pago" in pregunta or "pagar" in pregunta:
        return "Aceptamos transferencia, tarjetas de crédito/débito y efectivo contra entrega."
    
    elif "ubicacion" in pregunta or "ubicación" in pregunta or "direccion" in pregunta or "dirección" in pregunta:
        return "Estamos ubicados en el centro de la ciudad. Te enviamos la dirección exacta al confirmar tu compra."
    
    elif "precio" in pregunta or "cuanto" in pregunta or "cuánto" in pregunta or "costo" in pregunta or "vale" in pregunta:
        return "Los precios varían según el producto. Puedes revisarlos en nuestro catálogo o preguntarnos directamente por el producto que te interesa."
   
    else:
        return "No tengo información sobre eso todavía. Un miembro de nuestro equipo te responderá pronto."


while True:
    mensaje = input("Cliente: ")
    if mensaje.lower() == "salir":
        break
    respuesta = responder(mensaje)
    print(f"Bot: {respuesta}")