from main import BooksCollector
import pytest

class TestBooksCollector:

    def test_add_new_book_add_two_books(self, collector):
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert len(collector.books_genre) == 2

    def test_added_book_has_no_genre_by_default(self, collector):
        collector.add_new_book('Пиноккио')
        assert collector.get_book_genre('Пиноккио') == ''

    def test_add_new_book_existing_book(self, collector):
        collector.books_genre = {'Что делать, если ваш кот хочет вас убить': 'Ужасы'}
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert len(collector.books_genre) == 1

    @pytest.mark.parametrize('invalid_len_book_name', ['Книга с необыкновенно длинным названием 42', ''])
    def test_add_new_book_invalid_len_book_name(self, collector, invalid_len_book_name):
        collector.add_new_book(invalid_len_book_name)
        
        assert len(collector.books_genre) == 0

    @pytest.mark.parametrize('genre', BooksCollector().genre)
    def test_get_books_with_specific_genre_all_valid(self, collector, genre):
        collector.add_new_book('Пиноккио')
        collector.set_book_genre('Пиноккио', genre)

        assert collector.get_books_with_specific_genre(genre) == ['Пиноккио']

    @pytest.mark.parametrize('invalid_genre', ['Роман', '', '123'])
    def test_set_book_genre_not_in_list(self, collector, invalid_genre):
        collector.add_new_book('Гарри Поттер')
        collector.set_book_genre('Гарри Поттер', invalid_genre)

        assert collector.get_book_genre('Гарри Поттер') == ''

    @pytest.mark.parametrize('invalid_genre', ['Ф@нт@стик@', 'Ужсы', '', '1@#%jk', '12345'])
    def test_get_books_with_specific_genre_not_in_list(self, collector, invalid_genre):
        collector.add_new_book('Пиноккио')
        collector.set_book_genre('Пиноккио', 'Мультфильмы')

        assert collector.get_books_with_specific_genre(invalid_genre) == []

    def test_get_books_genre_returns_full_dict(self, collector_with_books):
        result = collector_with_books.get_books_genre()

        assert result.keys() == {
            'Гарри Поттер',
            'Оно',
            'Шерлок Холмс',
            'Корпорация монстров',
            'Эйс-Вентура'
        }
 
    def test_get_books_for_children_excludes_age_restricted(self, collector_with_books):

        assert collector_with_books.get_books_for_children() == ['Гарри Поттер', 'Корпорация монстров', 'Эйс-Вентура']

    def test_add_book_in_favorites_adds_only_existing_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Несуществующая книга')

        assert collector.get_list_of_favorites_books() == ['Гарри Поттер']

    def test_add_book_in_favorites_does_not_duplicate(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')

        assert collector.get_list_of_favorites_books() == ['Гарри Поттер']

    def test_delete_book_from_favorites_existing_book(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.delete_book_from_favorites('Гарри Поттер')

        assert collector.get_list_of_favorites_books() == []

    def test_get_list_of_favorites_books_returns_list(self, collector):
        collector.add_new_book('Гарри Поттер')
        collector.add_new_book('Пиноккио')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Пиноккио')

        assert collector.get_list_of_favorites_books() == ['Гарри Поттер', 'Пиноккио']
            
        
        
    
    