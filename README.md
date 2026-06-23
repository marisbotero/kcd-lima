# ML demo project: del notebook al contenedor

Este mini proyecto acompana la pagina **De la experimentacion a la operacion**.
La idea es mostrar como una exploracion de Machine Learning puede convertirse en
un artefacto reproducible usando una estructura pequena y Docker.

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

## Ejecutar localmente

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py train
python app.py predict --age 34 --monthly-charges 82 --support-tickets 3
```

## Ejecutar con Docker

```bash
docker build -t notebook-al-contenedor:demo .
docker run --rm notebook-al-contenedor:demo train
docker run --rm notebook-al-contenedor:demo predict --age 34 --monthly-charges 82 --support-tickets 3
```

## Mensaje para la charla

- El notebook sirve para experimentar.
- El codigo en `src/` sirve para repetir.
- `requirements.txt` declara que dependencias viajan con nosotras.
- El `Dockerfile` mete el proyecto en una cajita reproducible.
- La imagen Docker puede viajar a otra maquina, CI o una plataforma Cloud Native.

Frase guia:

> Reproducir tambien es cuidar.
