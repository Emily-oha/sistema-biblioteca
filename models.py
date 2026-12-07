
from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import Mapped, mapped_column, registry

table_registry = registry()


@table_registry.mapped_as_dataclass()
class Livro:
    __tablename__ = 'livros'

    id: Mapped[int] = mapped_column(
        init=False,
        primary_key=True,
    )

    titulo: Mapped[str]
    autor: Mapped[str]
    ano: Mapped[int]
    isbn: Mapped[str] = mapped_column(unique=True)

    created_at: Mapped[datetime] = mapped_column(
        init=False,
        server_default=func.now(),
    )
