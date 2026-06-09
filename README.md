# PEC 4: Análisis de Datos de LaLiga de las temporadas 1995-2025

Este proyecto contiene la resolución de la PEC 4. Incluye funciones para el análisis de datos de los partidos de la Liga entre las temporadas 1995 y 2025 y la generación de gráficos estadísticos automatizados, pruebas unitarias y un sistema de ejecución en cascada a través de la terminal.

---

## Estructura del Proyecto

El proyecto está organizado de la siguiente manera:

```text
PEC_4/
│
├── doc/                    # Documentación técnica del proyecto en Markdown (.md)
│   ├── main.md
│   ├── ex1.md
│   ├── ex2.md
│   ├── ex3.md
│   ├── ex4.md
│   ├── ex5.md
│   ├── ex6.md
│   └── ex7.md
│
├── src/                    # Código fuente del proyecto
│   ├── exercises/          # Módulos individuales de cada ejercicio (ex1.py a ex7.py)
│   │    ├── ex1.py
│   │    ├── ex2.py
│   │    ├── ex3.py
│   │    ├── ex4.py
│   │    ├── ex5.py
│   │    ├── ex6.py
│   │    └── ex7.py 
│   ├── img/                # Gráficos generados
│   ├── config.py           # Configuración global (rutas de archivos, nombre, fecha)
│   └── main.py             # Script principal y punto de entrada de la aplicación
│
├── tests/                  # Pruebas unitarias automatizadas
│   └── test_ex6.py
│
├── screenshots/
├── .gitignore              # Instrucciones de uso e instalación (Este archivo)
├── README.md
├── LICENSE.txt    
├── requirements.txt        # Documento de requirements para la instalación de todos los modulos necesarios
└── .venv/                  # Entorno virtual de Python

```
---
## Instalación y requisitos

Abrir el proyecto en tu entorno local asegurandote de que la carpeta raiz es PEC_4.<br>
Instalar las dependencias con requirements.txt

````python
$pip install -r requirements.txt
````
---

## Instrucciones de Ejecución

Este proyecto tiene diferentes formas de ejecución.

### Ejecutar el archivo completo
````python
python main.py
````

### Ejecutar el archivo hasta un ejercicio concreto

El argumento en consola -ex permite ejecutar el archivo en cascada hasta un ejercicio concreto
````python
python main.py -ex 4
````

### Ver menu de ayuda

El argumento -h/--help abre el menu de ayuda
````python
python main.py -h
````

## Ejecución de Test Unitario

Este proyecto tiene pruebas de validación de forma aislada para las funciones.<br>
En la carpeta screenshots se encuentra el resultado del Test.
````python
python -m unittest  tests.test_ex6
````

## Comprobación de Análisis estático (linting)
Se ha ejecutado un análisis estático para cada archivo de este proyecto con pylint. <br>
Los resultados de este análisis se pueden encontrar en la carpeta de screenshots.
````python
$env:PYTHONPATH="src"; pylint src/main.py
````
## Subir archivo a gitHub

### Iniciamos repositorio
````
git init
git branch -M main
````
### Guardamos los archivos

````
git add .

````
### Nos identificamos

````
git config user.email "you@example.com"
git config user.name "Your Name"

````
### Vinculamos con gitHub
````
git remote add origin https://github.com/Dantoro03/PEC_4.git
git push -u origin main

````
## Generar de Documentación

La documentación de este proyecto se encuentra en la carpeta doc y  se ha creado con el modulo pydoc
````python
$env:PYTHONPATH="../src";python -m pydoc main > main.pd 
````

## Autor y Fecha

#### Autor: Daniel Toro
#### Fecha: Junio de 2026