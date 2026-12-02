"""Tienda B2C local: HTML y API con la misma base SQLite del escritorio."""

import os
import secrets
from datetime import timedelta
from hmac import compare_digest
from io import BytesIO
from pathlib import Path

from flask import Flask, jsonify, render_template, request, send_file, session
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from sqlalchemy import select
from sqlalchemy.orm import selectinload

from src.dominio.servicios import ErrorDominio
from src.infraestructura.cuentas import autenticar, registrar
from src.infraestructura.db import crear_engine, crear_session_factory, inicializar_db
from src.infraestructura.modelos import CuentaModel, DetallePedidoModel, PedidoModel
from src.infraestructura.repositorios import CatalogoRepositorio
from src.infraestructura.seed import sembrar_datos
from src.infraestructura.tienda import cotizar, realizar_compra


def crear_app(db_url=None):
    app = Flask(__name__)
    app.config["MAX_CONTENT_LENGTH"] = 16_384
    app.config.update(
        SECRET_KEY=os.environ.get("OPTIFIBER_SECRET_KEY") or secrets.token_hex(32),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("OPTIFIBER_HTTPS") == "1",
        PERMANENT_SESSION_LIFETIME=timedelta(hours=8),
    )
    engine = crear_engine(db_url)
    inicializar_db(engine)
    sesiones = crear_session_factory(engine)
    with sesiones() as db:
        sembrar_datos(db)

    @app.before_request
    def comprobar_csrf():
        if request.method == "POST" and request.path.startswith("/api/"):
            token = session.get("csrf")
            if not token or not compare_digest(request.headers.get("X-CSRF-Token", ""), token):
                return jsonify(error="Sesion no valida. Actualiza la pagina."), 403

    def cuenta_actual(db):
        cuenta_id = session.get("cuenta_id")
        return db.get(CuentaModel, cuenta_id) if type(cuenta_id) is int else None

    def datos_cuenta(cuenta):
        return dict(
            id=cuenta.id,
            nombre=cuenta.cliente.nombre,
            documento=cuenta.cliente.documento,
            telefono=cuenta.cliente.telefono,
            direccion=cuenta.cliente.direccion,
            email=cuenta.email,
        )

    @app.get("/api/sesion")
    def estado_sesion():
        if "csrf" not in session:
            session["csrf"] = secrets.token_urlsafe(32)
        with sesiones() as db:
            cuenta = cuenta_actual(db)
            return jsonify(csrf=session["csrf"], **(datos_cuenta(cuenta) if cuenta else {}))

    @app.post("/api/registro")
    def registro():
        data = request.get_json(silent=True)
        campos = ("nombre", "documento", "telefono", "direccion", "email", "password")
        if not isinstance(data, dict) or any(not isinstance(data.get(k), str) for k in campos):
            return jsonify(error="Datos de registro invalidos."), 400
        try:
            with sesiones() as db:
                cuenta = registrar(db, **{k: data[k] for k in campos})
                perfil = datos_cuenta(cuenta)
            session.clear()
            session["cuenta_id"] = perfil["id"]
            session["csrf"] = secrets.token_urlsafe(32)
            session.permanent = True
            return jsonify({**perfil, "csrf": session["csrf"]}), 201
        except ErrorDominio as exc:
            return jsonify(error=str(exc)), 400
        except ValueError as exc:
            return jsonify(error=str(exc)), 409

    @app.post("/api/ingresar")
    def ingreso():
        data = request.get_json(silent=True)
        if not isinstance(data, dict) or not all(
            isinstance(data.get(k), str) for k in ("email", "password")
        ):
            return jsonify(error="Credenciales invalidas."), 400
        with sesiones() as db:
            cuenta = autenticar(db, data["email"], data["password"])
            if cuenta is None:
                return jsonify(error="Credenciales invalidas."), 401
            perfil = datos_cuenta(cuenta)
        session.clear()
        session["cuenta_id"] = perfil["id"]
        session["csrf"] = secrets.token_urlsafe(32)
        session.permanent = True
        return jsonify({**perfil, "csrf": session["csrf"]})

    @app.post("/api/salir")
    def salir():
        session.clear()
        session["csrf"] = secrets.token_urlsafe(32)
        return jsonify(csrf=session["csrf"])

    @app.get("/api/mis-pedidos")
    def mis_pedidos():
        with sesiones() as db:
            cuenta = cuenta_actual(db)
            if cuenta is None:
                return jsonify(error="Inicia sesion."), 401
            pedidos = db.scalars(
                select(PedidoModel)
                .where(PedidoModel.cliente_id == cuenta.cliente_id)
                .options(
                    selectinload(PedidoModel.pago_web),
                    selectinload(PedidoModel.detalles).selectinload(DetallePedidoModel.producto),
                )
                .order_by(PedidoModel.id.desc())
            ).all()
            return jsonify(
                [
                    dict(
                        id=p.id,
                        fecha=p.fecha.isoformat(),
                        estado=p.estado,
                        total=p.total,
                        referencia=p.pago_web.referencia if p.pago_web else "",
                        lineas=[
                            dict(
                                nombre=linea.producto.nombre,
                                cantidad=linea.cantidad,
                                subtotal=linea.subtotal,
                            )
                            for linea in p.detalles
                        ],
                    )
                    for p in pedidos
                ]
            )

    @app.get("/api/mis-pedidos/<int:pedido_id>/pdf")
    def constancia(pedido_id):
        with sesiones() as db:
            cuenta = cuenta_actual(db)
            if cuenta is None:
                return jsonify(error="Inicia sesion."), 401
            pedido = db.scalar(
                select(PedidoModel)
                .where(PedidoModel.id == pedido_id, PedidoModel.cliente_id == cuenta.cliente_id)
                .options(
                    selectinload(PedidoModel.cliente),
                    selectinload(PedidoModel.pago_web),
                    selectinload(PedidoModel.detalles).selectinload(DetallePedidoModel.producto),
                )
            )
            if pedido is None:
                return jsonify(error="Pedido no encontrado."), 404
            pdf = BytesIO()
            lienzo = canvas.Canvas(pdf, pagesize=A4, pageCompression=0)
            lienzo.setTitle(f"Constancia de pedido {pedido.id}")
            y = 800
            for texto in (
                "OPTIFIBER - CONSTANCIA DE PEDIDO",
                "NO ES COMPROBANTE FISCAL. NO CONFIRMA UN PAGO REAL.",
                f"Pedido #{pedido.id} | Fecha: {pedido.fecha.isoformat()}",
                f"Cliente: {pedido.cliente.nombre} | Documento: {pedido.cliente.documento}",
                f"Estado: {pedido.estado}",
                f"Referencia: {pedido.pago_web.referencia if pedido.pago_web else 'No disponible'}",
                "Productos:",
            ):
                lienzo.drawString(45, y, texto)
                y -= 27
            for linea in pedido.detalles:
                if y < 80:
                    lienzo.showPage()
                    y = 800
                nombre = linea.producto.nombre[:48]
                descripcion = (
                    f"{nombre} | {linea.cantidad} x S/ {linea.precio_unitario:.2f}"
                    f" | S/ {linea.subtotal:.2f}"
                )
                lienzo.drawString(45, y, descripcion)
                y -= 22
            lienzo.drawString(45, y - 20, f"Total: S/ {pedido.total:.2f}")
            lienzo.save()
            pdf.seek(0)
            response = send_file(
                pdf,
                mimetype="application/pdf",
                as_attachment=True,
                download_name=f"pedido-{pedido.id}-constancia.pdf",
            )
            response.headers["Cache-Control"] = "no-store"
            return response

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
            metodo = data.get("metodo", "contraentrega")
            if not isinstance(metodo, str):
                raise ErrorDominio("Metodo de pago invalido.")
            total = data.get("total")
            if type(total) not in (int, float):
                raise ErrorDominio("Total invalido.")
            with sesiones() as session:
                cuenta = cuenta_actual(session)
                if cuenta is not None:
                    campos = {
                        k: getattr(cuenta.cliente, k)
                        for k in ("nombre", "documento", "telefono", "direccion")
                    }
                else:
                    campos = {
                        k: data.get(k) for k in ("nombre", "documento", "telefono", "direccion")
                    }
                    if any(not isinstance(v, str) or len(v) > 200 for v in campos.values()):
                        raise ErrorDominio("Datos de cliente invalidos.")
                registrado = realizar_compra(
                    session,
                    leer_carrito(data),
                    **campos,
                    total_esperado=total,
                    metodo=metodo,
                    cliente_autenticado_id=cuenta.cliente_id if cuenta else None,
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
