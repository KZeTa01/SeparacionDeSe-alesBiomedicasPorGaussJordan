import numpy as np


def generar_senales(duracion=10, fs=100):
    # ==========================================
    # DECLARACION DE VARIABLES
    # ==========================================

    # Parámetros de la simulación
    N = 0           # Cantidad total de muestras
    t = None        # Vector que almacenara los instantes de tiempo

    # Parámetros de la señal respiratoria
    A_resp = 0.7    # Amplitud de la señal
    f_resp = 0.25   # Frecuencia de la señal en Hz

    # Parámetros de la señal de interferencia
    A_inter = 0.3   # Amplitud
    f_inter = 8     # Frecuencia en Hz

    # Parámetros de la señal cardiaca
    f_card = 1.2    # Frecuencia de los pulsos en Hz
    centro = 0.25   # Posición del pulso dentro del ciclo
    ancho = 0.055    # Controla el ancho del pulso
    fase = None     # Vector de posiciones dentro del ciclo

    # Vectores de las señales
    respiratoria = None
    interferencia = None
    cardiaca = None

    # Matriz de señales originales
    X = None  # Almacenara las tres señales como filas

    # ==========================================
    # VALIDACION DE PARAMETROS
    # ==========================================

    if not (1 <= duracion <= 30 and fs == 100):
        raise ValueError("Duracion 1-30 s; fs=100 Hz")

    # ==========================================
    # PROCESO
    # ==========================================

    # Calcular la cantidad total de muestras
    N = int(duracion * fs)

    # Generar el vector de tiempo
    t = np.arange(N) / fs

    # 3. Generar la señal respiratoria
    respiratoria = A_resp * np.sin(2 * np.pi * f_resp * t)

    # 4. Generar la señal de interferencia
    interferencia = A_inter * np.sin(2 * np.pi * f_inter * t)

    # 5. Calcular la fase de la señal cardiaca
    fase = (f_card * t) % 1

    # 6. Generar la señal cardiaca
    cardiaca = np.exp(-((fase - centro) / ancho)**2) 

    # 7. Construir la matriz de señales originales
    X = np.vstack([
        cardiaca,
        respiratoria,
        interferencia
    ])


    # ==========================================
    # RETORNO DE RESULTADOS
    # ==========================================

    return t, X

if __name__ == "__main__":

    t, X = generar_senales()

    print("Cantidad de muestras:", len(t))

    print("\nVector de tiempo:")
    print(t[:10])

    print("\nDimension de la matriz X:")
    print(X.shape)

    print("\nPrimeras cinco columnas de X:")
    print(X[:, :5])
