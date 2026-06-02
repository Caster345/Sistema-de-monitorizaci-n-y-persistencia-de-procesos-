# Process Monitor & Persistence System 🚀

Este proyecto es un sistema avanzado de monitoreo de procesos y red desarrollado en Python. Fue diseñado con un enfoque en la alta disponibilidad, la resiliencia y la automatización de tareas en segundo plano, implementando una lógica de persistencia para garantizar la ejecución continua de servicios críticos.

El sistema está optimizado para funcionar de manera eficiente en entornos de recursos controlados, asegurando un consumo mínimo de CPU y memoria.

## ✨ Características Principales

* **Lógica de Persistencia Resiliente:** Implementa un mecanismo de supervisión mutua (arquitectura padre-hijo). Si un proceso crítico del sistema se interrumpe, el módulo de persistencia lo detecta y lo reinicia automáticamente.
* **Monitoreo de Red Activo:** Supervisión en tiempo real de las conexiones y el estado de la red para garantizar la conectividad del sistema.
* **Módulo de Notificaciones:** Integración con la API de Telegram para el envío automatizado de alertas y reportes de estado del sistema.
* **Registro de Eventos (Logging):** Sistema de logs detallado para auditoría de procesos, capturando anomalías, inicios y detenciones.

## 🛠️ Arquitectura y Tecnologías Utilizadas

* **Lenguaje:** Python 3.x
* **Módulos Core:** `multiprocessing`, `os`, `sys`, `subprocess` (Gestión de procesos a bajo nivel).
* **Network & API:** `requests` / `urllib` para la integración con bots de mensajería y chequeo de red.

## 📂 Estructura del Código

* `main.py`: Punto de entrada del sistema y orquestador de los hilos de ejecución.
* `persistencia.py`: Módulo encargado de la supervisión y autorrecuperación de procesos.
* `net_monitor.py`: Control de conectividad y estado de la red.
* `telegram_sender.py`: Gestión de alertas en segundo plano mediante canales remotos.
* `logger.py`: Manejo y almacenamiento local del registro de eventos del sistema.

---
Enfocado en el desarrollo de software seguro, automatización de sistemas e infraestructura ligera.
