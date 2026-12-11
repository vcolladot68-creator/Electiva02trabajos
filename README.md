# Electiva02trabajos

Repositorio de prácticas y proyectos de la asignatura **Introducción a DevOps** del Instituto Tecnológico de las Américas (ITLA).

**Estudiante:** Vanessa Collado  
**Matrícula:** 2023-1204

---

# Proyecto: Hola Mundo con Docker y CI/CD

## 1. Descripción del proyecto

Aplicación web desarrollada con Python y Flask que muestra un mensaje de bienvenida personalizado.

El proyecto tiene como objetivo aplicar los conocimientos adquiridos durante la asignatura, implementando un proceso de integración y despliegue continuo (CI/CD) mediante Git, GitHub, GitHub Actions, Docker, Docker Hub y Render.

La aplicación se construye, prueba y publica automáticamente cuando se realizan cambios en las ramas configuradas del repositorio.

## 2. Mensaje de la aplicación

La aplicación muestra el siguiente mensaje:

**¡Hola Mundo! 🇩🇴**

**Les manda un saludo Vanessa Collado desde RD.**

Mi primera aplicación web con Docker.

## 3. Tecnologías utilizadas

- Python 3.12.
- Flask 3.1.3.
- Unittest (pruebas unitarias).
- Docker.
- Docker Hub.
- Git y GitHub.
- GitHub Actions.
- Docker Buildx.
- Render.

## 4. Estructura del proyecto

```text
Electiva02trabajos/
│
├── .github/
│   └── workflows/
│       ├── alerta.yml
│       └── devops.yml
│
├── HolaMundo-DevOps/
│   ├── tests/
│   │   └── test_app.py
│   ├── app.py
│   ├── Dockerfile
│   └── requirements.txt
│
├── Practica-6-Servidor-web-Nginx-con-Docker/
│
├── hola.js
├── index.html
├── .gitignore
└── README.md
```

## 5. Instalación y ejecución local

### Requisitos previos

- Python 3.12 o superior.
- Docker Desktop.
- Git.

### Clonar el repositorio

```bash
git clone https://github.com/vcolladot68-creator/Electiva02trabajos.git
```

Entrar en la carpeta del proyecto:

```bash
cd Electiva02trabajos/HolaMundo-DevOps
```

### Instalar las dependencias

```bash
python -m pip install -r requirements.txt
```

### Ejecutar la aplicación

```bash
python app.py
```

Abrir en el navegador:

http://localhost:5000

## 6. Pruebas unitarias

Se implementaron pruebas unitarias utilizando el módulo `unittest` de Python.

Las pruebas verifican el funcionamiento de la página principal y la presencia del contenido esperado.

### Casos de prueba implementados

| Caso | Descripción | Resultado |
|---|---|---|
| 1 | Verificar que la página principal responda con código HTTP 200. | Exitoso |
| 2 | Comprobar que aparezca el mensaje ¡Hola Mundo! | Exitoso |
| 3 | Comprobar que aparezca el nombre Vanessa Collado. | Exitoso |
| 4 | Comprobar que aparezca el saludo desde RD. | Exitoso |

### Ejecutar las pruebas

Desde la carpeta `HolaMundo-DevOps`:

```bash
python -m unittest discover -s tests -v
```

**Resultado obtenido:**

- Pruebas ejecutadas: 4.
- Pruebas aprobadas: 4.
- Pruebas fallidas: 0.
- Estado: OK.

Las cuatro pruebas fueron ejecutadas correctamente en el entorno local.

## 7. Contenerización con Docker

Se creó un archivo `Dockerfile` para construir una imagen de la aplicación utilizando Python 3.12.

### Construir la imagen

Desde la carpeta principal del repositorio:

```bash
docker build -t hola-mundo-prueba ./HolaMundo-DevOps
```

### Ejecutar el contenedor

```bash
docker run --rm -p 5001:5000 hola-mundo-prueba
```

Abrir en el navegador:

http://localhost:5001

Se utiliza el puerto local 5001 para evitar conflictos si el puerto 5000 ya está ocupado.

## 8. Publicación en Docker Hub

