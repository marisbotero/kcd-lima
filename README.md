# Del notebook al contenedor 🐳

> Reproducir también es cuidar.

Este mini proyecto acompaña la charla **De la experimentación a la operación**.

La historia empieza como muchos proyectos de ciencia de datos: una idea, un dataset pequeño y un experimento que funciona... pero solo en mi computador.

La pregunta de este demo es sencilla:

**¿Cómo convertimos un experimento de Machine Learning en algo que otra persona pueda ejecutar, entender y repetir?**

Para responderla, vamos a recorrer un pequeño camino desde la exploración hasta una aplicación reproducible usando Python y Docker.

---

## La historia del demo

```text
Notebook / experimento
        ↓
Código organizado
        ↓
Dependencias declaradas
        ↓
Docker
        ↓
Ejecución reproducible
```

El objetivo no es construir el modelo más complejo del mundo.

El objetivo es mostrar cómo pequeños cambios en la estructura de un proyecto pueden mejorar la colaboración, la reproducibilidad y la confianza en nuestros resultados.

---

## Estructura

```text
ml-demo-project/
  app.py
  data/churn.csv
  src/train.py
  src/predict.py
  requirements.txt
  Dockerfile
  .dockerignore
```

### ¿Qué hace cada archivo?

| Archivo            | Descripción                                   |
| ------------------ | --------------------------------------------- |
| `app.py`           | Punto de entrada del proyecto                 |
| `data/churn.csv`   | Dataset de ejemplo                            |
| `src/train.py`     | Entrenamiento del modelo                      |
| `src/predict.py`   | Predicciones                                  |
| `requirements.txt` | Dependencias del proyecto                     |
| `Dockerfile`       | Receta para construir la imagen               |
| `.dockerignore`    | Archivos que no queremos copiar al contenedor |

---

## Ejecutar localmente

Crear entorno virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instalar dependencias:

```bash
pip install -r requirements.txt
```

Entrenar el modelo:

```bash
python app.py train
```

Realizar una predicción:

```bash
python app.py predict --age 34 --monthly-charges 82 --support-tickets 3
```

---

## Ejecutar con Docker

Construir la imagen:

```bash
docker build -t notebook-al-contenedor:demo .
```

Entrenar:

```bash
docker run --rm notebook-al-contenedor:demo train
```

Predecir:

```bash
docker run --rm notebook-al-contenedor:demo predict --age 34 --monthly-charges 82 --support-tickets 3
```

---

## Lo importante de este ejercicio

* El notebook sirve para explorar.
* El código organizado sirve para repetir.
* `requirements.txt` permite compartir dependencias.
* Docker permite compartir el entorno completo.
* La misma imagen puede ejecutarse en otra máquina, en CI/CD o en una plataforma Cloud Native.

---

## ¿Y Kubernetes?

Docker nos ayuda a empaquetar.

Kubernetes aparece cuando necesitamos ejecutar y operar contenedores a escala.

En esta charla, Docker es el primer paso del viaje.

Kubernetes es la siguiente aventura.

---

## Mensaje final

Muchos proyectos de Machine Learning comienzan como una libreta de experimentos.

Con pequeñas prácticas de ingeniería podemos convertirlos en algo más fácil de compartir, mantener y ejecutar.

Porque la reproducibilidad no es solo una cuestión técnica.

**Reproducir también es cuidar.** 💙
