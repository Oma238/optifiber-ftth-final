# PBI-09: QA, Docker e integración continua

- Responsable propuesto: Julio Díaz (`drakosa1`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: CI aprobado; Issue #9 abierto
- Issue existente: #9

## Historia de usuario

Como equipo, queremos detectar errores automáticamente antes de integrar cambios.

## Criterios de aceptación

- [ ] Dado un PR, cuando ejecuta CI, entonces Ruff y pytest deben aprobar.
- [ ] Dada la imagen Docker, cuando se inicia el servicio, entonces el chequeo de salud y persistencia pasan.
- [ ] Dado el pipeline, entonces se consulta evidencia del commit probado.

## Evidencias y trazabilidad

- https://github.com/Oma238/optifiber-ftth-final/actions/runs/46821030735 | https://github.com/Oma238/optifiber-ftth-final/actions/runs/46821030822
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/18

![Diagrama relacionado](diagramas/arquitectura.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
