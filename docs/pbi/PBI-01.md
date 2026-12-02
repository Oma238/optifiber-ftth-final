# PBI-01: Cotizaciones y descuentos

- Responsable propuesto: Kevin Llerena (`72184510-ai`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: Implementado; Issue #1 abierto
- Issue existente: #1

## Historia de usuario

Como administrador, quiero calcular importes y descuentos para cotizar correctamente.

## Criterios de aceptación

- [ ] Dado un precio y cantidad válidos, cuando calculo el subtotal, entonces obtengo precio × cantidad redondeado a dos decimales.
- [ ] Dado un subtotal desde S/ 1500, cuando cotizo, entonces se aplica 5 % de descuento.
- [ ] Dado un precio NaN o infinito, cuando registro un producto, entonces se rechaza.

## Evidencias y trazabilidad

- tests/test_dominio.py; tests/test_repositorios.py
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/15

![Diagrama relacionado](diagramas/flujo-compra.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
