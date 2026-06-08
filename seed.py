"""Poblado de la base de datos con datos reales del universo Pokémon."""

from sqlmodel import Session, select

from database import engine
from models import (
    Batalla,
    Entrenador,
    Participacion,
    Pokemon,
    PokemonTipo,
    Region,
    Tipo,
)


def seed_regiones(session: Session) -> list[Region]:
    """Inserta las 4 regiones más recientes del mundo Pokémon."""
    regiones = [
        Region(
            nombre="Paldea",
            generacion=9,
            descripcion="Región inspirada en España, hogar de la academia Naranja.",
        ),
        Region(
            nombre="Hisui",
            generacion=8,
            descripcion="Versión ancestral de Sinnoh, época de los primeros entrenadores.",
        ),
        Region(
            nombre="Galar",
            generacion=8,
            descripcion="Región inspirada en Reino Unido, famosa por el Dinamax.",
        ),
        Region(
            nombre="Alola",
            generacion=7,
            descripcion="Región tropical formada por cuatro islas principales.",
        ),
    ]
    session.add_all(regiones)
    session.commit()
    for r in regiones:
        session.refresh(r)
    return regiones


def seed_tipos(session: Session) -> list[Tipo]:
    """Inserta los tipos elementales con su color representativo."""
    tipos = [
        Tipo(nombre="Fuego"),
        Tipo(nombre="Agua"),
        Tipo(nombre="Eléctrico"),
        Tipo(nombre="Planta"),
        Tipo(nombre="Psíquico"),
        Tipo(nombre="Normal"),
        Tipo(nombre="Volador"),
        Tipo(nombre="Veneno"),
        Tipo(nombre="Dragón"),
        Tipo(nombre="Fantasma"),
        Tipo(nombre="Acero"),
        Tipo(nombre="Hada"),
    ]
    session.add_all(tipos)
    session.commit()
    for t in tipos:
        session.refresh(t)
    return tipos


def seed_entrenadores(session: Session, regiones: list[Region]) -> list[Entrenador]:
    """Inserta 8 entrenadores distribuidos entre las regiones."""
    r = {reg.nombre: reg for reg in regiones}

    entrenadores = [
        # Paldea (2 entrenadores, 2 campeones)
        Entrenador(
            nombre="Nemona",
            edad=16,
            insignias=8,
            es_campeon=True,
            region_id=r["Paldea"].id,
        ),
        Entrenador(
            nombre="Florian",
            edad=15,
            insignias=8,
            es_campeon=True,
            region_id=r["Paldea"].id,
        ),
        # Hisui
        Entrenador(
            nombre="Akari",
            edad=14,
            insignias=6,
            es_campeon=False,
            region_id=r["Hisui"].id,
        ),
        Entrenador(
            nombre="Volo",
            edad=20,
            insignias=7,
            es_campeon=False,
            region_id=r["Hisui"].id,
        ),
        # Galar
        Entrenador(
            nombre="Gloria",
            edad=14,
            insignias=8,
            es_campeon=True,
            region_id=r["Galar"].id,
        ),
        Entrenador(
            nombre="Hop",
            edad=14,
            insignias=4,
            es_campeon=False,
            region_id=r["Galar"].id,
        ),
        # Alola
        Entrenador(
            nombre="Elio",
            edad=13,
            insignias=7,
            es_campeon=False,
            region_id=r["Alola"].id,
        ),
        Entrenador(
            nombre="Hau",
            edad=13,
            insignias=5,
            es_campeon=False,
            region_id=r["Alola"].id,
        ),
    ]
    session.add_all(entrenadores)
    session.commit()
    for e in entrenadores:
        session.refresh(e)
    return entrenadores


