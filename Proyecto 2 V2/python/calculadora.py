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

        elif "⬅️" in tecla:
            if len(texto) > 1 and texto != "Error":
                pantalla.innerText = texto[:-1]
            else:
                pantalla.innerText = "0"

        elif tecla == "=":
            try:
                plano = ""
                for simbolo in texto:
                    if simbolo == "%":
                        plano += "/100"
                    else:
                        plano += simbolo

                cinta = []
                pieza = ""

                for runa in plano:
                    if runa in "0123456789.":
                        pieza += runa
                    elif runa in "+-" and pieza == "" and (cinta == [] or cinta[-1] in "+-*/"):
                        pieza += runa
                    elif runa in "+-*/":
                        if pieza != "":
                            cinta += [pieza]
                            pieza = ""
                        cinta += [runa]

                if pieza != "":
                    cinta += [pieza]

                if cinta == [] or cinta[0] in "+-*/" or cinta[-1] in "+-*/":
                    pantalla.innerText = "Error"
                else:
                    idx = 0
                    while idx < len(cinta):
                        if cinta[idx] == "*" or cinta[idx] == "/":
                            izq = float(cinta[idx - 1])
                            der = float(cinta[idx + 1])

                            if cinta[idx] == "*":
                                fundido = izq * der
                            else:
                                fundido = izq / der

                            cinta[idx - 1 : idx + 2] = [str(fundido)]
                        else:
                            idx += 1

                    nucleo = float(cinta[0])
                    idx = 1
                    while idx < len(cinta):
                        operador = cinta[idx]
                        siguiente = float(cinta[idx + 1])

                        if operador == "+":
                            nucleo += siguiente
                        elif operador == "-":
                            nucleo -= siguiente
                        idx += 2

                    if nucleo == int(nucleo):
                        pantalla.innerText = str(int(nucleo))
                    else:
                        pantalla.innerText = str(nucleo)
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

    await asyncio.sleep(0.05)