from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.database import get_session
from app.models import PersonCreate, PersonPublic, PersonUpdate, AddressPublic
from app.services.person_service import PersonService

router = APIRouter(prefix="/pessoas", tags=["Pessoas"])


def get_person_service(session: Session = Depends(get_session)) -> PersonService:
    return PersonService(session)


@router.post("/", response_model=PersonPublic, status_code=status.HTTP_201_CREATED)
def criar_pessoa(
    pessoa_create: PersonCreate,
    service: PersonService = Depends(get_person_service),
) -> PersonPublic:
    try:
        pessoa = service.create_person(pessoa_create)
        return PersonPublic(
            id=pessoa.id,
            nome=pessoa.nome,
            idade=pessoa.idade,
            email=pessoa.email,
            enderecos=[],
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/", response_model=List[PersonPublic])
def listar_pessoas(
    offset: int = 0,
    limit: int = 100,
    service: PersonService = Depends(get_person_service),
) -> List[PersonPublic]:
    pessoas = service.list_persons(offset, limit)
    return [
        PersonPublic(
            id=p.id,
            nome=p.nome,
            idade=p.idade,
            email=p.email,
            enderecos=[
                AddressPublic(
                    id=e.id,
                    logradouro=e.logradouro,
                    numero=e.numero,
                    estado=e.estado,
                    cidade=e.cidade,
                    bairro=e.bairro,
                    pessoa_id=e.pessoa_id,
                )
                for e in p.enderecos
            ],
        )
        for p in pessoas
    ]


@router.get("/{pessoa_id}", response_model=PersonPublic)
def obter_pessoa(
    pessoa_id: int,
    service: PersonService = Depends(get_person_service),
) -> PersonPublic:
    pessoa = service.get_person_by_id(pessoa_id)
    if not pessoa:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pessoa não encontrada")

    return PersonPublic(
        id=pessoa.id,
        nome=pessoa.nome,
        idade=pessoa.idade,
        email=pessoa.email,
        enderecos=[
            AddressPublic(
                id=e.id,
                logradouro=e.logradouro,
                numero=e.numero,
                estado=e.estado,
                cidade=e.cidade,
                bairro=e.bairro,
                pessoa_id=e.pessoa_id,
            )
            for e in pessoa.enderecos
        ],
    )


@router.patch("/{pessoa_id}", response_model=PersonPublic)
def atualizar_pessoa(
    pessoa_id: int,
    pessoa_update: PersonUpdate,
    service: PersonService = Depends(get_person_service),
) -> PersonPublic:
    try:
        pessoa = service.update_person(pessoa_id, pessoa_update)
        if not pessoa:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pessoa não encontrada")

        return PersonPublic(
            id=pessoa.id,
            nome=pessoa.nome,
            idade=pessoa.idade,
            email=pessoa.email,
            enderecos=[
                AddressPublic(
                    id=e.id,
                    logradouro=e.logradouro,
                    numero=e.numero,
                    estado=e.estado,
                    cidade=e.cidade,
                    bairro=e.bairro,
                    pessoa_id=e.pessoa_id,
                )
                for e in pessoa.enderecos
            ],
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.delete("/{pessoa_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_pessoa(
    pessoa_id: int,
    service: PersonService = Depends(get_person_service),
) -> None:
    success = service.delete_person(pessoa_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Pessoa não encontrada")
