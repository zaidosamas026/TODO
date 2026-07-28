from sqlalchemy import create_engine, MetaData


DATABASE_URL = "sqlite:///todo.db"


engine = create_engine(DATABASE_URL)


metadata = MetaData()