"""Pruebas de persistencia con el motor real de OptiFiber."""

import pytest
from sqlalchemy import select, text
from sqlalchemy.exc import IntegrityError

from src.infraestructura.db import crear_engine, crear_session_factory, inicializar_db
from src.infraestructura.modelos import ClienteModel, PedidoModel
from src.infraestructura.repositorios import (
    CatalogoRepositorio,
    ClienteRepositorio,
    PedidoRepositorio,
)


def test_sqlite_conserva_pedido_al_reabrir(tmp_path):
    archivo = tmp_path / "datos" / "optifiber.db"
    url = f"sqlite:///{archivo.as_posix()}"

    engine = crear_engine(url)
    try:
        inicializar_db(engine)
        with crear_session_factory(engine)() as session:
            ClienteRepositorio(session).crear("Cliente Prueba", "12345678")
            catalogo = CatalogoRepositorio(session)
            categoria = catalogo.crear_categoria("Fibra")
            catalogo.crear_producto("FIB-TEST", "Cable de fibra", 100.0, 10, categoria.id)
            pedido = PedidoRepositorio(session).crear_pedido("12345678", [("FIB-TEST", 2)])
            pedido_id = pedido.id
    finally:
        engine.dispose()

    assert archivo.is_file()

    engine = crear_engine(url)
    try:
        inicializar_db(engine)
        with crear_session_factory(engine)() as session:
            pedido = session.get(PedidoModel, pedido_id)
            assert pedido is not None
            assert pedido.cliente.documento == "12345678"
            assert pedido.total == 200.0
            assert len(pedido.detalles) == 1
            assert pedido.detalles[0].cantidad == 2
            producto = CatalogoRepositorio(session).buscar_por_sku("FIB-TEST")
            assert producto is not None
            assert producto.stock == 8
    finally:
        engine.dispose()


def test_sqlite_activa_claves_foraneas():
    engine = crear_engine("sqlite:///:memory:")
    try:
        inicializar_db(engine)
        with crear_session_factory(engine)() as session:
            assert session.scalar(text("PRAGMA foreign_keys")) == 1
            session.add(PedidoModel(cliente_id=999, total=10.0))
            with pytest.raises(IntegrityError):
                session.commit()
            session.rollback()

            assert session.scalars(select(ClienteModel)).first() is None
            assert session.scalars(select(PedidoModel)).first() is None
    finally:
        engine.dispose()
