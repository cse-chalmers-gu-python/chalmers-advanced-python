from dataclasses import dataclass
from pathlib import Path
import json

# This is not a true Django model (not connected to database).
# It is a thin wrapper around JSON file which provides an API similar to Django's model API.

class PersonRepository:
    FILE = Path("nobel/nobel.json")

    @classmethod
    def _load(cls) -> list["Person"]:
        with cls.FILE.open(encoding="utf-8") as f:
            data = json.load(f)

        return [Person(**item) for item in data]

    @classmethod
    def all(cls) -> list["Person"]:
        return cls._load()

    @classmethod
    def filter(cls, **kwargs) -> list["Person"]:
        results = cls._load()

        for field, value in kwargs.items():
            results = [
                item
                for item in results
                if value in getattr(item, field)
            ]

        return results

@dataclass(frozen=True)
class Person():
    name: str
    gender: str
    prize: str
    year: int
    birth: int
    death: int | None
    country: str

    objects = PersonRepository
