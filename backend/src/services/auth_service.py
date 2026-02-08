import logging
from sqlmodel import Session, select
from passlib.context import CryptContext
from typing import Optional
from ..models.user import User, UserCreate, UserUpdate
from ..utils.jwt_utils import create_access_token, create_tokens_pair
from datetime import timedelta

# Set up logger
logger = logging.getLogger(__name__)


# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a plain password against a hashed password.

    Args:
        plain_password: Plain text password to verify
        hashed_password: Hashed password to compare against

    Returns:
        True if passwords match, False otherwise
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Hash a password using bcrypt.

    Args:
        password: Plain text password to hash

    Returns:
        Hashed password string
    """
    return pwd_context.hash(password)


def authenticate_user(session: Session, email: str, password: str) -> Optional[User]:
    """
    Authenticate a user by email and password.

    Args:
        session: Database session
        email: User's email address
        password: Plain text password

    Returns:
        User object if authentication is successful, None otherwise
    """
    statement = select(User).where(User.email == email)
    user = session.exec(statement).first()

    if not user:
        logger.warning(f"Authentication failed for non-existent user: {email}")
        return None

    if not verify_password(password, user.password_hash):
        logger.warning(f"Authentication failed for user: {email} (invalid password)")
        return None

    logger.info(f"Successful authentication for user: {email} (ID: {user.id})")
    return user


def create_user(session: Session, user_create: UserCreate) -> User:
    """
    Create a new user with hashed password.

    Args:
        session: Database session
        user_create: User creation data

    Returns:
        Created User object
    """
    # Check if user with this email already exists
    existing_user = session.exec(select(User).where(User.email == user_create.email)).first()
    if existing_user:
        logger.warning(f"Registration attempt with already registered email: {user_create.email}")
        raise ValueError("Email already registered")

    # Check if user with this username already exists
    existing_username = session.exec(select(User).where(User.username == user_create.username)).first()
    if existing_username:
        logger.warning(f"Registration attempt with already taken username: {user_create.username}")
        raise ValueError("Username already taken")

    # Hash the password
    hashed_password = get_password_hash(user_create.password)

    # Create user object
    db_user = User(
        email=user_create.email,
        username=user_create.username,
        password_hash=hashed_password
    )

    # Add to session and commit
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    logger.info(f"Successfully created user with ID: {db_user.id}, email: {db_user.email}")

    return db_user


def create_access_token_for_user(user: User) -> str:
    """
    Create an access token for a user.

    Args:
        user: User object to create token for

    Returns:
        JWT access token string
    """
    data = {
        "sub": str(user.id),
        "email": user.email,
        "username": user.username,
    }

    # Create token that expires in 24 hours
    token = create_access_token(
        data=data,
        expires_delta=timedelta(minutes=1440)  # 24 hours
    )

    return token


def create_auth_tokens_for_user(user: User):
    """
    Create both access and refresh tokens for a user.

    Args:
        user: User object to create tokens for

    Returns:
        Dictionary containing both access and refresh tokens
    """
    data = {
        "sub": str(user.id),
        "email": user.email,
        "username": user.username,
    }

    return create_tokens_pair(data)


def get_user_by_email(session: Session, email: str) -> Optional[User]:
    """
    Retrieve a user by email.

    Args:
        session: Database session
        email: Email address to search for

    Returns:
        User object if found, None otherwise
    """
    statement = select(User).where(User.email == email)
    return session.exec(statement).first()


def update_user_password(session: Session, user_id: str, new_password: str) -> bool:
    """
    Update a user's password.

    Args:
        session: Database session
        user_id: ID of user to update
        new_password: New plain text password

    Returns:
        True if update was successful, False otherwise
    """
    statement = select(User).where(User.id == user_id)
    user = session.exec(statement).first()

    if not user:
        return False

    # Hash the new password
    hashed_password = get_password_hash(new_password)
    user.password_hash = hashed_password

    session.add(user)
    session.commit()
    session.refresh(user)

    return True