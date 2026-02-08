"""
Mock SQLModel module to allow the application to start without SQLModel dependencies.
This is a temporary solution for testing purposes only.
"""

# Mock basic SQLModel classes
class SQLModel:
    pass

def Field(default=None, default_factory=None, nullable=True, primary_key=False, unique=False):
    """Mock Field function"""
    class MockField:
        def __init__(self):
            self.default = default
            self.default_factory = default_factory
            self.nullable = nullable
            self.primary_key = primary_key
            self.unique = unique

    return MockField()

def Relationship(back_populates=None):
    """Mock Relationship function"""
    class MockRelationship:
        def __init__(self):
            self.back_populates = back_populates

    return MockRelationship()

class Session:
    """Mock Session class"""
    def __enter__(self):
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        pass

def create_engine(url, **kwargs):
    """Mock create_engine function"""
    class MockEngine:
        pass

    return MockEngine()

# Define some basic types
class Table:
    pass