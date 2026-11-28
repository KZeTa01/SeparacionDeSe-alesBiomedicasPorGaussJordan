from senales import generar_senales
import numpy as np

# ==========================================
# DECLARACION DE VARIABLES
# ==========================================

t = None    # Vector de tiempo original
X = None    # Matriz de señales originales

# Variables para pruebas de duracion
duraciones = [1, 5, 10, 20, 30]
N = 0

t_prueba = None
X_prueba = None

# Pares de parametros invalidos (duracion, fs)
parametros_invalidos = [
    (0, 100),
    (31, 100),
    (10, 50)
]

# Variables para comprobar reproducibilidad
t_repetido = None
X_repetida = None

# ==========================================
# PROCESO
# ==========================================

t, X = generar_senales()

# ==========================================
# VALIDACION AUTOMATICA
# ==========================================

# 1. Verificar las dimensiones
assert t.shape == (1000,)
assert X.shape == (3, 1000)

# 2. Verificar el primer y ultimo instante
assert np.isclose(t[0], 0)
assert np.isclose(t[-1], 9.99)

# 3. Verificar el intervalo entre muestras
assert np.allclose(np.diff(t), 0.01)

# 4. Verificar que los valores sean finitos
assert np.isfinite(X).all()

# 5. Verificar los limites de las amplitudes
assert np.min(X[0]) >= 0
assert np.max(X[0]) <= 1

assert np.min(X[1]) >= -0.7
assert np.max(X[1]) <= 0.7

assert np.min(X[2]) >= -0.3
assert np.max(X[2]) <= 0.3

# 6. Verificar el orden de las señales
assert np.isclose(X[0, 21], 0.99867856)
assert np.isclose(X[1, 100], 0.7)
assert np.isclose(X[2, 3], 0.29940802)

# 7. Verificar diferentes duraciones
for duracion in duraciones:

    N = int(duracion * 100)

    t_prueba, X_prueba = generar_senales(duracion)

    assert t_prueba.shape == (N,)
    assert X_prueba.shape == (3, N)
    assert np.isclose(t_prueba[-1], (N - 1) / 100)

    print("Duracion de", duracion, "segundos: Correcta")

# 8. Verificar parametros invalidos
for duracion, fs in parametros_invalidos:

    try:
        generar_senales(duracion, fs)

    except ValueError:
        print("Parametros rechazados:", duracion, fs)

    else:
        raise AssertionError("Se aceptaron parametros invalidos")

# 9. Verificar reproducibilidad
t_repetido, X_repetida = generar_senales()

assert np.array_equal(t, t_repetido)
assert np.array_equal(X, X_repetida)

# ==========================================
# SALIDA DE RESULTADOS
# ==========================================

print("\nImportacion correcta")

print("\nDimension del vector de tiempo:")
print(t.shape)

print("\nDimension de la matriz X:")
print(X.shape)

print("\nPrimeras cinco columnas:")
print(X[:, :5])

print("\nReproducibilidad: Correcta")

print("\nTodas las pruebas fueron superadas")
