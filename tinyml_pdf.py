# === OPERACIÓN 03: Conoce la utilidad de TinyML ===
import tensorflow as tf
import numpy as np
print("=== OPERACIÓN 03: TINYML EN MICROCONTROLADOR ===")
# =============================================
# PASO 1: Configurar TinyML (cargar modelo .tflite)
# =============================================
print("\nPaso 1: Configurar TinyML")
print("   → Usar TensorFlow Lite para microcontroladores")
print("   → Transferir modelo_temperatura.tflite a Arduino/ESP32")

# Cargar el modelo .tflite (generado en Operación 02)
interpreter = tf.lite.Interpreter(model_path="modelo_temperatura.tflite")
interpreter.allocate_tensors()

input_details = interpreter.get_input_details()
output_details = interpreter.get_output_details()
print("   → Modelo cargado exitosamente en microcontrolador (simulado)")
# =============================================
# PASO 2: Desplegar el modelo (predicciones en tiempo real)
# =============================================
print("\nPaso 2: Desplegar el Modelo en el Microcontrolador")
print("   → Leer datos del sensor de temperatura")
print("   → Ejecutar modelo.tflite para predicción rápida")
def predecir_fahrenheit(celsius):
    input_data = np.array([[celsius]], dtype=np.float32)
    interpreter.set_tensor(input_details[0]['index'], input_data)
    interpreter.invoke()
    fahrenheit = interpreter.get_tensor(output_details[0]['index'])[0][0]
    return fahrenheit
# Simular 5 lecturas del sensor (como en almacén real)
print("   → Simulando 5 lecturas del sensor...")
for i in range(5):
    temp_c = np.random.normal(20, 5)  # Sensor: promedio 20°C
    temp_f = predecir_fahrenheit(temp_c)
    print(f"     Lectura {i+1}: {temp_c:.1f}°C → {temp_f:.1f}°F")
# =============================================
# PASO 3: Ejemplo de Configuración en Arduino (alertas)
# =============================================
print("\nPaso 3: Ejemplo de Configuración en Arduino")
print("   → Conectar sensor de temperatura")
print("   → Cargar modelo_temperatura.tflite")
print("   → Si temperatura > 25°C → Activar ventilación")
# Simular una lectura + alerta
temp_actual = np.random.normal(20, 5)
if temp_actual > 25:
    print(f"   ALERTA: Temperatura alta ({temp_actual:.1f}°C) → ¡Activar ventilador!")
else:
    print(f"   Temperatura normal: {temp_actual:.1f}°C → Todo OK")

print("\nTinyML permite predicciones en dispositivos de baja potencia.")
print("=== OPERACIÓN 03 COMPLETADA ===")