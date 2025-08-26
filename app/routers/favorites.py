from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas
from app.routers.auth import get_current_client

import httpx
import time

router = APIRouter(prefix="/favorites", tags=["Favorites"])

FAKESTORE_API = "https://fakestoreapi.com/products"

# Cache simples em memória (dict)
cache = {"products": None, "timestamp": 0}
CACHE_TTL = 60 * 5


# função para adicionar produto nos favoritos
@router.post("/{client_id}")
def add_favorite(client_id: int, fav: schemas.FavoriteCreate, db: Session = Depends(get_db), client=Depends(get_current_client)):
    # verificação se cliente existe
    client = db.query(models.Customer).filter(models.Customer.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    # verificação se produto existe na base da API externa
    resp = httpx.get(f"{FAKESTORE_API}/{fav.product_id}")
    if resp.status_code != 200:
        raise HTTPException(status_code=404, detail="Produto não encontrado na API externa")
    product_data = resp.json()

    # verificação para evitar produtos iguais na lista de favoritos
    exists = db.query(models.Favorite).filter(
        models.Favorite.client_id == client_id,
        models.Favorite.product_id == fav.product_id
    ).first()

    if exists:
        raise HTTPException(status_code=400, detail="Produto já está nos favoritos")

    favorite = models.Favorite(client_id=client_id, product_id=fav.product_id)
    db.add(favorite)
    db.commit()
    db.refresh(favorite)

    return {"msg": "Produto adicionado aos favoritos", "product": product_data}

# função assincrona para buscar todos os produtos da API externa com cache
async def get_all_products():
    now = time.time()
    if cache["products"] and now - cache["timestamp"] < CACHE_TTL:
        return cache["products"]

    async with httpx.AsyncClient() as client:
        resp = await client.get(FAKESTORE_API)
        if resp.status_code != 200:
            raise HTTPException(status_code=502, detail="Erro ao buscar produtos externos")
        products = resp.json()
        cache["products"] = products
        cache["timestamp"] = now
        return products

# função assincrona para listar os favoritos de um cliente focando em escalabilidade e performance com cache e busca em lote
@router.get("/{client_id}")
async def list_favorites(client_id: int, db: Session = Depends(get_db), client=Depends(get_current_client)):
    client = db.query(models.Customer).filter(models.Customer.id == client_id).first()
    if not client:
        raise HTTPException(status_code=404, detail="Cliente não encontrado")

    favorites = db.query(models.Favorite).filter(models.Favorite.client_id == client_id).all()
    if not favorites:
        return []

    products = await get_all_products()

    # indexação por ID para busca rápida
    products_by_id = {p["id"]: p for p in products}

    result = []
    for fav in favorites:
        if fav.product_id in products_by_id:
            result.append(products_by_id[fav.product_id])

    return result

@router.delete("/{client_id}/{product_id}")
def remove_favorite(client_id: int, product_id: int, db: Session = Depends(get_db), client=Depends(get_current_client)):
    fav = db.query(models.Favorite).filter(
        models.Favorite.client_id == client_id,
        models.Favorite.product_id == product_id
    ).first()

    if not fav:
        raise HTTPException(status_code=404, detail="Favorito não encontrado")

    db.delete(fav)
    db.commit()

    return {"msg": "Produto removido dos favoritos"}
