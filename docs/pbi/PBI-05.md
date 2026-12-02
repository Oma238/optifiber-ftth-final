# PBI-05: Carrito y validación de stock

- Responsable propuesto: Kevin Llerena (`72184510-ai`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: Implementado
- Issue existente: [#26](https://github.com/Oma238/optifiber-ftth-final/issues/26) (abierto)

## Historia de usuario

Como comprador, quiero gestionar las cantidades de mi carrito y ver el total correcto.

## Criterios de aceptación

- [ ] Dado stock insuficiente, cuando cotizo, entonces se rechaza la cantidad.
- [ ] Dado una cantidad no entera o inválida, cuando se envía al backend, entonces se devuelve un error.
- [ ] Dado que cambia el precio, cuando confirmo, entonces debo revisar el total actualizado.

## Evidencias y trazabilidad

- tests/test_web_tienda.py; src/infraestructura/tienda.py
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/20

![Diagrama relacionado](diagramas/flujo-compra.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