def seed_pokemons(session: Session, entrenadores: list[Entrenador]) -> list[Pokemon]:
    """Inserta 20 Pokémon distribuidos entre los entrenadores."""
    e = {ent.nombre: ent for ent in entrenadores}

    pokemons = [
        # Nemona (niveles altos, 1 shiny, 1 apodo)
        Pokemon(
            nombre="Pikachu",
            nivel=85,
            puntos_vida=211,
            es_shiny=False,
            apodo="Chispa",
            entrenador_id=e["Nemona"].id,
        ),
        Pokemon(
            nombre="Charizard",
            nivel=90,
            puntos_vida=297,
            es_shiny=True,
            entrenador_id=e["Nemona"].id,
        ),
        Pokemon(
            nombre="Solgaleo",
            nivel=80,
            puntos_vida=350,
            es_shiny=False,
            entrenador_id=e["Nemona"].id,
        ),
        # Florian
        Pokemon(
            nombre="Mewtwo",
            nivel=95,
            puntos_vida=416,
            es_shiny=True,
            apodo="MewDos",
            entrenador_id=e["Florian"].id,
        ),
        Pokemon(
            nombre="Gyarados",
            nivel=75,
            puntos_vida=333,
            es_shiny=False,
            entrenador_id=e["Florian"].id,
        ),
        Pokemon(
            nombre="Arceus",
            nivel=100,
            puntos_vida=450,
            es_shiny=False,
            entrenador_id=e["Florian"].id,
        ),
        # Akari (niveles bajos)
        Pokemon(
            nombre="Starmie",
            nivel=18,
            puntos_vida=128,
            es_shiny=False,
            entrenador_id=e["Akari"].id,
        ),
        Pokemon(
            nombre="Lapras",
            nivel=15,
            puntos_vida=130,
            es_shiny=False,
            entrenador_id=e["Akari"].id,
        ),
        Pokemon(
            nombre="Squirtle",
            nivel=12,
            puntos_vida=88,
            es_shiny=False,
            entrenador_id=e["Akari"].id,
        ),
        # Volo
        Pokemon(
            nombre="Rampardos",
            nivel=45,
            puntos_vida=222,
            es_shiny=False,
            entrenador_id=e["Volo"].id,
        ),
        Pokemon(
            nombre="Gardevoir",
            nivel=50,
            puntos_vida=230,
            es_shiny=True,
            entrenador_id=e["Volo"].id,
        ),
        # Gloria
        Pokemon(
            nombre="Bulbasaur",
            nivel=20,
            puntos_vida=105,
            es_shiny=False,
            entrenador_id=e["Gloria"].id,
        ),
        Pokemon(
            nombre="Mega Altaria",
            nivel=55,
            puntos_vida=270,
            es_shiny=False,
            entrenador_id=e["Gloria"].id,
        ),
        Pokemon(
            nombre="Togekiss",
            nivel=60,
            puntos_vida=290,
            es_shiny=False,
            entrenador_id=e["Gloria"].id,
        ),
        # Hop (niveles bajos)
        Pokemon(
            nombre="Piplup",
            nivel=10,
            puntos_vida=72,
            es_shiny=False,
            entrenador_id=e["Hop"].id,
        ),
        Pokemon(
            nombre="Gengar",
            nivel=65,
            puntos_vida=276,
            es_shiny=False,
            entrenador_id=e["Hop"].id,
        ),
        # Elio
        Pokemon(
            nombre="Darkrai",
            nivel=88,
            puntos_vida=360,
            es_shiny=False,
            entrenador_id=e["Elio"].id,
        ),
        Pokemon(
            nombre="Giratina",
            nivel=92,
            puntos_vida=395,
            es_shiny=False,
            entrenador_id=e["Elio"].id,
        ),
        # Hau
        Pokemon(
            nombre="Garchomp",
            nivel=98,
            puntos_vida=407,
            es_shiny=False,
            entrenador_id=e["Hau"].id,
        ),
        Pokemon(
            nombre="Lucario",
            nivel=82,
            puntos_vida=310,
            es_shiny=False,
            entrenador_id=e["Hau"].id,
        ),
    ]
    session.add_all(pokemons)
    session.commit()
    for p in pokemons:
        session.refresh(p)
    return pokemons


