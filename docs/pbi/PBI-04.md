# PBI-04: Catálogo web B2C

- Responsable propuesto: Julio Díaz (`drakosa1`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: Implementado; verificar visualmente
- Issue existente: [#25](https://github.com/Oma238/optifiber-ftth-final/issues/25) (abierto)

## Historia de usuario

Como comprador, quiero visualizar y buscar productos para seleccionar los que necesito.

## Criterios de aceptación

- [ ] Dado el catálogo activo, cuando abro la web, entonces veo productos, precio, stock e imágenes.
- [ ] Dado un filtro o búsqueda, cuando cambia, entonces se muestran coincidencias.
- [ ] Dado un SKU sin imagen, entonces se muestra una imagen genérica.

## Evidencias y trazabilidad

- tests/test_web_tienda.py; web/templates/index.html; web/static/tienda.js
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/20

![Diagrama relacionado](diagramas/arquitectura.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
