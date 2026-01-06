from jose import JWTError, jwt
from datetime import datetime, timedelta
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from ..database.connection import db_session
from ..database.models import User
from sqlmodel import select


SECRET_KEY = "FUTURA_VARIABLE_DE_ENTORNO"
ALGORITHM = "HS256"

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")
token_depends = Annotated[str, Depends(oauth2_scheme)]


def get_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=60)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)



def get_current_user(token: tokken_depends, session: db_session) -> User:
    """
    Obtiene el usuario autenticado y valida el token de acceso
    """

    http_error = HTTPException(status_code=401, detail="No autorizado")

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username = payload.get("sub")
        if username is None:
            raise http_error

    except JWTError:
        raise http_error

    user = session.exec(select(User).where(User.username == username)).first()
    if not user:
        raise http_error
        
    return user