def seed_pokemon_tipos(
    session: Session, pokemons: list[Pokemon], tipos: list[Tipo]
) -> None:
    """Asigna tipos a cada Pokémon (al menos 6 con dos tipos)."""
    t = {tipo.nombre: tipo for tipo in tipos}
    p = {poke.nombre: poke for poke in pokemons}

    asignaciones = [
        # Pikachu — Eléctrico
        PokemonTipo(pokemon_id=p["Pikachu"].id, tipo_id=t["Eléctrico"].id),
        # Charizard — Fuego + Volador
        PokemonTipo(pokemon_id=p["Charizard"].id, tipo_id=t["Fuego"].id),
        PokemonTipo(pokemon_id=p["Charizard"].id, tipo_id=t["Volador"].id),
        # Solgaleo — Psíquico + Acero
        PokemonTipo(pokemon_id=p["Solgaleo"].id, tipo_id=t["Psíquico"].id),
        PokemonTipo(pokemon_id=p["Solgaleo"].id, tipo_id=t["Acero"].id),
        # Mewtwo — Psíquico
        PokemonTipo(pokemon_id=p["Mewtwo"].id, tipo_id=t["Psíquico"].id),
        # Gyarados — Agua + Volador
        PokemonTipo(pokemon_id=p["Gyarados"].id, tipo_id=t["Agua"].id),
        PokemonTipo(pokemon_id=p["Gyarados"].id, tipo_id=t["Volador"].id),
        # Arceus — Normal
        PokemonTipo(pokemon_id=p["Arceus"].id, tipo_id=t["Normal"].id),
        # Starmie — Agua + Psíquico
        PokemonTipo(pokemon_id=p["Starmie"].id, tipo_id=t["Agua"].id),
        PokemonTipo(pokemon_id=p["Starmie"].id, tipo_id=t["Psíquico"].id),
        # Lapras — Agua
        PokemonTipo(pokemon_id=p["Lapras"].id, tipo_id=t["Agua"].id),
        # Squirtle — Agua
        PokemonTipo(pokemon_id=p["Squirtle"].id, tipo_id=t["Agua"].id),
        # Rampardos — Normal
        PokemonTipo(pokemon_id=p["Rampardos"].id, tipo_id=t["Normal"].id),
        # Gardevoir — Psíquico + Hada
        PokemonTipo(pokemon_id=p["Gardevoir"].id, tipo_id=t["Psíquico"].id),
        PokemonTipo(pokemon_id=p["Gardevoir"].id, tipo_id=t["Hada"].id),
        # Bulbasaur — Planta + Veneno
        PokemonTipo(pokemon_id=p["Bulbasaur"].id, tipo_id=t["Planta"].id),
        PokemonTipo(pokemon_id=p["Bulbasaur"].id, tipo_id=t["Veneno"].id),
        # Mega Altaria — Dragón + Hada
        PokemonTipo(pokemon_id=p["Mega Altaria"].id, tipo_id=t["Dragón"].id),
        PokemonTipo(pokemon_id=p["Mega Altaria"].id, tipo_id=t["Hada"].id),
        # Togekiss — Normal + Volador
        PokemonTipo(pokemon_id=p["Togekiss"].id, tipo_id=t["Normal"].id),
        PokemonTipo(pokemon_id=p["Togekiss"].id, tipo_id=t["Volador"].id),
        # Piplup — Agua
        PokemonTipo(pokemon_id=p["Piplup"].id, tipo_id=t["Agua"].id),
        # Gengar — Fantasma + Veneno
        PokemonTipo(pokemon_id=p["Gengar"].id, tipo_id=t["Fantasma"].id),
        PokemonTipo(pokemon_id=p["Gengar"].id, tipo_id=t["Veneno"].id),
        # Darkrai — Fantasma
        PokemonTipo(pokemon_id=p["Darkrai"].id, tipo_id=t["Fantasma"].id),
        # Giratina — Fantasma + Dragón
        PokemonTipo(pokemon_id=p["Giratina"].id, tipo_id=t["Fantasma"].id),
        PokemonTipo(pokemon_id=p["Giratina"].id, tipo_id=t["Dragón"].id),
        # Garchomp — Dragón
        PokemonTipo(pokemon_id=p["Garchomp"].id, tipo_id=t["Dragón"].id),
        # Lucario — Acero
        PokemonTipo(pokemon_id=p["Lucario"].id, tipo_id=t["Acero"].id),
    ]
    session.add_all(asignaciones)
    session.commit()


def seed_batallas(session: Session, entrenadores: list[Entrenador]) -> list[Batalla]:
    """Inserta 6 batallas con sus participaciones."""
    e = {ent.nombre: ent for ent in entrenadores}

    # Definimos (entrenador1, entrenador2, ganador o None, fecha, lugar, rondas)
    datos_batallas = [
        ("Nemona", "Florian", "Nemona", "2026-01-10", "Liga Pokémon de Paldea", 6),
        ("Nemona", "Volo", "Nemona", "2026-02-15", "Estadio de Hisui", 5),
        ("Gloria", "Florian", "Gloria", "2026-03-20", "Torre Batalla de Galar", 4),
        ("Akari", "Hau", "Hau", "2026-04-05", "Gimnasio de Alola", 3),
        ("Hop", "Gloria", "Gloria", "2026-05-18", "Ruta 9 de Galar", 4),
        ("Volo", "Elio", None, "2026-06-30", "Coliseo de Hisui", 6),  # empate
    ]

    batallas = []
    for e1_nombre, e2_nombre, ganador_nombre, fecha, lugar, rondas in datos_batallas:
        ganador_id = e[ganador_nombre].id if ganador_nombre else None
        batalla = Batalla(
            fecha=fecha,
            lugar=lugar,
            rondas=rondas,
            ganador_id=ganador_id,
        )
        session.add(batalla)
        session.commit()
        session.refresh(batalla)

        # Participaciones
        if ganador_nombre is None:
            res1, res2 = "empate", "empate"
        elif ganador_nombre == e1_nombre:
            res1, res2 = "victoria", "derrota"
        else:
            res1, res2 = "derrota", "victoria"

        session.add(
            Participacion(
                entrenador_id=e[e1_nombre].id,
                batalla_id=batalla.id,
                resultado=res1,
            )
        )
        session.add(
            Participacion(
                entrenador_id=e[e2_nombre].id,
                batalla_id=batalla.id,
                resultado=res2,
            )
        )
        session.commit()
        batallas.append(batalla)

    return batallas


# Función Principal


def seed() -> None:
    """Puebla la base de datos. Si ya tiene datos, no duplica registros."""
    with Session(engine) as session:
        # Verificar si ya existen datos
        if session.exec(select(Region)).first():
            print("La base de datos ya tiene datos. Omitiendo seed.")
            return

        print("Poblando base de datos...")
        regiones = seed_regiones(session)
        tipos = seed_tipos(session)
        entrenadores = seed_entrenadores(session, regiones)
        pokemons = seed_pokemons(session, entrenadores)
        seed_pokemon_tipos(session, pokemons, tipos)
        seed_batallas(session, entrenadores)
        print("Seed completado exitosamente.")
