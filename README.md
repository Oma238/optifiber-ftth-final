# OptiFiber FTTH - Instructivo de Trabajo Colaborativo N° 04

## Empresa: OPTIFIBER · venta de productos FTTH

### Integrantes y Roles

| Integrante | Rol principal | GitHub sugerido | Responsabilidad |
|---|---|---|---|
| **Huallpayunca Carrion Omar Sebastian** | Git Master + Product Owner / Scrum Master |  | Repositorio, ramas, PBI, revisión de PR, merges y coordinación del informe. |0.0|
| **Kevin Jesus Llerena Fernandez** | Lead Backend Engineer |  | Reglas de negocio puras en , servicios de totales/descuento/stock y capa de repositorios. |
| **Amaru Josue Ai-me Yunguri** | Database & ORM Specialist |  | ERD, modelos ORM, claves foráneas, relaciones 1:N y N:M, reglas de cascada y restricciones. |
| **Julio Cesar Diaz Tito** | DevOps & QA Engineer + Frontend/UX/UI Engineer |  | Fixture , suite pytest, Ruff, GitHub Actions, pantallas CustomTkinter, tema oscuro y evidencias del informe. |

## Cómo ejecutar con Docker

```bash
docker compose --profile pruebas run --rm pruebas
```

Para abrir la ventana local sin contenedor:

```bash
python src/main.py
```

### Ejecutar la interfaz dentro de Docker

```bash
docker compose up -d --build --wait --wait-timeout 90
```

Abre http://localhost:6080/vnc.html y pulsa Connect. La interfaz de escritorio
se muestra mediante noVNC y el acceso se publica solamente en localhost.

La base SQLite se almacena en el volumen persistente `optifiber_data`.

```bash
docker compose down
docker compose up -d --wait --wait-timeout 90
```

El volumen se conserva con estos comandos. Consulta la
[guía de ejecución y persistencia](docs/GUI_DOCKER.md).
