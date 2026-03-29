from sqlmodel import Field, SQLModel, create_engine

class User(SQLModel, table=True):
 id: int | None = Field(default=None, primary_key=True)
 email: str = Field(unique=True, index=True)
 hashed_password: str

sqlite_url = "sqlite:///./database.db"
engine = create_engine(sqlite_url)

def create_db_and_tables():
 SQLModel.metadata.create_all(engine)
