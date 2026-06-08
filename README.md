# EC2 — Pokédex DB

Proyecto de la asignatura **Programación Científica** 
Implementa una base de datos relacional del universo Pokémon usando **SQLModel** + SQLite.

## Integrantes
- José Acuña
- Ronaldo Morales

## Requisitos
- Python 3.11+
- Entorno virtual (conda o venv)

## Instalación

```bash
conda create -n pokedex python=3.11
conda activate pokedex
pip install -r requirements.txt
```

## Uso

```bash
python main.py
```

Esto crea la base de datos `pokedex.db`, la puebla con datos y ejecuta las 8 consultas.

## Estructura

| Archivo | Descripción |
|---|---|
| `models.py` | Entidades SQLModel |
| `database.py` | Engine y sesión |
| `seed.py` | Poblado de datos |
| `queries.py` | 8 consultas requeridas |
| `main.py` | Punto de entrada |
| `requirements.txt` | Dependencias del proyecto |

## Nota
El archivo `pokedex.db` no se incluye en el repositorio (ver `.gitignore`).

