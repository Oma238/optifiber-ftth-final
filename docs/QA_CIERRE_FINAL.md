# Aseguramiento de calidad - OptiFiber FTTH

## Responsable

- Integrante: Julio Cesar Diaz Ttito
- GitHub: drakosa1
- Rol: DevOps & QA Engineer
- Rama: fix/qa-pipeline

## Objetivo

Garantizar la calidad del código y corregir los errores
identificados en el pipeline de integración continua.

## Problema identificado

GitHub Actions presentaba un fallo durante la verificación
de formato con Ruff en el archivo:

tests/test_regresion_week13.py

## Solución implementada

Se corrigió el formato del código utilizando Ruff,
conservando el comportamiento de las pruebas de regresión.

## Herramientas utilizadas

- Python 3.12
- Ruff
- Pytest
- Pytest-cov
- Pytest-bdd
- Git
- GitHub Actions

## Comandos ejecutados

```bash
python -m ruff check .
python -m ruff format --check .
python -m pytest --cov=src/dominio --cov=src/infraestructura --cov-report=term-missing --cov-fail-under=70
```

## Resultados

| Indicador | Resultado |
|---|---|
| Ruff Check | Aprobado |
| Ruff Format | Aprobado |
| Pruebas aprobadas | 63 |
| Pruebas fallidas | 0 |
| Cobertura mínima requerida | 70 % |
| Cobertura obtenida | 78.78 % |

## Cobertura por módulo

| Módulo | Cobertura |
|---|---|
| Servicios de dominio | 94 % |
| Base de datos | 50 % |
| Modelos ORM | 92 % |
| Repositorios | 69 % |
| Datos iniciales | 96 % |

## Conclusiones

La corrección del formato y la ejecución de las pruebas
permiten verificar el cumplimiento de los criterios
de calidad establecidos para el proyecto.

La cobertura supera el mínimo requerido del 70 %.

La validación final del pipeline se realizará mediante
GitHub Actions durante el Pull Request.