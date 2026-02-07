import matplotlib.pyplot as plt
from matplotlib.widgets import TextBox, Button
import numpy as np
import math

# --- CONFIGURACIÓN INICIAL DE LA VENTANA ---
fig, ax = plt.subplots(figsize=(10, 7))
plt.subplots_adjust(bottom=0.45) # Dejamos espacio abajo para tantos controles

# Inicialización de gráficas vacías
linea_temp, = ax.plot([], [], 'b-', linewidth=2.5, label='Temp. Objeto')
linea_amb, = ax.plot([], [], 'r--', linewidth=1.5, label='Temp. Ambiente')

# Decoración
ax.set_title("Ley de Enfriamiento de Newton (Modelo Exponencial)", fontsize=14, fontweight='bold')
ax.set_xlabel("Tiempo (minutos)")
ax.set_ylabel("Temperatura (°C)")
ax.grid(True, linestyle='--', alpha=0.6)
ax.legend(loc='best')
ax.set_xlim(0, 10)
ax.set_ylim(0, 100)

# Caja de Texto para Resultados e Interpretación
# La colocamos flotando en el centro para que se vea bien al inicio
texto_resultado = ax.text(0.5, 0.5, "Ingrese parámetros y presione 'SIMULAR'", transform=ax.transAxes, ha='center', va='center', fontsize=11, color='#333333', bbox=dict(boxstyle="round", facecolor="white", edgecolor="#cccccc", alpha=0.9))

# --- LÓGICA DEL MODELO ---
def simular(event):
    try:
        # 1. Obtener datos de las cajas
        val_tamb = box_tamb.text
        val_t0 = box_t0.text
        val_k = box_k.text
        val_tf = box_tf.text

        # Validación de campos vacíos
        if not val_tamb or not val_t0 or not val_k or not val_tf:
            mostrar_error("Error: Faltan datos por llenar.")
            return

        Tamb = float(val_tamb)
        T0 = float(val_t0)
        k = float(val_k)
        tf = float(val_tf)

        # 2. Validaciones Lógicas
        if tf <= 0:
            mostrar_error("Error: El tiempo debe ser mayor a 0.")
            return
        
        # 3. Solución Analítica de la Ecuación Diferencial
        # T(t) = Tamb + (T0 - Tamb) * e^(-kt)
        t = np.linspace(0, tf, 200)
        T = Tamb + (T0 - Tamb) * np.exp(-k * t)

        # 4. Actualizar Gráfica
        linea_temp.set_data(t, T)
        linea_amb.set_data(t, [Tamb]*len(t)) # Línea constante

        # Ajustar escalas automáticamente
        ax.set_xlim(0, tf)
        min_y = min(Tamb, T0) - 5
        max_y = max(Tamb, T0) + 5
        ax.set_ylim(min_y, max_y)

        # 5. Interpretación Automática
        T_final = T[-1]
        diferencia = abs(T_final - Tamb)
        
        msg = (f"RESULTADOS:\n"
               f"Temp. Inicial: {T0:.1f} °C\n"
               f"Temp. Final: {T_final:.1f} °C\n"
               f"Tiempo: {tf} min\n\n"
               f"INTERPRETACIÓN:\n")
        
        if diferencia < 0.5:
            msg += "El objeto ha alcanzado el equilibrio térmico\n(Igualó la temp. ambiente)."
            color_texto = 'green'
        else:
            msg += "El objeto sigue cambiando su temperatura\nactivamente (No hay equilibrio aún)."
            color_texto = 'black'

        # Actualizar texto de resultado en una esquina para no tapar
        texto_resultado.set_position((0.02, 0.95)) # Arriba a la izquierda
        texto_resultado.set_ha('left')
        texto_resultado.set_va('top')
        texto_resultado.set_text(msg)
        texto_resultado.set_color(color_texto)
        
        plt.draw()

    except ValueError:
        mostrar_error("Error: Ingrese solo números válidos.")

def mostrar_error(msg):
    texto_resultado.set_position((0.5, 0.5))
    texto_resultado.set_ha('center')
    texto_resultado.set_text(msg)
    texto_resultado.set_color('red')
    linea_temp.set_data([], [])
    linea_amb.set_data([], [])
    plt.draw()

# --- EJEMPLOS PREDEFINIDOS ---
def ej_cafe(event):
    actualizar_inputs(20, 90, 0.05, 60)
    simular(None)

def ej_soda(event):
    actualizar_inputs(35, 4, 0.1, 40)
    simular(None)

def limpiar(event):
    box_tamb.set_val("")
    box_t0.set_val("")
    box_k.set_val("")
    box_tf.set_val("")
    mostrar_error("Ingrese parámetros y presione 'SIMULAR'")
    texto_resultado.set_color('gray')
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 100)

def actualizar_inputs(tamb, t0, k, tf):
    # Truco para actualizar sin disparar eventos extraños
    box_tamb.eventson = False
    box_t0.eventson = False
    box_k.eventson = False
    box_tf.eventson = False
    
    box_tamb.set_val(str(tamb))
    box_t0.set_val(str(t0))
    box_k.set_val(str(k))
    box_tf.set_val(str(tf))
    
    box_tamb.eventson = True
    box_t0.eventson = True
    box_k.eventson = True
    box_tf.eventson = True

# --- DISEÑO DE CONTROLES (LAYOUT) ---
# Colores
color_cajas = '0.95'
color_hover = '0.90'

# Fila 1: Temperaturas
ax_tamb = plt.axes([0.15, 0.30, 0.25, 0.05])
ax_t0 = plt.axes([0.60, 0.30, 0.25, 0.05])
box_tamb = TextBox(ax_tamb, 'T. Amb: ', color=color_cajas, hovercolor=color_hover)
box_t0 = TextBox(ax_t0, 'T. Ini: ', color=color_cajas, hovercolor=color_hover)

# Fila 2: Constante y Tiempo
ax_k = plt.axes([0.15, 0.20, 0.25, 0.05])
ax_tf = plt.axes([0.60, 0.20, 0.25, 0.05])
box_k = TextBox(ax_k, 'Const k: ', color=color_cajas, hovercolor=color_hover)
box_tf = TextBox(ax_tf, 'Tiempo: ', color=color_cajas, hovercolor=color_hover)

# Botón Principal SIMULAR
ax_btn_sim = plt.axes([0.35, 0.10, 0.30, 0.06])
btn_sim = Button(ax_btn_sim, 'SIMULAR', color='#4CAF50', hovercolor='#45a049')
btn_sim.label.set_color('white')
btn_sim.label.set_weight('bold')
btn_sim.on_clicked(simular)

# Botones Extra
ax_cafe = plt.axes([0.10, 0.03, 0.20, 0.05])
ax_soda = plt.axes([0.35, 0.03, 0.20, 0.05])
ax_clean = plt.axes([0.70, 0.03, 0.20, 0.05])

btn_cafe = Button(ax_cafe, 'Ej. Café', color='#ffe0b2', hovercolor='#ffcc80')
btn_soda = Button(ax_soda, 'Ej. Soda', color='#b3e5fc', hovercolor='#81d4fa')
btn_clean = Button(ax_clean, 'Limpiar', color='#e0e0e0', hovercolor='#bdbdbd')

btn_cafe.on_clicked(ej_cafe)
btn_soda.on_clicked(ej_soda)
btn_clean.on_clicked(limpiar)

plt.show()