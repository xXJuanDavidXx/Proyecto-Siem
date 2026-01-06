from passlib.context import CryptContext
from ..database.connection import db_session
from ..database.models import User
from sqlmodel import select


password_context = CryptContext(schemes=["bcrypt"])



def get_password_hash(password: str) -> str:
    """Genera un hash para la contraseña proporcionada."""
    return password_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verifica si la contraseña sin hash coincide con el hash proporcionado."""
    return password_context.verify(plain_password, hashed_password)


def auth_user(session: db_session, username: str, password: str) -> User | None:
    """Verifica que un usuario existe y que su contraseña es correcta"""
    user = session.exec(select(User).where(User.username == username)).first()
    if not user:
        return None
    if not verify_password(password, user.password_hash):
        return None
    return user





