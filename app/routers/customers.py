from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from app import models, schemas
from app.database import get_db
from app.routers.auth import get_current_client

router = APIRouter(prefix="/customers", tags=["customers"])

@router.post("/", response_model=schemas.CustomerResponse, status_code=201)
def create_customer(payload: schemas.CustomerCreate, db: Session = Depends(get_db), client=Depends(get_current_client)):

    # verifica se já existe um e-mail igual
    if db.query(models.Customer).filter(models.Customer.email == payload.email).first():
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    customer = models.Customer(**payload.model_dump())
    db.add(customer)

    # Coloquei dentro de um try/except para casos de concorrência, o banco vai disparar IntegrityError por causa da constraint única.
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    
    db.refresh(customer)
    return customer

@router.get("/", response_model=list[schemas.CustomerResponse])
def list_customers(db: Session = Depends(get_db), client=Depends(get_current_client)):

    # Converte automaticamente os objetos ORM em JSON usando o response_model, graças ao from_attributes=True no schema
    return db.query(models.Customer).all()

@router.get("/{customer_id}", response_model=schemas.CustomerResponse)
def get_customer(customer_id: int, db: Session = Depends(get_db), client=Depends(get_current_client)):

    # Procura ID do {customer_id} que vem da URL
    customer = db.get(models.Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    return customer

@router.put("/{customer_id}", response_model=schemas.CustomerResponse)
def update_customer(customer_id: int, payload: schemas.CustomerUpdate, db: Session = Depends(get_db), client=Depends(get_current_client)):

    # verifica se o id existe
    customer = db.get(models.Customer, customer_id)
    if not customer:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    # caso atualizar o e-mail, valida se já nao existe
    if payload.email:
        exists = db.query(models.Customer).filter(
            models.Customer.email == payload.email,
            models.Customer.id != customer_id
        ).first()
        if exists:
            raise HTTPException(status_code=400, detail="Email já cadastrado")

    # atualiza apenas os campos enviados
    for k, v in payload.model_dump(exclude_unset=True).items():
        setattr(customer, k, v)

    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=400, detail="Email já cadastrado")
    
    db.refresh(customer)
    return customer

@router.delete("/{customer_id}", status_code=204)
def delete_customer(customer_id: int, db: Session = Depends(get_db), client=Depends(get_current_client)):
    customer = db.get(models.Customer, customer_id)
    # verifica se id existe
    if not customer:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")
    db.delete(customer)
    db.commit()

