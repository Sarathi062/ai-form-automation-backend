from collections.abc import Iterable

from app.models.user import User

_users: list[User] = []


def list_users() -> Iterable[User]:
    return tuple(_users)


def find_user_by_email(email: str) -> User | None:
    normalized_email = email.strip().lower()
    for user in _users:
        if user.email.lower() == normalized_email:
            return user
    return None


def create_user(email: str, password_hash: str, full_name: str | None = None) -> User:
    user = User(
        id=len(_users) + 1,
        email=email.strip().lower(),
        full_name=full_name.strip() if full_name else None,
        password_hash=password_hash,
    )
    _users.append(user)
    return user
