from typing import List, Optional

from sqlmodel import Session, select

from app.models import Address
from app.repositories.base_repository import BaseRepository


class AddressRepository(BaseRepository[Address]):
    def __init__(self, session: Session):
        super().__init__(Address, session)

    def get_by_person_id(self, person_id: int) -> List[Address]:
        statement = select(Address).where(Address.pessoa_id == person_id)
        return self.session.exec(statement).all()

    def update(self, address_id: int, data: dict) -> Optional[Address]:
        return super().update(address_id, data)
