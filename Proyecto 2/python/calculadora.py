from pyscript import document
import asyncio

pantalla = document.getElementById("pantalla")

while True:
    activo = document.activeElement

    if activo and activo.tagName == "BUTTON":
        tecla = activo.innerText.strip()
        activo.blur()

        texto = pantalla.innerText

        if tecla == "C":
            pantalla.innerText = "0"

        elif "⬅" in tecla:
            if len(texto) > 1 and texto != "Error":
                pantalla.innerText = texto[:-1]
            else:
                pantalla.innerText = "0"

        elif tecla == "=":
            try:
                operacion = texto.replace("%", "/100")
                resultado = eval(operacion)
                pantalla.innerText = str(resultado)
            except:
                pantalla.innerText = "Error"

        else:
            if texto == "0" or texto == "Error":
                if tecla in ["+", "-", "*", "/", "%", "."]:
                    pantalla.innerText = "0" + tecla
                else:
                    pantalla.innerText = tecla
            else:
                pantalla.innerText = texto + tecla

    await asyncio.sleep(0.01)