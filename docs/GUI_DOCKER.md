# Ejecución gráfica y persistencia con Docker

PBI-02 (persistencia) y PBI-03 (interfaz). La aplicación usa CustomTkinter
y SQLAlchemy. Docker aloja SQLite en el volumen optifiber_data; el servicio
de pruebas utiliza SQLite en memoria.

## Arranque y demostración

1. Ejecutar `docker compose up -d --build --wait --wait-timeout 90`.
2. Abrir http://localhost:6080/vnc.html y pulsar Connect.
3. Ir a Clientes y registrar un cliente de prueba con documento 98765432
   y nombre Cliente Docker. Si ya existe, elegir otro documento de prueba.
4. Capturar la lista con el cliente nuevo e identificar su documento.
5. Ejecutar `docker compose down` y luego
   `docker compose up -d --wait --wait-timeout 90`.
6. Volver a conectar desde el navegador y buscar el mismo documento.
7. Capturar el resultado y registrar el resultado real del ensayo.

No usar `docker compose down -v` durante esta demostración, porque la
opción elimina el volumen y los datos guardados.

## Verificación de calidad

```bash
docker compose --profile pruebas run --rm pruebas
docker compose ps
```

Docker CI construye la imagen, ejecuta las pruebas con cobertura mínima
del 70 %, inicia la aplicación y consulta la página noVNC.

## Wireframes

[Diseños de las cinco pantallas](wireframes/optifiber.svg).
Las capturas y la validación deben proceder del ensayo de la aplicación.
