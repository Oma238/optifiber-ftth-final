# PBI-08: Integración web y escritorio

- Responsable propuesto: Amaru Ai-me y Julio Díaz (`60456113-ops`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: Implementado; verificar en ambas interfaces
- Issue existente: [#29](https://github.com/Oma238/optifiber-ftth-final/issues/29) (abierto)

## Historia de usuario

Como administrador, quiero consultar los pedidos hechos en la tienda sin duplicar bases de datos.

## Criterios de aceptación

- [ ] Dado un pedido web, cuando abro otra sesión de la misma base, entonces encuentro el pedido, método y referencia.
- [ ] Dado un pedido válido, cuando actualizo su estado, entonces la base compartida lo conserva.
- [ ] Dado un cambio de pantalla en el administrador, entonces se refrescan los datos.

## Evidencias y trazabilidad

- tests/test_web_tienda.py; src/presentacion/gui/app.py; src/presentacion/gui/pantallas/pedidos.py
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/20

![Diagrama relacionado](diagramas/arquitectura.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
