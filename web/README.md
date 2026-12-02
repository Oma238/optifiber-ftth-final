# OptiFiber Shop B2C: checkout de demostracion

Desde la raiz del repositorio:

- Tienda: `python -m web.app` (http://127.0.0.1:5000).
- Administracion: `python -m src.main`.

Antes de iniciar la nueva version, cierra ambos procesos. La inicializacion
de SQLAlchemy crea la tabla adicional pagos_web sin eliminar los pedidos
existentes. La tienda comparte la misma base SQLite del panel.

El usuario agrega productos, completa datos ficticios, elige un metodo
(contraentrega, billetera digital, tarjeta o transferencia simuladas), y
registra el pedido. Se genera una referencia DEMO unica, se reserva el stock
y el pedido queda PENDIENTE. En el detalle del pedido de administracion
aparecen el metodo y la referencia. La administracion puede cambiar el
estado a PAGADO manualmente durante la demostracion.

No hay cobros reales, pasarelas, QR de pago, datos de tarjeta ni confirmacion
bancaria; no usar datos reales ni exponer este servidor a internet. Las
imagenes son ilustraciones generadas, no fotografias oficiales de marcas.
