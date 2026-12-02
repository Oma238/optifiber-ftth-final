# PBI-02: Persistencia SQLite y ORM

- Responsable propuesto: Amaru Ai-me (`60456113-ops`)
- Prioridad: Alta
- Estimación propuesta: 5 puntos
- Estado técnico: Implementado
- Issue existente: [#23](https://github.com/Oma238/optifiber-ftth-final/issues/23) (abierto)

## Historia de usuario

Como administrador, quiero conservar clientes, productos y pedidos entre reinicios.

## Criterios de aceptación

- [ ] Dado un pedido válido, cuando guardo y reabro una sesión SQLite, entonces sus datos permanecen.
- [ ] Dado un cliente con pedidos, cuando se aplican las reglas de eliminación, entonces se respetan las relaciones y cascadas.

## Evidencias y trazabilidad

- tests/test_persistencia_sqlite.py; tests/test_persistencia_orm.py
- PR relacionado: https://github.com/Oma238/optifiber-ftth-final/pull/16

![Diagrama relacionado](diagramas/modelo-datos.svg)

## Definición de terminado

- [ ] Criterios comprobados.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
