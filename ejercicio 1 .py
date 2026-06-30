# ==========================================================
# COLEGIO TÉCNICO PROFESIONAL DE OREAMUNO
# DEPARTAMENTO DE CIBERSEGURIDAD
# ==========================================================
# ESTUDIANTE: Linssy Gómez Garita
# SECCIÓN: 10-1
# FECHA DE CREACIÓN: 30/06/2026
# ==========================================================
# ARCHIVO: ejercicio 1 .py
# DESCRIPCIÓN: SIMULA 2 DADOS 
# ==========================================================

# El código del programa inicia a partir de aquí...
import random
import time
import os
CARAS_DADO = {
    1: [" ----- ", "|     |", "|  *  |", "|     |", " ----- "],
    2: [" ----- ", "| *   |", "|     |", "|   * |", " ----- "],
    3: [" ----- ", "| *   |", "|  *  |", "|   * |", " ----- "],
    4: [" ----- ", "| * * |", "|     |", "| * * |", " ----- "],
    5: [" ----- ", "| * * |", "|  *  |", "| * * |", " ----- "],
    6: [" ----- ", "| * * |", "| * * |", "| * * |", " ----- "],
}
def mostrar_dados(cara_usuario, cara_pc):
    lineas_usuario = CARAS_DADO[cara_usuario]
    lineas_pc = CARAS_DADO[cara_pc]

    print("\n       USUARIO                 COMPUTADORA")
    for i in range(5):
        print(f"    {lineas_usuario[i]}              {lineas_pc[i]}")
    print("--------------------------------------------------")

def animarDado():

    print("\nLanzando dados...")
    for i in range(15):
    
        os.system( 'csl' if os.name == 'nt' else 'clear')

        dado_temporal_usuario = random.randint(1, 6)
        dado_temporal_pc = random.randint(1, 6)

        mostrar_dados(dado_temporal_usuario, dado_temporal_pc)
        time.sleep(0.1)
def ejecutar_juego():
    print( "=== BIENVENIDO AL JUEGO DE DADOS ===\n")
    input("Presiona ENTER para lanzar los datos...")

    animarDado()


    os.system('cls' if os.name == 'nt' else 'clear')


    dado_usuario = random.randint(1, 6)
    dado_pc = random.randint(1, 6)

    print("============== RESULTADO FINAL ==============")
    mostrar_dados(dado_usuario, dado_pc)

    print(f"Resultado: Usuario sacó {dado_usuario} | Computadora sacó {dado_pc}\n")

    if dado_usuario > dado_pc:
        print("Ganó usuario")
    elif dado_usuario < dado_pc:
            print("ganó la pc")
    else:
        print("empate")

if __name__ == "__main__":
    ejecutar_juego()