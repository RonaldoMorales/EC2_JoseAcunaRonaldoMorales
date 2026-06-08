"""Punto de entrada: crea la BD, siembra datos y ejecuta todas las consultas."""

from database import create_db_and_tables, drop_db_and_tables, get_session
from queries import (
    campeones_por_region,
    consulta_libre,
    conteo_pokemon_por_tipo,
    estadisticas_batallas,
    pokemon_alto_nivel,
    promedio_nivel_por_entrenador,
    region_mas_insignias,
    shiny_con_apodo,
)
from seed import seed


def main() -> None:
    """Inicializa la base de datos y ejecuta las consultas de demostración."""
    drop_db_and_tables()
    create_db_and_tables()
    seed()

    session = next(get_session())

    print("\n── Consulta 1: Pokémon de alto nivel (>= 70) ──")
    for p in pokemon_alto_nivel(session):
        print(f"  {p.nombre} | nivel {p.nivel} | apodo: {p.apodo or '—'}")

    print("\n── Consulta 2: Campeones de Paldea ──")
    for e in campeones_por_region(session, "Paldea"):
        print(f"  {e.nombre} | insignias: {e.insignias}")

    print("\n── Consulta 3: Pokémon shiny con apodo ──")
    for nombre, apodo, nivel, entrenador in shiny_con_apodo(session):
        print(f"  {nombre} ({apodo}) | nivel {nivel} | entrenador: {entrenador}")

    print("\n── Consulta 4: Promedio de nivel por entrenador ──")
    for nombre, promedio in promedio_nivel_por_entrenador(session):
        print(f"  {nombre}: {promedio}")

    print("\n── Consulta 5: Pokémon por tipo ──")
    for tipo, cantidad in conteo_pokemon_por_tipo(session):
        print(f"  {tipo}: {cantidad}")

    print("\n── Consulta 6: Estadísticas de batallas ──")
    for nombre, total, victorias, derrotas in estadisticas_batallas(session):
        print(
            f"  {nombre} | total: {total} | victorias: {victorias} | derrotas: {derrotas}"
        )

    print("\n── Consulta 7: Región con mayor promedio de insignias ──")
    nombre_region, promedio = region_mas_insignias(session)
    print(f"  {nombre_region}: {promedio}")

    print("\n── Consulta 8: Pokémon más fuerte por entrenador  ──")
    for row in consulta_libre(session):
        shiny = "shiny" if row["es_shiny"] else "  "
        print(
            f"  {shiny} {row['entrenador']:10} → {row['pokemon']:15} (nivel {row['nivel']})"
        )


if __name__ == "__main__":
    main()
