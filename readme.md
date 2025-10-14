# Proyecto de Asistente Inteligente con Simulaciones y Juegos

Este proyecto integra varias funcionalidades de IA, simulaciones físicas y juegos interactivos en Python. Permite:
- Ejecutar cálculos aritméticos.
- Resolver regresiones lineales simples.
- Jugar TicTacToe contra la IA.
- Simular fluidos con autómata celular.
- Buscar caminos en matrices usando grafos.
- Reconocer cumpleaños y responder con frases predefinidas.
- Responder consultas mediante un pequeño diccionario de palabras.

---

## Requisitos

- Python 3.10 o superior
- Librerías necesarias (instalar desde `requirements.txt`):

```bash
pip install -r requirements.txt
```

- Entorno virtual recomendado (venv).

---

## Uso

Ejecutar el archivo principal:

```bash
python main.py
```

El programa interactúa mediante consola. Ingrese palabras o comandos según las funcionalidades:

---

## Comandos y Ejemplos

### 1. TicTacToe

Iniciar juego:

```text
jugar
```

Realizar un movimiento (elige una posición del 1 al 9):

```text
jugar 5
```

### 2. Cálculos aritméticos

```text
2 + 3 * (5 - 1)
```

Salida:

```text
Resultado: 14
```

### 3. Regresiones lineales

Crear base de datos:

```text
crear precios
```

Agregar datos a la base:

```text
agregar precios(10, 1.5)
agregar precios(20, 2.0)
```

Calcular predicciones:

```text
calcular precios(1.7, 2.5)
```

Salida:

```text
Predicción para 1.7: 15.25
Predicción para 2.5: 25.60
```

### 4. Simulación de fluidos

Agregar fluidos en ciertas posiciones (opcional, predefinido en el código):

```text
simular
```

Se abrirá una ventana con la simulación de fluidos en tiempo real.

### 5. Búsqueda de caminos

Ingresar comando:

```text
camino
```

Luego, se solicita:
- Número de filas y columnas de la matriz.
- La matriz fila por fila (0 = libre, 1 = obstáculo) usando comas como separador.
- Posición de inicio (fila, columna) y fin (fila, columna).

Se abrirá una ventana mostrando la matriz y el camino encontrado.

Ejemplo:

```text
Número de filas: 3
Número de columnas: 3
Fila 1: 0,1,0
Fila 2: 0,0,0
Fila 3: 1,0,0
Fila inicio: 0
Columna inicio: 0
Fila fin: 2
Columna fin: 2
```

### 6. Cumpleaños y palabras definidas

- Ingrese un nombre con fecha de cumpleaños registrada: la IA responde automáticamente.
- Ingrese cualquier palabra del diccionario `data/words.txt` para obtener respuestas predefinidas.
- Si la palabra no existe, la IA busca la mejor coincidencia.

### Salir

```text
adios
```

Cierra la aplicación.

---

## Estructura del proyecto

```
.
├── main.py
├── features/
│   ├── tic_tac_toe.py
│   ├── chat.py
│   ├── birthdays.py
│   ├── aritmetic_function.py
│   ├── regresion_chat.py
│   ├── automata.py
│   └── grafos.py
├── data/
│   ├── words.txt
│   └── db/
│       └── names_db.txt
└── requirements.txt
```