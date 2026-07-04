import bcrypt
from dataclasses import dataclass
from typing import Optional

@dataclass
class User:
    """Represents a User entity within the system."""
    username: str
    role: str = "user"
    user_id: Optional[int] = None

    @staticmethod
    def hash_password(password: str) -> str:
        """Auth requirement: Hashes password before saving to DB."""
        return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        """Verifies entered password against the hash."""
        return bcrypt.checkpw(password.encode(), hashed.encode())