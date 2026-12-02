from src.infraestructura.db import crear_engine, crear_session_factory
from src.infraestructura.repositorios import CatalogoRepositorio, PedidoRepositorio
from web.app import crear_app


def post(cliente, ruta, datos):
    token = cliente.get("/api/sesion").get_json()["csrf"]
    return cliente.post(ruta, json=datos, headers={"X-CSRF-Token": token})


def test_pedido_web_visible_en_otra_sesion(tmp_path):
    url = f"sqlite:///{tmp_path / 'tienda.db'}"
    app = crear_app(url)
    with app.test_client() as cliente:
        assert cliente.get("/").status_code == 200
        productos = cliente.get("/api/productos").get_json()
        producto = next(p for p in productos if p["sku"] == "ONT-001")
        assert cliente.get("/static/productos/ONT-001.png").status_code == 200
        carrito = {"ONT-001": 2}
        cotizacion = post(cliente, "/api/cotizar", {"carrito": carrito}).get_json()
        assert cotizacion["total"] == 440
        datos = dict(
            carrito=carrito,
            nombre="Cliente Demo",
            documento="11223344",
            telefono="999999999",
            direccion="Direccion demo",
            total=440,
            metodo="billetera_demo",
        )
        respuesta = post(cliente, "/api/pedidos", datos)
        assert respuesta.status_code == 201
        pedido_id = respuesta.get_json()["id"]
        referencia = respuesta.get_json()["referencia"]
        assert referencia.startswith("DEMO-")
        assert respuesta.get_json()["metodo"] == "billetera_demo"
        assert post(cliente, "/api/pedidos", {**datos, "metodo": "real"}).status_code == 400
        assert post(cliente, "/api/pedidos", {**datos, "total": 1}).status_code == 400
        assert post(cliente, "/api/cotizar", {"carrito": {"ONT-001": 999}}).status_code == 400
        assert post(cliente, "/api/cotizar", {"carrito": {"ONT-001": True}}).status_code == 400
    engine = crear_engine(url)
    try:
        with crear_session_factory(engine)() as session:
            pedido = PedidoRepositorio(session).obtener(pedido_id)
            assert pedido.estado == "PENDIENTE"
            assert pedido.pago_web.metodo == "billetera_demo"
            assert pedido.pago_web.referencia == referencia
            assert pedido.cliente.documento == "11223344"
            assert pedido.total == 440
            assert (
                CatalogoRepositorio(session).buscar_por_sku("ONT-001").stock
                == producto["stock"] - 2
            )
            admin = PedidoRepositorio(session)
            assert admin.cambiar_estado(pedido_id, "PAGADO").estado == "PAGADO"
    finally:
        engine.dispose()
