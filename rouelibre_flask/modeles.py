"""Modèles SQLAlchemy de RoueLibre (fournis : l'objet du TP est Flask, pas l'ORM)."""
from sqlalchemy import CheckConstraint, ForeignKey
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Station(Base):
    __tablename__ = "stations"
    __table_args__ = (CheckConstraint("capacite > 0"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    nom: Mapped[str] = mapped_column(unique=True)
    arrondissement: Mapped[int]
    capacite: Mapped[int]

    def en_dict(self):
        return {"id": self.id, "nom": self.nom,
                "arrondissement": self.arrondissement, "capacite": self.capacite}


class Trajet(Base):
    __tablename__ = "trajets"
    __table_args__ = (
        CheckConstraint("duree_min > 0"),
        CheckConstraint("type_velo IN ('mécanique', 'électrique')"),
        CheckConstraint("station_depart <> station_arrivee"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)
    station_depart: Mapped[int] = mapped_column(ForeignKey("stations.id"))
    station_arrivee: Mapped[int] = mapped_column(ForeignKey("stations.id"))
    type_velo: Mapped[str]
    duree_min: Mapped[int]
    debut: Mapped[str]

    depart: Mapped[Station] = relationship(foreign_keys=[station_depart], lazy="joined")
    arrivee: Mapped[Station] = relationship(foreign_keys=[station_arrivee], lazy="joined")

    def en_dict(self):
        return {"id": self.id,
                "station_depart": self.station_depart, "depart": self.depart.nom,
                "station_arrivee": self.station_arrivee, "arrivee": self.arrivee.nom,
                "type_velo": self.type_velo, "duree_min": self.duree_min, "debut": self.debut}
