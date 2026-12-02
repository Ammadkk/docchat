from collections.abc import Iterator

from sqlmodel import Session, SQLModel, create_engine

from docchat.config import settings

settings.ensure_dirs()
engine = create_engine(
    f"sqlite:///{settings.sqlite_path}", connect_args={"check_same_thread": False}
)


def init_db() -> None:
    import models  # noqa: F401  (registers tables)

    SQLModel.metadata.create_all(engine)
    _add_missing_columns()


def _add_missing_columns() -> None:
    """create_all() never alters existing tables; add columns introduced after first release."""
    with engine.begin() as conn:
        cols = {row[1] for row in conn.exec_driver_sql("PRAGMA table_info(document)")}
        if "ocr_pages" not in cols:
            conn.exec_driver_sql("ALTER TABLE document ADD COLUMN ocr_pages INTEGER NOT NULL DEFAULT 0")


def get_session() -> Iterator[Session]:
    with Session(engine) as session:
        yield session
