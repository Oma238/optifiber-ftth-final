# PBI-03: Interfaz administrativa

- Responsable propuesto: Julio Díaz (`drakosa1`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: Implementado; verificar visualmente
- Issue existente: [#24](https://github.com/Oma238/optifiber-ftth-final/issues/24) (abierto)

## Historia de usuario

Como administrador, quiero gestionar clientes, catálogo, pedidos y reportes en escritorio.

## Criterios de aceptación

- [ ] Dado un campo obligatorio vacío, cuando intento guardar, entonces se muestra una alerta.
- [ ] Dado un precio no numérico, cuando intento guardar, entonces no se registra el producto.
- [ ] Dado un pedido, cuando lo abro, entonces puedo revisar sus detalles.

## Evidencias y trazabilidad

- tests/test_gui_clientes.py; tests/test_gui_numerico.py; docs/wireframes/optifiber.svg
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/13

![Diagrama relacionado](diagramas/arquitectura.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
