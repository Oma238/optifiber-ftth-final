"""Operaciones de compra local, utilizando los repositorios existentes."""

from uuid import uuid4

from sqlalchemy.orm import Session

from src.dominio.servicios import (
    ErrorDominio,
    calcular_subtotal,
    calcular_total_pedido,
    validar_documento,
    validar_stock,
)
from src.infraestructura.modelos import ClienteModel, PagoWebModel
from src.infraestructura.repositorios import (
    CatalogoRepositorio,
    ClienteRepositorio,
    PedidoRepositorio,
)


def cotizar(session: Session, carrito: dict[str, int]) -> tuple[float, float]:
    """Valida el carrito contra el inventario actual y calcula subtotal y total."""
    catalogo = CatalogoRepositorio(session)
    lineas = []
    for sku, cantidad in carrito.items():
        producto = catalogo.buscar_por_sku(sku)
        if producto is None or not producto.activo:
            raise ErrorDominio(f"Producto no disponible: {sku}.")
        validar_stock(cantidad, producto.stock)
        lineas.append((cantidad, producto.precio))
    subtotal = round(sum(calcular_subtotal(c, p) for c, p in lineas), 2)
    return subtotal, calcular_total_pedido(lineas)


def realizar_compra(
    session: Session,
    carrito: dict[str, int],
    nombre: str,
    documento: str,
    telefono: str,
    direccion: str,
    total_esperado: float,
    metodo: str = "contraentrega",
    cliente_autenticado_id: int | None = None,
):
    """Registra un pedido pendiente; no procesa pagos reales."""
    if metodo not in {"contraentrega", "billetera_demo", "tarjeta_demo", "transferencia_demo"}:
        raise ErrorDominio("Metodo de pago invalido.")
    if not carrito:
        raise ErrorDominio("El carrito esta vacio.")
    documento = validar_documento(documento)
    if not nombre.strip() or not telefono.strip() or not direccion.strip():
        raise ErrorDominio("Completa tu nombre, telefono y direccion.")
    try:
        session.expire_all()
        _, total = cotizar(session, carrito)
        if total != total_esperado:
            raise ErrorDominio("El precio cambio. Revisa el carrito nuevamente.")
        cliente = ClienteRepositorio(session).buscar_por_documento(documento)
        if cliente_autenticado_id is not None and (
            cliente is None or cliente.id != cliente_autenticado_id
        ):
            raise ErrorDominio("La cuenta no corresponde al cliente del pedido.")
        if cliente is None:
            cliente = ClienteModel(
                nombre=nombre.strip(),
                documento=documento,
                telefono=telefono.strip(),
                direccion=direccion.strip(),
                email="",
            )
            session.add(cliente)
            session.flush()
        elif cliente.cuenta is not None and cliente_autenticado_id != cliente.id:
            raise ErrorDominio("Inicia sesion para comprar con esta cuenta.")
        elif cliente.nombre.casefold() != nombre.strip().casefold():
            raise ErrorDominio("El nombre no coincide con el registro del cliente.")
        elif cliente.telefono != telefono.strip() or cliente.direccion != direccion.strip():
            raise ErrorDominio("Los datos de contacto deben coincidir con el registro existente.")
        pago = PagoWebModel(metodo=metodo, referencia=f"DEMO-{uuid4().hex[:16].upper()}")
        return PedidoRepositorio(session).crear_pedido(
            documento, list(carrito.items()), pago_web=pago
        )
    except Exception:
        session.rollback()
        raise
