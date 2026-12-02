# Modelo entidad-relación - OptiFiber FTTH

## PBI-02 - Persistencia de datos

- Responsable asignado: Amaru Josue Ai-me Yunguri
- GitHub: 60456113-ops
- Rol: Database & ORM Specialist
- Tecnología: SQLAlchemy y SQLite

## Objetivo

Documentar la estructura de almacenamiento del sistema,
sus entidades, relaciones, restricciones e integridad
referencial.

## Diagrama entidad-relación

```mermaid
erDiagram
    CLIENTES ||--o{ PEDIDOS : realiza
    PEDIDOS ||--o{ DETALLE_PEDIDOS : contiene
    CATEGORIAS ||--o{ PRODUCTOS : clasifica
    PRODUCTOS ||--o{ DETALLE_PEDIDOS : integra
    PRODUCTOS ||--o{ PRODUCTO_ETIQUETA : posee
    ETIQUETAS ||--o{ PRODUCTO_ETIQUETA : identifica

    CLIENTES {
        int id PK
        string nombre
        string documento UK
        string telefono
        string email
        string direccion
        datetime creado_en
    }

    CATEGORIAS {
        int id PK
        string nombre UK
        string descripcion
    }

    PRODUCTOS {
        int id PK
        string sku UK
        string nombre
        string descripcion
        float precio
        int stock
        boolean activo
        int categoria_id FK
    }

    PEDIDOS {
        int id PK
        date fecha
        string estado
        float total
        int cliente_id FK
    }

    DETALLE_PEDIDOS {
        int id PK
        int pedido_id FK
        int producto_id FK
        int cantidad
        float precio_unitario
        float subtotal
    }

    ETIQUETAS {
        int id PK
        string nombre UK
    }

    PRODUCTO_ETIQUETA {
        int producto_id PK, FK
        int etiqueta_id PK, FK
    }
```

## Relaciones

| Relación | Cardinalidad |
|---|---|
| Cliente - Pedido | 1:N |
| Pedido - DetallePedido | 1:N |
| Categoria - Producto | 1:N |
| Producto - DetallePedido | 1:N |
| Producto - Etiqueta | N:M mediante producto_etiqueta |

## Integridad de datos

- Identificadores únicos mediante claves primarias.
- DNI/RUC de clientes sin duplicados.
- SKU de productos sin duplicados.
- Precios y stock no negativos.
- Cantidades de pedido mayores que cero.
- Restricciones de claves foráneas.
- Eliminación en cascada de pedidos y detalles.
- Restricción de eliminación de productos y categorías
  que mantienen referencias.

## Pruebas de persistencia

Archivo:

tests/test_persistencia_sqlite.py

Las pruebas verifican la recuperación de datos después
de cerrar y reabrir SQLite y el cumplimiento de la
integridad referencial.

## Resultados

- Pruebas automatizadas: 74 aprobadas.
- Pruebas fallidas: 0.
- Cobertura total: 88.77 %.
- Cobertura del módulo db.py: 100 %.

## Archivos relacionados

- src/infraestructura/modelos.py
- src/infraestructura/db.py
- src/infraestructura/repositorios.py
- tests/test_persistencia_orm.py
- tests/test_persistencia_sqlite.py