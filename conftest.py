import pytest
from main import BooksCollector

@pytest.fixture
def collector():
    return BooksCollector()


@pytest.fixture
def collector_with_books(collector):
    collector.add_new_book('Гарри Поттер')
    collector.set_book_genre('Гарри Поттер', 'Фантастика')

    collector.add_new_book('Оно')
    collector.set_book_genre('Оно', 'Ужасы')

    collector.add_new_book('Шерлок Холмс')
    collector.set_book_genre('Шерлок Холмс', 'Детективы')

    collector.add_new_book('Корпорация монстров')
    collector.set_book_genre('Корпорация монстров', 'Мультфильмы')

    collector.add_new_book('Эйс-Вентура')
    collector.set_book_genre('Эйс-Вентура','Комедии')

    return collector