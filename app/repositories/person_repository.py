from typing import Optional

from sqlmodel import Session, select

from app.models import Person
from app.repositories.base_repository import BaseRepository


class PersonRepository(BaseRepository[Person]):
    def __init__(self, session: Session):
        super().__init__(Person, session)

    def get_by_email(self, email: str) -> Optional[Person]:
        statement = select(Person).where(Person.email == email)
        return self.session.exec(statement).first()

    def update(self, person_id: int, data: dict) -> Optional[Person]:
        return super().update(person_id, data)
