from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Text, Date, DateTime, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, date
from typing import Optional, List

db = SQLAlchemy()


class User(db.Model):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    avatar_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    created_at: Mapped[Optional[datetime]] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[Optional[datetime]] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    favorites: Mapped[List["Favorite"]] = relationship(back_populates="user")

    def serialize(self):
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "avatar_url": self.avatar_url,
            "created_at": self.created_at.isoformat() if self.created_at else None,
            "updated_at": self.updated_at.isoformat() if self.updated_at else None,
        }


class Planet(db.Model):
    __tablename__ = "planets"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    climate: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    terrain: Mapped[Optional[str]] = mapped_column(String(250), nullable=True)
    population: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)

    characters: Mapped[List["Character"]] = relationship(back_populates="homeworld")
    species: Mapped[List["Species"]] = relationship(back_populates="homeworld")
    organizations: Mapped[List["Organization"]] = relationship(back_populates="headquarters_planet")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "climate": self.climate,
            "terrain": self.terrain,
            "population": self.population,
        }


class Species(db.Model):
    __tablename__ = "species"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    language: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    homeworld_id: Mapped[Optional[int]] = mapped_column(ForeignKey("planets.id"), nullable=True)
    homeworld: Mapped[Optional["Planet"]] = relationship(back_populates="species")
    characters: Mapped[List["Character"]] = relationship(back_populates="species")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "classification": self.classification,
            "language": self.language,
            "homeworld_id": self.homeworld_id,
        }


class Organization(db.Model):
    __tablename__ = "organizations"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    type: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    logo_url: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    founded_year: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    headquarters_planet_id: Mapped[Optional[int]] = mapped_column(ForeignKey("planets.id"), nullable=True)

    headquarters_planet: Mapped[Optional["Planet"]] = relationship(back_populates="organizations")
    characters: Mapped[List["Character"]] = relationship(back_populates="organization")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "type": self.type,
            "description": self.description,
            "logo_url": self.logo_url,
            "founded_year": self.founded_year,
            "headquarters_planet_id": self.headquarters_planet_id,
        }


class Character(db.Model):
    __tablename__ = "characters"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    height: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    mass: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    hair_color: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    eye_color: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    birth_year: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    gender: Mapped[Optional[str]] = mapped_column(String(25), nullable=True)
    homeworld_id: Mapped[Optional[int]] = mapped_column(ForeignKey("planets.id"), nullable=True)
    species_id: Mapped[Optional[int]] = mapped_column(ForeignKey("species.id"), nullable=True)
    organization_id: Mapped[Optional[int]] = mapped_column(ForeignKey("organizations.id"), nullable=True)

    homeworld: Mapped[Optional["Planet"]] = relationship(back_populates="characters")
    species: Mapped[Optional["Species"]] = relationship(back_populates="characters")
    organization: Mapped[Optional["Organization"]] = relationship(back_populates="characters")
    films: Mapped[List["CharacterFilm"]] = relationship(back_populates="character")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "height": self.height,
            "mass": self.mass,
            "hair_color": self.hair_color,
            "eye_color": self.eye_color,
            "birth_year": self.birth_year,
            "gender": self.gender,
            "homeworld_id": self.homeworld_id,
            "species_id": self.species_id,
            "organization_id": self.organization_id,
        }


class Film(db.Model):
    __tablename__ = "films"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False)
    episode_number: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    director: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    producer: Mapped[Optional[str]] = mapped_column(String(200), nullable=True)
    release_date: Mapped[Optional[date]] = mapped_column(Date, nullable=True)
    opening_crawl: Mapped[Optional[str]] = mapped_column(Text, nullable=True)

    characters: Mapped[List["CharacterFilm"]] = relationship(back_populates="film")

    def serialize(self):
        return {
            "id": self.id,
            "title": self.title,
            "episode_number": self.episode_number,
            "director": self.director,
            "producer": self.producer,
            "release_date": self.release_date.isoformat() if self.release_date else None,
            "opening_crawl": self.opening_crawl,
        }


class CharacterFilm(db.Model):
    __tablename__ = "character_films"

    id: Mapped[int] = mapped_column(primary_key=True)
    character_id: Mapped[int] = mapped_column(ForeignKey("characters.id"), nullable=False)
    film_id: Mapped[int] = mapped_column(ForeignKey("films.id"), nullable=False)

    character: Mapped["Character"] = relationship(back_populates="films")
    film: Mapped["Film"] = relationship(back_populates="characters")

    def serialize(self):
        return {
            "id": self.id,
            "character_id": self.character_id,
            "film_id": self.film_id,
        }


class Starship(db.Model):
    __tablename__ = "starships"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    model: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    hyperdrive_rating: Mapped[Optional[str]] = mapped_column(String(20), nullable=True)
    starship_class: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "model": self.model,
            "hyperdrive_rating": self.hyperdrive_rating,
            "starship_class": self.starship_class,
        }


class Vehicle(db.Model):
    __tablename__ = "vehicles"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    model: Mapped[Optional[str]] = mapped_column(String(100), nullable=True)
    max_speed: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)
    vehicle_class: Mapped[Optional[str]] = mapped_column(String(50), nullable=True)

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "model": self.model,
            "max_speed": self.max_speed,
            "vehicle_class": self.vehicle_class,
        }


class Favorite(db.Model):
    __tablename__ = "favorites"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    item_type: Mapped[str] = mapped_column(String(20), nullable=False)
    item_id: Mapped[int] = mapped_column(Integer, nullable=False)

    user: Mapped["User"] = relationship(back_populates="favorites")

    def serialize(self):
        return {
            "id": self.id,
            "user_id": self.user_id,
            "item_type": self.item_type,
            "item_id": self.item_id,
        }
