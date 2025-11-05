# ===================================================================================================
#   Sumador de 2 numeros binarios
#
#   - Input: Dos numeros binarios
#   - Output: Suma y/o resta de los numeros binarios
#
#   By: Gonzalo Blanco
# ===================================================================================================
import os
import subprocess
from subprocess import CompletedProcess
from sys import argv, exit, stdout
import threading
import time
from typing import Any


def get_param() -> str | None:
    """
    Obtiene la IP dada por terminal, gestiona y controla los posibles errores.

    Returns:
        int: IPv4 comprabada
    Raises:
        Exception: Lanza un tipo de error generico, en formato: "[ERROR] <error interpretado>".
    """

    msg = "[ERROR]: La IP debe de estar separada por '.', tener 4 octetos entre [0, 255]"

    if len(argv) != 2:
        raise Exception("[ERROR]: Formato incorrecto")

    try:
        ip_octetos = argv[1].split(".")
        ip_octetos = [int(octeto) for octeto in ip_octetos]
    except Exception:
        raise Exception(msg)

    if len(ip_octetos) != 4:
        raise Exception(msg)
    elif any(not 0 <= octeto <= 255 for octeto in ip_octetos):
        raise Exception(msg)

    # Hacer sin ceros a la izquierda por octeto

    # ip_octetos = argv[1].split(".")
    # [int(octeto) for octeto in ip_octetos 0 <= int(octeto) <= 255 and len(ip_octetos) == 4]

    return argv[1]


def ping_subprocess(ip: str) -> dict[str, int]:
    result_dict = {}
    def run_ping_subprocess(target):
        """
        Función que ejecuta el comando ping y oculta su salida.
        """

        # check_call lanza una excepción si el comando falla,
        # Ocultamos la salida redirigiendo a DEVNULL
        result = subprocess.run(['ping', target], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        result_dict["returncode"] = result.returncode

    # Ejecutar el ping en un hilo separado
    ping_thread = threading.Thread(target=run_ping_subprocess, args=(ip,))
    ping_thread.start()

    # Mientras el hilo del ping está vivo, muestra un spinner animado
    spinner = "/-\\|"
    i = 0
    while ping_thread.is_alive():
        print(f'\rVerificando {ip} {spinner[i % len(spinner)]}', end='')
        stdout.flush()  # Fuerza la actualización inmediata de la salida
        time.sleep(0.1)
        i += 1

    return result_dict

def command(ip: str):
    """
    Envia paquetes a la IPv4 dada, si es 0 ha sido recibida

    Args:
        ip (str): IPv4 comprabada
    Returns:
        str: "Exito" si recibe los paquetes, "Fracaso" si no los recibe
    """

    if os.name == "posix":
        msg = "Exito" if ping_subprocess(ip).get("returncode") == 0 else "Fracaso"
    elif os.name == "nt":
        msg = "Exito" if ping_subprocess(ip).get("returncode") == 0 else "Fracaso"
    else:
        raise Exception("[ERROR]: Sistema operativo desconocido")

    print("Proceso completado")

    return msg


if __name__ == "__main__":
    try:
        ip = get_param()
        result = command(ip)
        print(result)
    except Exception as error:
        print(error)
        exit(1)
    except KeyboardInterrupt as error:
        print("Salida forzada por usuario")