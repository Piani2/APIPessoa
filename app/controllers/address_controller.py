from typing import List

from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session

from app.database import get_session
from app.models import AddressCreate, AddressPublic, AddressUpdate
from app.services.address_service import AddressService

router = APIRouter(prefix="/enderecos", tags=["Endereços"])


def get_address_service(session: Session = Depends(get_session)) -> AddressService:
    return AddressService(session)


@router.post("/", response_model=AddressPublic, status_code=status.HTTP_201_CREATED)
def criar_endereco(
    endereco_create: AddressCreate,
    service: AddressService = Depends(get_address_service),
) -> AddressPublic:
    try:
        endereco = service.create_address(endereco_create)
        return AddressPublic(
            id=endereco.id,
            logradouro=endereco.logradouro,
            numero=endereco.numero,
            estado=endereco.estado,
            cidade=endereco.cidade,
            bairro=endereco.bairro,
            pessoa_id=endereco.pessoa_id,
        )
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/", response_model=List[AddressPublic])
def listar_enderecos(
    offset: int = 0,
    limit: int = 100,
    service: AddressService = Depends(get_address_service),
) -> List[AddressPublic]:
    enderecos = service.list_addresses(offset, limit)
    return [
        AddressPublic(
            id=e.id,
            logradouro=e.logradouro,
            numero=e.numero,
            estado=e.estado,
            cidade=e.cidade,
            bairro=e.bairro,
            pessoa_id=e.pessoa_id,
        )
        for e in enderecos
    ]


@router.get("/{endereco_id}", response_model=AddressPublic)
def obter_endereco(
    endereco_id: int,
    service: AddressService = Depends(get_address_service),
) -> AddressPublic:
    endereco = service.get_address_by_id(endereco_id)
    if not endereco:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Endereço não encontrado")

    return AddressPublic(
        id=endereco.id,
        logradouro=endereco.logradouro,
        numero=endereco.numero,
        estado=endereco.estado,
        cidade=endereco.cidade,
        bairro=endereco.bairro,
        pessoa_id=endereco.pessoa_id,
    )


@router.get("/pessoa/{pessoa_id}", response_model=List[AddressPublic])
def listar_enderecos_pessoa(
    pessoa_id: int,
    service: AddressService = Depends(get_address_service),
) -> List[AddressPublic]:
    enderecos = service.get_addresses_by_person(pessoa_id)
    return [
        AddressPublic(
            id=e.id,
            logradouro=e.logradouro,
            numero=e.numero,
            estado=e.estado,
            cidade=e.cidade,
            bairro=e.bairro,
            pessoa_id=e.pessoa_id,
        )
        for e in enderecos
    ]


@router.patch("/{endereco_id}", response_model=AddressPublic)
def atualizar_endereco(
    endereco_id: int,
    endereco_update: AddressUpdate,
    service: AddressService = Depends(get_address_service),
) -> AddressPublic:
    endereco = service.update_address(endereco_id, endereco_update)
    if not endereco:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Endereço não encontrado")

    return AddressPublic(
        id=endereco.id,
        logradouro=endereco.logradouro,
        numero=endereco.numero,
        estado=endereco.estado,
        cidade=endereco.cidade,
        bairro=endereco.bairro,
        pessoa_id=endereco.pessoa_id,
    )


@router.delete("/{endereco_id}", status_code=status.HTTP_204_NO_CONTENT)
def deletar_endereco(
    endereco_id: int,
    service: AddressService = Depends(get_address_service),
) -> None:
    success = service.delete_address(endereco_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Endereço não encontrado")
