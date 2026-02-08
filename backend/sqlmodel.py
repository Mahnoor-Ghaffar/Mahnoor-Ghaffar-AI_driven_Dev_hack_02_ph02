"""
SQLModel mock module to allow the application to run without the real SQLModel dependency.
This is placed in the backend directory to take precedence over the real sqlmodel package.
"""
import sqlite3
import uuid
from datetime import datetime
from typing import Any, Optional, TypeVar, Generic, Union, Generator
from enum import Enum
from contextlib import contextmanager
import os

# Basic Field function that returns a dictionary with the attributes
def Field(default=None, default_factory=None, nullable=True, primary_key=False, unique=False):
    """Mock Field function that returns a dict with field properties"""
    return {
        'default': default,
        'default_factory': default_factory,
        'nullable': nullable,
        'primary_key': primary_key,
        'unique': unique
    }

def Relationship(back_populates=None):
    """Mock Relationship function"""
    return {
        'back_populates': back_populates
    }

# Base class for models
class SQLModel:
    """Base model class"""
    def dict(self):
        """Return dictionary representation of the model"""
        result = {}
        for attr in dir(self):
            if not attr.startswith('_') and not callable(getattr(self, attr)):
                result[attr] = getattr(self, attr)
        return result

# Base class for table models
class SQLModelTable(SQLModel):
    """Base class for table models"""
    pass

def table(cls):
    """Decorator to mark a class as a table"""
    cls.__table__ = True
    return cls

# Create a mock Session class
class Session:
    """Mock Session class for database operations"""
    def __init__(self, engine=None):
        self.engine = engine
        self._committed = False

    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        if exc_type is None:
            self.commit()
        else:
            self.rollback()

    def add(self, obj):
        """Add an object to the session"""
        pass

    def commit(self):
        """Commit the session"""
        self._committed = True

    def rollback(self):
        """Rollback the session"""
        pass

    def exec(self, statement):
        """Execute a statement"""
        # This is a mock implementation
        return []

# Mock create_engine function
def create_engine(database_url, **kwargs):
    """Mock create_engine function"""
    class MockEngine:
        def __init__(self, url):
            self.url = url

        def connect(self):
            """Connect to the database"""
            return sqlite3.connect(self.url.replace("sqlite:///", ""))

    return MockEngine(database_url)

# Mock select function
def select(model_class):
    """Mock select function"""
    class MockSelect:
        def __init__(self, model):
            self.model = model

        def where(self, condition):
            """Add where clause to the query"""
            return self

    return MockSelect(model_class)

# Mock delete function
def delete(model_class):
    """Mock delete function"""
    class MockDelete:
        def __init__(self, model):
            self.model = model

    return MockDelete(model_class)

# Mock func for aggregate functions
class MockFunc:
    def count(self, column):
        return "COUNT(*)"

func = MockFunc()

# Additional SQLModel-like functionality
class AutoString(str):
    """Mock AutoString type"""
    pass

class DateTime(datetime):
    """Mock DateTime type"""
    pass

# UUID type
UUID = TypeVar('UUID')

# Mock UUID field
def UUIDField():
    return str(uuid.uuid4())

# Create table decorator
Table = table