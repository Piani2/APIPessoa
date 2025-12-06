from typing import List, Optional

from sqlmodel import Session

from app.models import Person, PersonCreate, PersonUpdate, AddressPublic
from app.repositories.person_repository import PersonRepository


class PersonService:
    def __init__(self, session: Session):
        self.repository = PersonRepository(session)

    def create_person(self, person_create: PersonCreate) -> Person:
        # Verificar se email já existe
        existing = self.repository.get_by_email(person_create.email)
        if existing:
            raise ValueError(f"Email {person_create.email} já cadastrado")

        pessoa = Person(**person_create.dict())
        return self.repository.create(pessoa)

    def get_person_by_id(self, person_id: int) -> Optional[Person]:
        return self.repository.get_by_id(person_id)

    def list_persons(self, offset: int = 0, limit: int = 100) -> List[Person]:
        return self.repository.get_all(offset, limit)

    def update_person(self, person_id: int, person_update: PersonUpdate) -> Optional[Person]:
        # Se email foi alterado, verificar duplicidade
        if person_update.email:
            existing = self.repository.get_by_email(person_update.email)
            if existing and existing.id != person_id:
                raise ValueError(f"Email {person_update.email} já cadastrado")

        pessoa_data = person_update.dict(exclude_unset=True)
        return self.repository.update(person_id, pessoa_data)

    def delete_person(self, person_id: int) -> bool:
        return self.repository.delete(person_id)
