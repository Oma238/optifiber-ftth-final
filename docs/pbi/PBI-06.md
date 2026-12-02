# PBI-06: Registro de pedidos web

- Responsable propuesto: Amaru Ai-me (`60456113-ops`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: Implementado
- Issue existente: [#27](https://github.com/Oma238/optifiber-ftth-final/issues/27) (abierto)

## Historia de usuario

Como comprador, quiero registrar mi pedido con datos de contacto y un identificador.

## Criterios de aceptación

- [ ] Dado un carrito válido y datos ficticios completos, cuando confirmo, entonces se crea un pedido PENDIENTE.
- [ ] Dado un DNI/RUC incorrecto, cuando confirmo, entonces se rechaza.
- [ ] Dado un pedido confirmado, entonces se reserva stock y la compra persiste.

## Evidencias y trazabilidad

- tests/test_web_tienda.py; src/infraestructura/tienda.py
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/20

![Diagrama relacionado](diagramas/modelo-datos.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
