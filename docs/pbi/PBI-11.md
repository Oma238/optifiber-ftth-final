# PBI-11: Autenticación de clientes

- Responsable propuesto: Kevin Llerena (`72184510-ai`)
- Prioridad: Alta
- Estimación propuesta: 8 puntos
- Estado técnico: Implementado en `feature/cuentas-historial-constancia`; pendiente de revisión, integración y aceptación
- Issue existente: [#30](https://github.com/Oma238/optifiber-ftth-final/issues/30) (abierto)

## Historia de usuario

Como comprador, quiero iniciar sesión de forma segura para consultar mis datos.

## Criterios de aceptación

- [x] Dado un registro válido, entonces se almacena una contraseña con hash seguro.
- [x] Dada una credencial incorrecta, entonces se rechaza el acceso.
- [x] Dado un usuario autenticado, entonces solo accede a sus propios datos.

## Evidencias y trazabilidad

- `src/infraestructura/cuentas.py`, `web/app.py`, `tests/test_cuentas_historial_pdf.py`.
- Se impide reclamar pedidos históricos de otro cliente con un DNI/RUC ya existente.
- Las capturas de registro, ingreso y acceso denegado siguen pendientes de tomar en un navegador.
- La asignación a Kevin es una propuesta de responsabilidad; la autoría del commit se verifica por separado.

![Diagrama relacionado](diagramas/arquitectura.svg)

## Definición de terminado

- [x] Criterios comprobados mediante pruebas automatizadas.
- [ ] Evidencias revisadas por el equipo.
- [ ] Pruebas y calidad aprobadas cuando corresponda.
- [ ] PO valida y cierra el Issue.
