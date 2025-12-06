from typing import List, Optional

from sqlmodel import Session

from app.models import Address, AddressCreate, AddressUpdate
from app.repositories.address_repository import AddressRepository
from app.repositories.person_repository import PersonRepository


class AddressService:
    def __init__(self, session: Session):
        self.repository = AddressRepository(session)
        self.person_repository = PersonRepository(session)

    def create_address(self, address_create: AddressCreate) -> Address:
        # Verificar se pessoa existe
        pessoa = self.person_repository.get_by_id(address_create.pessoa_id)
        if not pessoa:
            raise ValueError(f"Pessoa com ID {address_create.pessoa_id} não existe")

        endereco = Address(**address_create.dict())
        return self.repository.create(endereco)

    def get_address_by_id(self, address_id: int) -> Optional[Address]:
        return self.repository.get_by_id(address_id)

    def get_addresses_by_person(self, person_id: int) -> List[Address]:
        return self.repository.get_by_person_id(person_id)

    def list_addresses(self, offset: int = 0, limit: int = 100) -> List[Address]:
        return self.repository.get_all(offset, limit)

    def update_address(self, address_id: int, address_update: AddressUpdate) -> Optional[Address]:
        endereco_data = address_update.dict(exclude_unset=True)
        return self.repository.update(address_id, endereco_data)

    def delete_address(self, address_id: int) -> bool:
        return self.repository.delete(address_id)
