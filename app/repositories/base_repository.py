from typing import Generic, List, Optional, Type, TypeVar

from sqlmodel import Session, SQLModel, select

TModel = TypeVar("TModel", bound=SQLModel)


class BaseRepository(Generic[TModel]):
    def __init__(self, model: Type[TModel], session: Session):
        self.model = model
        self.session = session

    def create(self, entity: TModel) -> TModel:
        self.session.add(entity)
        self.session.commit()
        self.session.refresh(entity)
        return entity

    def get_by_id(self, entity_id: int) -> Optional[TModel]:
        return self.session.get(self.model, entity_id)

    def get_all(self, offset: int = 0, limit: int = 100) -> List[TModel]:
        statement = select(self.model).offset(offset).limit(limit)
        return self.session.exec(statement).all()

    def update(self, entity_id: int, data: dict) -> Optional[TModel]:
        entity = self.get_by_id(entity_id)
        if not entity:
            return None
        for key, value in data.items():
            setattr(entity, key, value)
        self.session.add(entity)
        self.session.commit()
        self.session.refresh(entity)
        return entity

    def delete(self, entity_id: int) -> bool:
        entity = self.get_by_id(entity_id)
        if not entity:
            return False
        self.session.delete(entity)
        self.session.commit()
        return True
