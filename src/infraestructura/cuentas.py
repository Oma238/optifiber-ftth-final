"""Registro y autenticacion de clientes, sin reclamar pedidos de invitados."""

import re

from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session
from werkzeug.security import check_password_hash, generate_password_hash

from src.dominio.servicios import ErrorDominio, validar_documento
from src.infraestructura.modelos import ClienteModel, CuentaModel

EMAIL = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")


def registrar(
    session: Session,
    *,
    nombre: str,
    documento: str,
    telefono: str,
    direccion: str,
    email: str,
    password: str,
) -> CuentaModel:
    """Solo admite nuevos documentos: un registro web no puede reclamar pedidos previos."""
    documento = validar_documento(documento)
    email = email.strip().lower()
    if not all((nombre.strip(), telefono.strip(), direccion.strip())):
        raise ErrorDominio("Completa todos los datos de contacto.")
    if len(nombre) > 120 or len(telefono) > 20 or len(direccion) > 200:
        raise ErrorDominio("Datos de contacto demasiado largos.")
    if not EMAIL.fullmatch(email) or len(email) > 120:
        raise ErrorDominio("Correo invalido.")
    if not 12 <= len(password) <= 128:
        raise ErrorDominio("La clave debe tener entre 12 y 128 caracteres.")
    if session.scalar(select(ClienteModel.id).where(ClienteModel.documento == documento)):
        raise ValueError("El documento ya figura en el sistema; solicita ayuda al negocio.")
    if session.scalar(select(CuentaModel.id).where(CuentaModel.email == email)):
        raise ValueError("El correo ya esta registrado.")
    try:
        cliente = ClienteModel(
            nombre=nombre.strip(),
            documento=documento,
            telefono=telefono.strip(),
            direccion=direccion.strip(),
            email=email,
        )
        cuenta = CuentaModel(
            cliente=cliente, email=email, password_hash=generate_password_hash(password)
        )
        session.add(cuenta)
        session.commit()
        session.refresh(cuenta)
        return cuenta
    except IntegrityError as exc:
        session.rollback()
        raise ValueError("El correo o documento ya esta registrado.") from exc


def autenticar(session: Session, email: str, password: str) -> CuentaModel | None:
    """Mismo error para correo inexistente y clave incorrecta."""
    cuenta = session.scalar(select(CuentaModel).where(CuentaModel.email == email.strip().lower()))
    if cuenta is None or not check_password_hash(cuenta.password_hash, password):
        return None
    return cuenta
