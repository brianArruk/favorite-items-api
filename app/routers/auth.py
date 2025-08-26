from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import HTTPBasic, HTTPBasicCredentials, OAuth2PasswordBearer
from datetime import timedelta
from app.utils.auth import create_access_token, decode_token
from dotenv import load_dotenv
import os

# Carregar variáveis do .env
load_dotenv()

router = APIRouter(prefix="/auth", tags=["Auth"])

# Pegando valores do .env (com fallback caso não existam)
CLIENT_ID = os.getenv("CLIENT_ID", "clientXX")
CLIENT_SECRET = os.getenv("CLIENT_SECRET", "secretXX")
ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 10))

security = HTTPBasic()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/token")

@router.post("/token")
def generate_token(credentials: HTTPBasicCredentials = Depends(security)):
    if credentials.username != CLIENT_ID or credentials.password != CLIENT_SECRET:
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    token = create_access_token({"sub": credentials.username}, access_token_expires)
    return {"access_token": token, "token_type": "bearer"}

# valida se as rotas estão com o token
def get_current_client(token: str = Depends(oauth2_scheme)):
    payload = decode_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Token inválido ou expirado")
    return payload
