# Planificación del cierre del proyecto

## Equipo de trabajo

| Integrante | Rol | GitHub |
|---|---|---|
| Omar Huallpayunca Carrión | Git Master / Product Owner / Scrum Master | Oma238 |
| Kevin Llerena Fernández | Lead Backend Engineer | 72184510-ai |
| Amaru Ai-me Yunguri | Database & ORM Specialist | 60456113-ops |
| Julio Díaz Ttito | DevOps & QA / Frontend UX/UI | drakosa1 |

## Actividades del cierre

| Actividad | Responsable | Resultado esperado |
|---|---|---|
| Organización del backlog | Omar | Issues y PBI vinculados |
| Corrección del CI | Julio | Pipeline aprobado |
| Validaciones de negocio | Kevin | Pruebas de regresión aprobadas |
| Modelo y persistencia | Amaru | ERD y persistencia comprobada |
| Docker e interfaz | Julio | Aplicación ejecutable y documentada |
| Integración final | Omar | Release del proyecto |

## Matriz de responsabilidades

R: Responsable, A: Aprueba, C: Consultado.

| PBI | Omar | Kevin | Amaru | Julio |
|---|---|---|---|---|
| PBI-01 Cotización | A | R | C | C |
| PBI-02 Persistencia | A | C | R | C |
| PBI-03 Interfaz | A | C | C | R |

## Recursos

- Python 3.12
- SQLAlchemy y SQLite
- CustomTkinter
- pytest y pytest-bdd
- Ruff
- Git y GitHub
- Docker y Docker Compose
- Computadoras del equipo

## Riesgos

| Riesgo | Impacto | Respuesta | Responsable |
|---|---|---|---|
| Fallos del pipeline | Alto | Ejecutar Ruff y pytest antes del PR | Julio |
| Pérdida de datos al reiniciar | Alto | Configurar y verificar el volumen Docker | Amaru y Julio |
| Conflictos de integración | Medio | Revisar cambios mediante PR | Omar |
| Inconsistencia de reglas de negocio | Alto | Aplicar pruebas de regresión | Kevin |

## Estrategia de integración

Cada actividad se desarrolla en una rama independiente.

Los cambios se integran mediante Pull Request hacia develop.
Después de superar las pruebas y revisiones, se publica
el incremento en main mediante una integración final.
## Tablero y Milestone de cierre

- Tablero GitHub Projects: https://github.com/users/drakosa1/projects/1 (tablero externo al propietario del repositorio)
- Milestone: https://github.com/Oma238/optifiber-ftth-final/milestone/1
- Fecha acordada de entrega: 2026-12-02
- Seguimiento: Issues #1, #9 y #22–#32 incorporados al tablero y al Milestone.
- Estados de seguimiento: pendiente, en desarrollo, en revisión, validación y evidencias, terminado.
- Responsable de coordinación y cierre: Omar Huallpayunca Carrión.
