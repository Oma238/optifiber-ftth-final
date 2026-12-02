# Product Backlog - OptiFiber FTTH

## Objetivo del producto

Facilitar la gestión de clientes, productos, cotizaciones,
pedidos y stock mediante una aplicación de escritorio
con persistencia de datos y reglas de negocio verificables.

## PBI-01 - Cotización de productos

- Responsable: Kevin Llerena
- Prioridad propuesta: Alta
- Estimación propuesta: 5 puntos
- Flujo crítico: Sí

### Historia de usuario

Como administrador de OptiFiber, quiero calcular el total de
los pedidos para ofrecer cotizaciones precisas a los clientes.

### Criterios de aceptación

- Dado un producto con precio y cantidad válidos,
  cuando se calcula el subtotal,
  entonces se obtiene el importe correspondiente.
- Dado un pedido con subtotal desde S/ 1500,
  cuando se calcula el total,
  entonces se aplica un descuento del 5 %.
- Dado un producto con stock insuficiente,
  cuando se solicita una cantidad superior,
  entonces se rechaza la operación.

## PBI-02 - Persistencia de datos

- Responsable: Amaru Ai-me
- Prioridad propuesta: Alta
- Estimación propuesta: 5 puntos
- Flujo crítico: Sí

### Historia de usuario

Como administrador, quiero registrar clientes, productos y pedidos
en una base de datos para conservar la información comercial.

### Criterios de aceptación

- Dado un cliente y productos registrados,
  cuando se crea un pedido válido,
  entonces el pedido y sus detalles quedan almacenados.
- Dado un registro guardado,
  cuando se reinicia la aplicación,
  entonces la información permanece disponible.

## PBI-03 - Interfaz gráfica

- Responsable: Julio Díaz
- Prioridad propuesta: Alta
- Estimación propuesta: 5 puntos

### Historia de usuario

Como usuario del sistema, quiero gestionar clientes, catálogo,
pedidos y reportes desde una interfaz gráfica.

### Criterios de aceptación

- Dado un formulario con campos obligatorios vacíos,
  cuando se intenta guardar,
  entonces se muestra un aviso de validación.
- Dado un formulario con información válida,
  cuando se confirma el registro,
  entonces la información queda almacenada.

## Actividades de cierre

- Corrección del pipeline de calidad.
- Validación de entradas numéricas.
- Elaboración del ERD.
- Documentación de wireframes.
- Contenerización con persistencia.
- Informe final por competencias.

## Actualización B2C

La planificación ampliada, con 13 PBI, historias, criterios, responsables
propuestos, diagramas y evidencias, se encuentra en [docs/pbi](pbi/README.md).
