import matplotlib.pyplot as plt
from matplotlib.widgets import TextBox, Button
import numpy as np
import math
import random

# --- Configuración Inicial ---
fig, ax = plt.subplots(figsize=(10, 7))
plt.subplots_adjust(bottom=0.35) # Espacio para controles

# Gráfica vacía al inicio
linea_func, = ax.plot([], [], lw=2, color='#1f77b4') 
puntos_raices, = ax.plot([], [], 'ro', markersize=8, zorder=5)

# Decoración fija
ax.axhline(0, color='black', linewidth=1)
ax.axvline(0, color='black', linewidth=1)
ax.grid(True, linestyle='--', alpha=0.6)
ax.set_title("Solucionador Cuadrático (Modo Manual)", fontsize=14, fontweight='bold')
ax.set_xlabel("Eje X")
ax.set_ylabel("Eje Y")
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 10)

# Caja de texto para resultados
texto_resultado = ax.text(0.5, 0.5, "Ingresa datos y presiona 'RESOLVER'", transform=ax.transAxes, horizontalalignment='center', verticalalignment='center', fontsize=12, color='gray', bbox=dict(boxstyle="round", facecolor="white", alpha=0.9))

# --- Lógica de Resolución ---
def realizar_calculo(event):
    # 1. Obtener datos de las cajas
    try:
        val_a = box_a.text
        val_b = box_b.text
        val_c = box_c.text
        
        if val_a == "" or val_b == "" or val_c == "":
            texto_resultado.set_text("Faltan valores. Llene A, B y C.")
            return

        a = float(val_a)
        b = float(val_b)
        c = float(val_c)
    except ValueError:
        texto_resultado.set_text("Error: Ingrese solo números válidos")
        return

    # 2. Validar a
    if a == 0:
        texto_resultado.set_text("Error: 'a' no puede ser 0")
        texto_resultado.set_position((0.02, 0.95))
        texto_resultado.set_ha('left')
        texto_resultado.set_color('red')
        linea_func.set_data([], [])
        puntos_raices.set_data([], [])
        fig.canvas.draw_idle()
        return

    # 3. Graficar
    vertice_x = -b / (2*a)
    rango = 10 
    new_x = np.linspace(vertice_x - rango, vertice_x + rango, 400)
    new_y = a * new_x**2 + b * new_x + c
    
    linea_func.set_xdata(new_x)
    linea_func.set_ydata(new_y)
    ax.set_xlim(vertice_x - rango, vertice_x + rango)
    ax.set_ylim(min(new_y.min(), 0) - 5, max(new_y.max(), 0) + 5)

    # 4. Resolver
    discriminante = b**2 - 4*a*c
    mensaje = f"Función: {a:.2f}x² + {b:.2f}x + {c:.2f} = 0\n"
    rx, ry = [], []

    if discriminante > 0:
        x1 = (-b + math.sqrt(discriminante)) / (2*a)
        x2 = (-b - math.sqrt(discriminante)) / (2*a)
        mensaje += f"Raíces Reales:\nx1 = {x1:.2f}\nx2 = {x2:.2f}"
        rx, ry = [x1, x2], [0, 0]
    elif discriminante == 0:
        x1 = -b / (2*a)
        mensaje += f"Raíz Única:\nx = {x1:.2f}"
        rx, ry = [x1], [0]
    else:
        pr = -b / (2*a)
        pi = math.sqrt(abs(discriminante)) / (2*a)
        mensaje += f"Raíces Complejas:\n{pr:.2f} ± {pi:.2f}i"
    
    texto_resultado.set_position((0.02, 0.95))
    texto_resultado.set_ha('left')
    texto_resultado.set_text(mensaje)
    texto_resultado.set_color('black')
    puntos_raices.set_data(rx, ry)
    fig.canvas.draw_idle()

# --- Funciones Auxiliares ---
def generar_reales_azar(event):
    a = random.choice([i for i in range(-5, 6) if i != 0])
    x1 = random.randint(-8, 8)
    x2 = random.randint(-8, 8)
    b = -a * (x1 + x2)
    c = a * (x1 * x2)
    actualizar_cajas(a, b, c)

def generar_complejas_azar(event):
    a = random.choice([i for i in range(-5, 6) if i != 0])
    h = random.randint(-5, 5)
    k = random.randint(2, 10) * (1 if a > 0 else -1)
    b = -2 * a * h
    c = a * (h**2) + k
    actualizar_cajas(a, b, c)

def actualizar_cajas(a, b, c):
    # Ponemos los números y "picamos" el botón resolver automáticamente
    box_a.set_val(str(a))
    box_b.set_val(str(b))
    box_c.set_val(str(c))
    realizar_calculo(None)

def limpiar(event):
    box_a.set_val("")
    box_b.set_val("")
    box_c.set_val("")
    linea_func.set_data([], [])
    puntos_raices.set_data([], [])
    texto_resultado.set_text("Ingresa datos y presiona 'RESOLVER'")
    texto_resultado.set_position((0.5, 0.5))
    texto_resultado.set_ha('center')
    ax.set_xlim(-10, 10)
    ax.set_ylim(-10, 10)
    fig.canvas.draw_idle()

# --- Controles (Widgets) ---
# Inputs
ax_a = plt.axes([0.1, 0.25, 0.15, 0.05])
ax_b = plt.axes([0.35, 0.25, 0.15, 0.05])
ax_c = plt.axes([0.60, 0.25, 0.15, 0.05])

box_a = TextBox(ax_a, 'A: ', initial="")
box_b = TextBox(ax_b, 'B: ', initial="")
box_c = TextBox(ax_c, 'C: ', initial="")

# Botón Principal RESOLVER (Color Azul Fuerte)
ax_btn_resolver = plt.axes([0.80, 0.25, 0.15, 0.05])
btn_resolver = Button(ax_btn_resolver, 'RESOLVER', color='#2196F3', hovercolor='#64B5F6')
btn_resolver.label.set_color('white')
btn_resolver.label.set_weight('bold')
btn_resolver.on_clicked(realizar_calculo)

# Botones Inferiores
ax_btn_real = plt.axes([0.1, 0.15, 0.2, 0.06])
ax_btn_comp = plt.axes([0.35, 0.15, 0.2, 0.06])
ax_btn_clean = plt.axes([0.60, 0.15, 0.15, 0.06]) # Botón Limpiar

btn_real = Button(ax_btn_real, 'Aleatorio: Reales', color='#c8e6c9', hovercolor='#a5d6a7')
btn_comp = Button(ax_btn_comp, 'Aleatorio: Complejas', color='#ffccbc', hovercolor='#ffab91')
btn_clean = Button(ax_btn_clean, 'Limpiar', color='#e0e0e0', hovercolor='#bdbdbd')

btn_real.on_clicked(generar_reales_azar)
btn_comp.on_clicked(generar_complejas_azar)
btn_clean.on_clicked(limpiar)

plt.show()