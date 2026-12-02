# Product Backlog actualizado — OptiFiber FTTH

Base verificada: `70a43bc` (PR #20). Las asignaciones y estimaciones son propuestas para coordinación, no atribuyen retrospectivamente commits. Los estados técnicos no cierran automáticamente los Issues.

| PBI | Prioridad | Puntos | Responsable propuesto | Estado |
|---|---|---:|---|---|
| [PBI-01 · Cotizaciones y descuentos](PBI-01.md) | Alta | 5 | Kevin Llerena | Implementado; Issue #1 abierto |
| [PBI-02 · Persistencia SQLite y ORM](PBI-02.md) | Alta | 5 | Amaru Ai-me | Implementado |
| [PBI-03 · Interfaz administrativa](PBI-03.md) | Alta | 5 | Julio Díaz | Implementado; verificar visualmente |
| [PBI-04 · Catálogo web B2C](PBI-04.md) | Alta | 5 | Julio Díaz | Implementado; verificar visualmente |
| [PBI-05 · Carrito y validación de stock](PBI-05.md) | Alta | 5 | Kevin Llerena | Implementado |
| [PBI-06 · Registro de pedidos web](PBI-06.md) | Alta | 5 | Amaru Ai-me | Implementado |
| [PBI-07 · Métodos de pago de demostración](PBI-07.md) | Alta | 5 | Kevin Llerena y Julio Díaz | Demostración implementada; no hay cobro real |
| [PBI-08 · Integración web y escritorio](PBI-08.md) | Alta | 5 | Amaru Ai-me y Julio Díaz | Implementado; verificar en ambas interfaces |
| [PBI-09 · QA, Docker e integración continua](PBI-09.md) | Alta | 5 | Julio Díaz | CI aprobado; Issue #9 abierto |
| [PBI-10 · Gestión y entrega final](PBI-10.md) | Alta | 3 | Omar Huallpayunca | Pendiente de cierre |
| [PBI-11 · Autenticación de clientes](PBI-11.md) | Alta | 8 | Kevin Llerena | Código y pruebas en rama; Issue #30 abierto |
| [PBI-12 · Historial y seguimiento de compras](PBI-12.md) | Media | 5 | Julio Díaz y Amaru Ai-me | Código y pruebas en rama; Issue #31 abierto |
| [PBI-13 · Comprobante descargable PDF](PBI-13.md) | Media | 3 | Julio Díaz | Código y pruebas en rama; Issue #32 abierto |

La rama `feature/cuentas-historial-constancia` requiere revisión y PR antes de atribuir estos cambios al `main`. Las capturas, aceptación del PO y cierre de los Issues siguen pendientes.

## Evidencias verificadas

- [CI de main aprobado](https://github.com/Oma238/optifiber-ftth-final/actions/runs/46821030735)
- [Docker CI de main aprobado](https://github.com/Oma238/optifiber-ftth-final/actions/runs/46821030822)
- [Registro de ejecución local](evidencias/validacion.txt)
- [Reporte visual de pruebas](evidencias/validacion.png)
- [Guía de capturas](evidencias/README.md)

## Diagramas

![Arquitectura](diagramas/arquitectura.svg)

![Flujo](diagramas/flujo-compra.svg)

![Datos](diagramas/modelo-datos.svg)

## Gestión

PBI-01 corresponde al Issue #1 (título previo PBI-02, cambiar solo tras revisión); PBI-09 corresponde al Issue #9. Issues #2 y #3 están cerrados y sirven de evidencia de interfaz. No duplicar esos registros ni cerrar automáticamente los nuevos.

Los Issues #22–#29 corresponden, en orden, a PBI-02–PBI-08 y PBI-10; los
Issues #30–#32 corresponden a PBI-11–PBI-13. Al 2 de diciembre de 2026
estos Issues siguen abiertos. Los criterios técnicos deben contrastarse con
evidencia de operación real antes de solicitar el cierre al Product Owner.
