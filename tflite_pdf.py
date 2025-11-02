# === OPERACIÓN 02: Conoce la utilidad de TensorFlow Lite ===
# CÓDIGO EXACTO DEL PDF (pág. 70) + GRÁFICO DE PÉRDIDA (pág. 71)

import tensorflow as tf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("=== INICIANDO ENTRENAMIENTO DEL MODELO ===")

# === PASO 2: ENTRENAMIENTO DEL MODELO (pág. 70) ===
# Crear datos de ejemplo
datos = {'Celsius': np.arange(0, 100, 10), 'Fahrenheit': np.arange(32, 212, 18)}
df = pd.DataFrame(datos)

X_train = df['Celsius']
y_train = df['Fahrenheit']

# Crear el modelo
model = tf.keras.Sequential()
model.add(tf.keras.layers.Dense(units=1, input_shape=[1]))

model.compile(optimizer='adam', loss='mean_squared_error')

# ENTRENAR Y GUARDAR HISTORIAL
history = model.fit(X_train, y_train, epochs=500, verbose=1)

# === GRÁFICO DE PÉRDIDA (pág. 71) ===
plt.figure(figsize=(10, 6))
plt.plot(history.history['loss'])
plt.title('Progreso de Pérdida durante Entrenamiento del Modelo')
plt.xlabel('Epoch')
plt.ylabel('Training Loss')
plt.grid(True)
plt.savefig('grafico_perdida.png', dpi=150, bbox_inches='tight')
plt.close()
print("Gráfico guardado: grafico_perdida.png")

# === PASO 3: CONVERTIR A TENSORFLOW LITE (pág. 70) ===
# Guardar el modelo
model.save("modelo_temperatura.h5")
print("Modelo guardado: modelo_temperatura.h5")

# Convertir a TensorFlow Lite
converter = tf.lite.TFLiteConverter.from_keras_model(model)
tflite_model = converter.convert()

# Guardar el modelo convertido
with open('modelo_temperatura.tflite', 'wb') as f:
    f.write(tflite_model)

print("Modelo TinyML listo: modelo_temperatura.tflite")
print("=== OPERACIÓN 02 COMPLETADA ===")