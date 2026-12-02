# PBI-12: Historial y seguimiento de compras

- Responsable propuesto: Julio Díaz y Amaru Ai-me (`drakosa1`)
- Prioridad: Media
- Estimación propuesta: 5 puntos
- Estado técnico: Implementado en `feature/cuentas-historial-constancia`; pendiente de revisión, integración y aceptación
- Issue existente: [#31](https://github.com/Oma238/optifiber-ftth-final/issues/31) (abierto)

## Historia de usuario

Como comprador autenticado, quiero consultar mis pedidos y estados.

## Criterios de aceptación

- [x] Dado un usuario autenticado, cuando consulta su historial, entonces ve solo sus propios pedidos.
- [x] Dado un cambio de estado, entonces el historial muestra el estado actualizado.

## Evidencias y trazabilidad

- `web/app.py`, `web/static/tienda.js`, `tests/test_cuentas_historial_pdf.py`.
- Dos clientes con sesiones separadas ven solo sus pedidos; el cambio de estado aparece al volver a consultar.
- Captura del pedido web y su actualización en el escritorio y en el historial: pendiente.

![Diagrama relacionado](diagramas/flujo-compra.svg)

## Definición de terminado

- [x] Criterios comprobados mediante pruebas automatizadas.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
