# === OPERACIÓN 01: Conoce y crea aplicaciones Python usando OpenCV ===

import numpy as np
import matplotlib.pyplot as plt
import cv2
# Paso 2: Captura de Temperatura
# Simular datos de temperatura con valores aleatorios
temperatura = np.random.normal(loc=20, scale=5, size=100)
# Visualización en gráfico
plt.plot(temperatura, label='Temperatura (°C)')
plt.xlabel('Tiempo')
plt.ylabel('Temperatura')
plt.legend()
plt.title('Visualización en gráfico')
plt.savefig('grafico_temperatura.png')  # Guardar en vez de plt.show()
plt.close()
# Paso 3: Mostrar Alertas en Tiempo Real
# Visualizar alertas en OpenCV cuando la temperatura exceda los límites.
for temp in temperatura:
    alert_msg = "Alerta: Temperatura Excesiva!" if temp > 25 else "Temperatura Normal"
    print(f"Temperatura actual: {temp:.1f}°C - {alert_msg}")
