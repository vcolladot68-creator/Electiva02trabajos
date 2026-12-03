\# Electiva02trabajos



Repositorio de prácticas y proyectos de la asignatura \*\*Introducción a DevOps\*\* del Instituto Tecnológico de las Américas (ITLA).



\*\*Estudiante:\*\* Vanessa Collado  

\*\*Matrícula:\*\* 2023-1204



\---



\## Proyecto: Hola Mundo con Docker y CI/CD



Aplicación web desarrollada con Python y Flask que muestra un mensaje de bienvenida. El proyecto implementa un flujo de integración y despliegue continuo (CI/CD) utilizando Docker, GitHub Actions, Docker Hub y Render.



\### Mensaje de la aplicación



\# ¡Hola Mundo! 🇩🇴



\## Les manda un saludo Vanessa Collado desde RD



Mi primera aplicación web con Docker.



\### Tecnologías utilizadas



\- Python 3.12

\- Flask 3.1.3

\- Docker

\- Docker Hub

\- Git y GitHub

\- GitHub Actions

\- Render



\### Estructura del proyecto



```text

Electiva02trabajos/

├── .github/

│   └── workflows/

│       ├── alerta.yml

│       └── devops.yml

├── HolaMundo-DevOps/

│   ├── app.py

│   ├── Dockerfile

│   └── requirements.txt

├── Practica-6-Servidor-web-Nginx-con-Docker/

├── hola.js

├── index.html

└── README.md

```



\### Ejecutar la aplicación localmente



1\. Construir la imagen Docker:



```powershell

docker build -t hola-mundo-prueba .\\HolaMundo-DevOps

```



2\. Ejecutar el contenedor:



```powershell

docker run --rm -p 5001:5000 hola-mundo-prueba

```



3\. Abrir en el navegador:



http://localhost:5001



Se utiliza el puerto local 5001 para evitar conflictos si el puerto 5000 ya está ocupado.



\### Imagen publicada en Docker Hub



La imagen de Docker está disponible públicamente:



\[vcolladot68/hola-mundo-devopsvc20231204](https://hub.docker.com/r/vcolladot68/hola-mundo-devopsvc20231204)



\### Integración y despliegue continuo (CI/CD)



El archivo `.github/workflows/devops.yml` automatiza las siguientes tareas:



1\. Descargar el código del repositorio.

2\. Iniciar sesión en Docker Hub utilizando secretos de GitHub.

3\. Configurar Docker Buildx.

4\. Construir la imagen Docker.

5\. Publicar la imagen en Docker Hub.

6\. Solicitar el despliegue en Render cuando se ejecuta desde la rama `main`.



Los secretos configurados en GitHub Actions son:



\- `DOCKERHUB\_USERNAME`

\- `DOCKERHUB\_TOKEN`

\- `RENDER\_DEPLOY\_HOOK\_URL`



\*\*Nota:\*\* Los valores de estos secretos son privados y no deben publicarse en el repositorio.



\### Aplicación desplegada en Render



La aplicación está disponible públicamente en:



https://hola-mundo-vanessa.onrender.com/



\### Repositorio y evidencias



\- \[Repositorio en GitHub](https://github.com/vcolladot68-creator/Electiva02trabajos)

\- \[Pull Request #9](https://github.com/vcolladot68-creator/Electiva02trabajos/pull/9)

\- \[GitHub Actions](https://github.com/vcolladot68-creator/Electiva02trabajos/actions/workflows/devops.yml)



\### Conclusión



Esta práctica permitió aplicar conceptos fundamentales de DevOps mediante la creación de una aplicación web, su contenerización con Docker, la automatización del proceso de construcción y publicación con GitHub Actions y su despliegue en Render.