La imagen de Docker se publica automáticamente en Docker Hub mediante GitHub Actions.

**Repositorio de la imagen:**

[vcolladot68/hola-mundo-devopsvc20231204](https://hub.docker.com/r/vcolladot68/hola-mundo-devopsvc20231204)

**Etiqueta publicada:** `latest`

Para descargar la imagen:

```bash
docker pull vcolladot68/hola-mundo-devopsvc20231204:latest
```

## 9. Integración y despliegue continuo (CI/CD)

Se configuró el archivo:

`.github/workflows/devops.yml`

Este workflow automatiza el proceso de integración y despliegue continuo cada vez que se realiza un `push` a las ramas `main` y `feature/hola-mundo-github-actions`.

También permite ejecutar el proceso manualmente mediante `workflow_dispatch`.

### Etapas del pipeline

1. Descargar el código del repositorio utilizando GitHub Actions.
2. Configurar Python 3.12.
3. Instalar las dependencias declaradas en `requirements.txt`.
4. Ejecutar las cuatro pruebas unitarias.
5. Iniciar sesión en Docker Hub mediante secretos de GitHub.
6. Configurar Docker Buildx.
7. Construir la imagen Docker.
8. Publicar la imagen en Docker Hub.
9. Solicitar el despliegue en Render cuando el workflow se ejecuta desde la rama `main`.

**Control de calidad:** si la instalación de dependencias o las pruebas unitarias fallan, el proceso se detiene y no continúa con la publicación de la imagen.

### Secretos configurados en GitHub

Para proteger las credenciales se utilizan los siguientes secretos:

- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`
- `RENDER_DEPLOY_HOOK_URL`

Los valores de estos secretos son privados y no deben publicarse en el repositorio.

### Resultado de GitHub Actions

Se verificó la ejecución del workflow:

**DevOps - Build and Deploy #6**

- Rama: `main`.
- Commit: `8f1ae41`.
- Estado: Completed successfully.

[Consultar ejecución del pipeline en GitHub Actions](https://github.com/vcolladot68-creator/Electiva02trabajos/actions/runs/48808323811)

## 10. Aplicación desplegada en producción

La aplicación se encuentra publicada en Render y puede consultarse mediante el siguiente enlace:

**URL de producción:**

https://hola-mundo-vanessa.onrender.com

El despliegue se solicita automáticamente mediante el Deploy Hook configurado en GitHub Actions cuando se ejecuta el workflow desde la rama principal.

## 11. Enlaces del proyecto

| Recurso | Enlace |
|---|---|
| Repositorio GitHub | https://github.com/vcolladot68-creator/Electiva02trabajos |
| Aplicación en producción | https://hola-mundo-vanessa.onrender.com |
| Imagen Docker Hub | https://hub.docker.com/r/vcolladot68/hola-mundo-devopsvc20231204 |
| GitHub Actions | https://github.com/vcolladot68-creator/Electiva02trabajos/actions/workflows/devops.yml |
| Pull Request #9 | https://github.com/vcolladot68-creator/Electiva02trabajos/pull/9 |

## 12. Otras prácticas del repositorio

Este repositorio también contiene ejercicios y proyectos desarrollados durante la asignatura, entre ellos:

- Práctica 6: configuración de un servidor web Nginx utilizando Docker.
- Ejercicios de Git y GitHub.
- Ejercicios de desarrollo web.

## 13. Conclusión

Mediante esta práctica pude integrar diferentes herramientas y tecnologías fundamentales de DevOps para desarrollar y publicar una aplicación web.

Se implementó una aplicación con Python y Flask, se creó su imagen utilizando Docker y se desarrollaron cuatro pruebas unitarias para verificar su funcionamiento.

Además, se configuró GitHub Actions para automatizar la instalación de dependencias, la ejecución de las pruebas, la construcción y publicación de la imagen en Docker Hub y la solicitud de despliegue en Render.

Esta experiencia me permitió comprender mejor la importancia de la automatización, la integración continua y el despliegue continuo dentro del ciclo de desarrollo de software.

**Desarrollado por Vanessa Collado.**  
Instituto Tecnológico de las Américas (ITLA).
