# PBI-13: Comprobante descargable PDF

- Responsable propuesto: Julio Díaz (`drakosa1`)
- Prioridad: Media
- Estimación propuesta: 3 puntos
- Estado técnico: Implementado en `feature/cuentas-historial-constancia`; pendiente de revisión, integración y aceptación
- Issue existente: [#32](https://github.com/Oma238/optifiber-ftth-final/issues/32) (abierto)

## Historia de usuario

Como comprador, quiero descargar una constancia de mi pedido para conservar su referencia.

## Criterios de aceptación

- [x] Dado un pedido válido y acceso autorizado, entonces se genera un PDF con líneas, total y referencia.
- [x] Dado un pedido de demostración, entonces el documento indica que no es comprobante fiscal ni confirma un pago real.

## Evidencias y trazabilidad

- `web/app.py`, `tests/test_cuentas_historial_pdf.py`.
- El PDF se entrega solo a la cuenta dueña; una sesión ajena recibe 404 y una sesión anónima 401.
- Captura del PDF descargado y validación por el PO: pendientes.

![Diagrama relacionado](diagramas/flujo-compra.svg)

## Definición de terminado

- [x] Criterios comprobados mediante pruebas automatizadas.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
