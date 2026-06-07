from typing import Optional
from sqlmodel import SQLModel, Field, Relationship

class PokemonTipo(SQLModel, table = True):
    pokemon_id: int = Field(foreign_key="pokemon.id", primary_key=True)
    tipo_id: int = Field(foreign_key="tipo.id", primary_key=True)

class Participacion(SQLModel, table = True):
    entrenador_id: int = Field(foreign_key="entrenador.id", primary_key=True)
    batalla_id: int = Field(foreign_key="batalla.id", primary_key=True)
    resultado: str # "victoria" | "derrota" | "empate"

class Region(SQLModel, table = True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True)
    generacion: int 
    descripcion: Optional[str] = None

class Entrenador(SQLModel, table = True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str 
    edad: int = Field(ge=10)
    insignias: int = Field(ge=0, le=8)
    es_campeon: Optional[bool] = None
    region_id: int = Field(foreign_key="region.id") 

class Pokemon(SQLModel, table = True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str 
    nivel: int = Field(ge=1, le=100)
    puntos_vida: int = Field(gt=0)
    es_shiny: Optional[bool] = Field(default=False)
    apodo: Optional[str] = None
    entrenador_id: int = Field(foreign_key="entrenador.id")

class Tipo(SQLModel, table = True):
    id: Optional[int] = Field(default=None, primary_key=True)
    nombre: str = Field(unique=True)
    color_hex: Optional[str] = None


class Batalla(SQLModel, table = True)
    id: Optional[int] = Field(default=None, primary_key=True)
    fecha: str # YYYY-MM-DD
    lugar: str 
    rondas: int = Field(gt=0)
    ganador_id: Optional[int] = Field(default=None, foreign_key="entrenador.id")








