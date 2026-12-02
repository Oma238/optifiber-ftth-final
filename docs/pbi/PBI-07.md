# PBI-07: Métodos de pago de demostración

- Responsable propuesto: Kevin Llerena y Julio Díaz (`72184510-ai`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: Demostración implementada; no hay cobro real
- Issue existente: [#28](https://github.com/Oma238/optifiber-ftth-final/issues/28) (abierto)

## Historia de usuario

Como comprador, quiero elegir un método de pago y recibir una referencia de pedido.

## Criterios de aceptación

- [ ] Dado un método permitido, cuando registro el pedido, entonces recibo una referencia DEMO única.
- [ ] Dado un método no permitido, cuando envío la solicitud, entonces se rechaza.
- [ ] Dado un pago simulado, entonces el pedido permanece PENDIENTE hasta confirmación administrativa. No se solicitan credenciales bancarias.

## Evidencias y trazabilidad

- tests/test_web_tienda.py; web/app.py; web/README.md
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/20

![Diagrama relacionado](diagramas/flujo-compra.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
