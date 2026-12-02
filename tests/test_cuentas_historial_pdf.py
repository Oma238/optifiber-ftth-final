"""PBI-11/12/13: cuentas, aislamiento del historial y constancia autorizada."""

from src.infraestructura.db import crear_engine, crear_session_factory
from src.infraestructura.modelos import CuentaModel, PedidoModel
from web.app import crear_app


def post(client, path, data):
    token = client.get("/api/sesion").get_json()["csrf"]
    return client.post(path, json=data, headers={"X-CSRF-Token": token})


def registro(documento, email):
    return dict(
        nombre="Cliente de prueba",
        documento=documento,
        telefono="999111222",
        direccion="Calle de prueba 123",
        email=email,
        password="ClaveDePrueba2026!",
    )


def test_registro_hash_login_y_cierre_de_sesion(tmp_path):
    url = f"sqlite:///{tmp_path / 'cuentas.db'}"
    app = crear_app(url)
    with app.test_client() as client:
        assert (
            post(client, "/api/registro", registro("23456789", "UNO@ejemplo.com")).status_code
            == 201
        )
        assert client.get("/api/sesion").get_json()["email"] == "uno@ejemplo.com"
        assert post(client, "/api/salir", {}).status_code == 200
        assert client.get("/api/mis-pedidos").status_code == 401
        assert (
            post(
                client, "/api/ingresar", {"email": "uno@ejemplo.com", "password": "mal"}
            ).status_code
            == 401
        )
        assert (
            post(
                client,
                "/api/ingresar",
                {"email": "uno@ejemplo.com", "password": "ClaveDePrueba2026!"},
            ).status_code
            == 200
        )
        assert (
            post(client, "/api/registro", registro("34567890", "uno@ejemplo.com")).status_code
            == 409
        )
        assert (
            post(client, "/api/registro", registro("23456789", "otro@ejemplo.com")).status_code
            == 409
        )
    engine = crear_engine(url)
    try:
        with crear_session_factory(engine)() as session:
            cuenta = session.query(CuentaModel).one()
            assert cuenta.password_hash != "ClaveDePrueba2026!"
            assert cuenta.password_hash.startswith("scrypt:")
    finally:
        engine.dispose()


def test_csrf_y_cuenta_no_reclama_pedidos_anteriores(tmp_path):
    app = crear_app(f"sqlite:///{tmp_path / 'auth.db'}")
    with app.test_client() as client:
        assert (
            client.post("/api/registro", json=registro("23456789", "uno@ejemplo.com")).status_code
            == 403
        )
        assert (
            post(client, "/api/registro", registro("23456789", "uno@ejemplo.com")).status_code
            == 201
        )
        assert client.post("/api/salir", json={}).status_code == 403
        assert post(client, "/api/registro", registro("98765432", "mal-email")).status_code == 400
        assert (
            post(
                client,
                "/api/registro",
                registro("98765432", "otro@ejemplo.com") | {"password": "corta"},
            ).status_code
            == 400
        )


def test_historial_privado_actualiza_estado_y_pdf_solo_propietario(tmp_path):
    url = f"sqlite:///{tmp_path / 'pedidos.db'}"
    app = crear_app(url)
    alice = app.test_client()
    bob = app.test_client()
    assert (
        post(alice, "/api/registro", registro("23456789", "alice@ejemplo.com")).status_code == 201
    )
    assert post(bob, "/api/registro", registro("34567890", "bob@ejemplo.com")).status_code == 201
    for client in (alice, bob):
        quote = post(client, "/api/cotizar", {"carrito": {"ONT-001": 1}}).get_json()
        result = post(
            client,
            "/api/pedidos",
            {"carrito": {"ONT-001": 1}, "total": quote["total"], "metodo": "contraentrega"},
        )
        assert result.status_code == 201
        if client is alice:
            own_id = result.get_json()["id"]
        else:
            other_id = result.get_json()["id"]
    own_history = alice.get("/api/mis-pedidos").get_json()
    assert [p["id"] for p in own_history] == [own_id]
    assert own_history[0]["lineas"][0]["cantidad"] == 1
    assert own_history[0]["referencia"].startswith("DEMO-")
    assert bob.get(f"/api/mis-pedidos/{own_id}/pdf").status_code == 404
    assert alice.get(f"/api/mis-pedidos/{other_id}/pdf").status_code == 404
    pdf = alice.get(f"/api/mis-pedidos/{own_id}/pdf")
    assert pdf.status_code == 200
    assert pdf.mimetype == "application/pdf"
    assert pdf.data.startswith(b"%PDF")
    assert b"NO ES COMPROBANTE FISCAL" in pdf.data
    engine = crear_engine(url)
    try:
        with crear_session_factory(engine)() as session:
            pedido = session.get(PedidoModel, own_id)
            pedido.estado = "ENVIADO"
            session.commit()
    finally:
        engine.dispose()
    assert alice.get("/api/mis-pedidos").get_json()[0]["estado"] == "ENVIADO"
    assert post(alice, "/api/salir", {}).status_code == 200
    assert alice.get(f"/api/mis-pedidos/{own_id}/pdf").status_code == 401


def test_no_se_puede_registrar_cuenta_sobre_documento_de_invitado(tmp_path):
    app = crear_app(f"sqlite:///{tmp_path / 'guest.db'}")
    with app.test_client() as client:
        quote = post(client, "/api/cotizar", {"carrito": {"ONT-001": 1}}).get_json()
        guest = post(
            client,
            "/api/pedidos",
            dict(
                carrito={"ONT-001": 1},
                total=quote["total"],
                nombre="Invitado",
                documento="23456789",
                telefono="999111222",
                direccion="Calle 123",
            ),
        )
        assert guest.status_code == 201
        assert (
            post(client, "/api/registro", registro("23456789", "claim@ejemplo.com")).status_code
            == 409
        )
