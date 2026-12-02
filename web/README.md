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

## Cuenta e historial de pedidos (rama `feature/cuentas-historial-constancia`)

- En **Mi cuenta**, un cliente nuevo registra DNI/RUC, correo y clave de al menos
  12 caracteres. El servidor almacena un hash scrypt, no la clave en claro.
- Tras ingresar, una compra se asocia a su cuenta. En **Mis pedidos** puede
  consultar el estado actual y descargar una constancia PDF del pedido.
- Una cuenta recién creada no puede asumir un documento que ya existe en la
  base; esto evita revelar pedidos anteriores de otro cliente o de un invitado.
  La vinculación de pedidos anteriores requiere una verificación presencial y
  un procedimiento administrativo todavía pendiente.
- El PDF es una **constancia de demostración**: no es comprobante fiscal ni
  confirma un pago real. El enlace devuelve 401 sin sesión y 404 para pedidos
  de otra cuenta.

Se añadió `reportlab` a `requirements.txt`. Para una demo en dos dispositivos
de la misma red, ejecutar escritorio y web en la misma laptop y usar la misma
base SQLite. La aplicación web necesita una clave secreta estable durante toda
la sesión. En Git Bash:

```bash
export OPTIFIBER_SECRET_KEY="$(./.venv/Scripts/python.exe -c 'import secrets; print(secrets.token_hex(32))')"
./.venv/Scripts/python.exe -m flask --app web.app:crear_app run --host 0.0.0.0 --port 5000
```

En una segunda terminal, `./.venv/Scripts/python.exe -m src.main`. En el
celular, `http://IP_DE_LAPTOP:5000`. La clave debe mantenerse fuera del
repositorio y ser la misma si se reinicia el servidor con sesiones activas.
El servidor de desarrollo de Flask y la conexión HTTP local se usan solo para
la demostración en una red de confianza; para un despliegue público se requieren
HTTPS, servidor adecuado y revisión de seguridad. No introduzcas contraseñas
reales en la demo.
