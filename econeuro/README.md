# EcoNeuro BCI Studio v0.1

Prototipo de investigación de Fundación Ecopiensa Evolution. Exclusivamente señales sintéticas, sin uso clínico ni control físico.

## Windows
Python 3.14, BrainFlow 5.24.0, NumPy 2.5.5 (versiones verificadas en la prueba local del 10 de diciembre de 2026).

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe EcoNeuro.py
```

La prueba local registró 16 canales EEG, 250 Hz y 1248 muestras en cinco segundos. La interfaz gráfica v0.1 se abrió y mostró señales simuladas. Esta copia se reconstruye del código compartido en la conversación; no se ha comparado con los bytes del archivo local ni probado nuevamente.

BCI2000 v3.6 x64: lanzador recuperado localmente; experimento completo pendiente. No se redistribuyen sus binarios. ADS1299, Rust, LSL y conexión 3D: pendientes de validación. No conectar electrodos a personas ni accionar prótesis reales con este prototipo.

Dependencias externas: https://github.com/brainflow-dev/brainflow y https://numpy.org/. No se incluyen datos personales, registros EEG reales ni credenciales. Licencia del código propio pendiente de decisión institucional.
