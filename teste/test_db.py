
from dataclasses import asdict

from sqlalchemy import select

from models import Livro


def test_create_livro(session, mock_db_time):
    with mock_db_time(model=Livro) as time:
        novo_livro = Livro(
            titulo='Dom Casmurro',
            autor='Machado de Assis',
            ano=1899,
            isbn='9788535910663',
        )

        session.add(novo_livro)
        session.commit()

    livro = session.scalar(
        select(Livro).where(Livro.titulo == 'Dom Casmurro')
    )

    assert asdict(livro) == {
        'id': 1,
        'titulo': 'Dom Casmurro',
        'autor': 'Machado de Assis',
        'ano': 1899,
        'isbn': '9788535910663',
        'created_at': time,
    }
