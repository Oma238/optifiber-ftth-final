"""Tienda B2C local: HTML y API con la misma base SQLite del escritorio."""

from pathlib import Path

from flask import Flask, jsonify, render_template, request

from src.dominio.servicios import ErrorDominio
from src.infraestructura.db import crear_engine, crear_session_factory, inicializar_db
from src.infraestructura.repositorios import CatalogoRepositorio
from src.infraestructura.seed import sembrar_datos
from src.infraestructura.tienda import cotizar, realizar_compra


def crear_app(db_url=None):
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 16_384
    engine = crear_engine(db_url)
    inicializar_db(engine)
    sesiones = crear_session_factory(engine)
    with sesiones() as session:
        sembrar_datos(session)

    @app.get("/")
    def inicio():
        return render_template("index.html")

    def imagen(sku):
        if all(c.isalnum() or c == "-" for c in sku):
            if (Path(app.static_folder) / "productos" / f"{sku}.png").is_file():
                return sku
        return "generico"

    @app.get("/api/productos")
    def productos():
        with sesiones() as session:
            datos = CatalogoRepositorio(session).listar_productos()
            return jsonify(
                [
                    dict(
                        sku=p.sku,
                        nombre=p.nombre,
                        descripcion=p.descripcion,
                        precio=p.precio,
                        stock=p.stock,
                        categoria=p.categoria.nombre,
                        imagen=imagen(p.sku),
                    )
                    for p in datos
                ]
            )

    def leer_carrito(data):
        carrito = data.get("carrito")
        if not isinstance(carrito, dict) or not carrito or len(carrito) > 100:
            raise ErrorDominio("Carrito invalido o vacio.")
        if any(
            not isinstance(sku, str) or type(cantidad) is not int or cantidad < 1
            for sku, cantidad in carrito.items()
        ):
            raise ErrorDominio("Cantidades invalidas.")
        if any(sku != sku.strip().upper() for sku in carrito):
            raise ErrorDominio("SKU invalido.")
        return carrito

    @app.post("/api/cotizar")
    def cotizacion():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="Solicitud invalida."), 400
        try:
            with sesiones() as session:
                subtotal, total = cotizar(session, leer_carrito(data))
                return jsonify(subtotal=subtotal, descuento=round(subtotal - total, 2), total=total)
        except ErrorDominio as exc:
            return jsonify(error=str(exc)), 400

    @app.post("/api/pedidos")
    def pedido():
        data = request.get_json(silent=True)
        if not isinstance(data, dict):
            return jsonify(error="Solicitud invalida."), 400
        try:
            campos = {k: data.get(k) for k in ("nombre", "documento", "telefono", "direccion")}
            if any(not isinstance(v, str) or len(v) > 200 for v in campos.values()):
                raise ErrorDominio("Datos de cliente invalidos.")
            metodo = data.get("metodo", "contraentrega")
            if not isinstance(metodo, str):
                raise ErrorDominio("Metodo de pago invalido.")
            total = data.get("total")
            if type(total) not in (int, float):
                raise ErrorDominio("Total invalido.")
            with sesiones() as session:
                registrado = realizar_compra(
                    session, leer_carrito(data), **campos, total_esperado=total, metodo=metodo
                )
                return jsonify(
                    id=registrado.id,
                    total=registrado.total,
                    estado=registrado.estado,
                    metodo=registrado.pago_web.metodo,
                    referencia=registrado.pago_web.referencia,
                ), 201
        except ErrorDominio as exc:
            return jsonify(error=str(exc)), 400

    return app


if __name__ == "__main__":
    crear_app().run(host="127.0.0.1", port=5000, debug=False)
