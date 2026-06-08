"""Consultas SQLModel para la base de datos Pokédex."""

from sqlalchemy import case, text
from sqlmodel import Session, func, select

from models import (
    Entrenador,
    Participacion,
    Pokemon,
    PokemonTipo,
    Region,
    Tipo,
)


# Consultas con filtros (WHERE)


def pokemon_alto_nivel(session: Session, umbral: int = 70) -> list[Pokemon]:
    """Retorna Pokémon cuyo nivel sea mayor o igual al umbral, orden descendente."""
    statement = (
        select(Pokemon).where(Pokemon.nivel >= umbral).order_by(Pokemon.nivel.desc())
    )
    return list(session.exec(statement).all())


def campeones_por_region(session: Session, nombre_region: str) -> list[Entrenador]:
    """Retorna entrenadores campeones de la región indicada."""
    statement = (
        select(Entrenador)
        .join(Region)
        .where(
            Region.nombre == nombre_region,
            Entrenador.es_campeon == True,  # noqa: E712
        )
    )
    return list(session.exec(statement).all())


def shiny_con_apodo(session: Session) -> list[tuple[str, str, int, str]]:
    """Retorna (nombre_pokemon, apodo, nivel, nombre_entrenador) de shiny con apodo."""
    statement = (
        select(
            Pokemon.nombre,
            Pokemon.apodo,
            Pokemon.nivel,
            Entrenador.nombre,
        )
        .join(Entrenador, Pokemon.entrenador_id == Entrenador.id)
        .where(
            Pokemon.es_shiny == True,  # noqa: E712
            Pokemon.apodo.is_not(None),  # type: ignore[union-attr]
        )
    )
    return list(session.exec(statement).all())


# Consultas con agregaciones


def promedio_nivel_por_entrenador(session: Session) -> list[tuple[str, float]]:
    """Retorna (nombre_entrenador, promedio_nivel) ordenado de mayor a menor."""
    statement = (
        select(
            Entrenador.nombre,
            func.round(func.avg(Pokemon.nivel), 2).label("promedio"),
        )
        .join(Pokemon, Pokemon.entrenador_id == Entrenador.id)
        .group_by(Entrenador.id)
        .order_by(func.avg(Pokemon.nivel).desc())
    )
    return list(session.exec(statement).all())


def conteo_pokemon_por_tipo(session: Session) -> list[tuple[str, int]]:
    """Retorna (nombre_tipo, cantidad_pokemon) ordenado de mayor a menor."""
    statement = (
        select(
            Tipo.nombre,
            func.count(PokemonTipo.pokemon_id).label("cantidad"),
        )
        .join(PokemonTipo, PokemonTipo.tipo_id == Tipo.id)
        .group_by(Tipo.id)
        .order_by(func.count(PokemonTipo.pokemon_id).desc())
    )
    return list(session.exec(statement).all())


def estadisticas_batallas(
    session: Session,
) -> list[tuple[str, int, int, int]]:
    """Retorna (nombre, total_batallas, victorias, derrotas) por entrenador."""
    statement = (
        select(
            Entrenador.nombre,
            func.count(Participacion.batalla_id).label("total"),
            func.sum(case((Participacion.resultado == "victoria", 1), else_=0)).label(
                "victorias"
            ),
            func.sum(case((Participacion.resultado == "derrota", 1), else_=0)).label(
                "derrotas"
            ),
        )
        .join(Participacion, Participacion.entrenador_id == Entrenador.id)
        .group_by(Entrenador.id)
        .order_by(func.count(Participacion.batalla_id).desc())
    )
    return list(session.exec(statement).all())


def region_mas_insignias(session: Session) -> tuple[str, float]:
    """Retorna (nombre_region, promedio_insignias) de la región con mayor promedio."""
    statement = (
        select(
            Region.nombre,
            func.round(func.avg(Entrenador.insignias), 2).label("promedio"),
        )
        .join(Entrenador, Entrenador.region_id == Region.id)
        .group_by(Region.id)
        .order_by(
            func.avg(Entrenador.insignias).desc(),
            Region.nombre.asc(),
        )
    )
    result = session.exec(statement).first()
    assert result is not None, "No hay regiones con entrenadores."
    return result  # type: ignore[return-value]


# Consulta libre con SQL crudo


def consulta_libre(session: Session) -> list[dict]:
    """
    Retorna el Pokémon de mayor nivel de cada entrenador usando ROW_NUMBER().
    Devuelve entrenador, nombre del Pokémon, nivel y si es shiny.
    """
    sql = text(
        """
        SELECT
            e.nombre  AS entrenador,
            p.nombre  AS pokemon,
            p.nivel,
            p.es_shiny
        FROM (
            SELECT
                *,
                ROW_NUMBER() OVER (
                    PARTITION BY entrenador_id
                    ORDER BY nivel DESC
                ) AS rn
            FROM pokemon
        ) AS p
        JOIN entrenador AS e ON e.id = p.entrenador_id
        WHERE p.rn = 1
        ORDER BY p.nivel DESC
        """
    )
    rows = session.exec(sql).mappings().all()  # type: ignore[arg-type]
    return [dict(row) for row in rows]
