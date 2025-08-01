import pytest
from main import BooksCollector


class TestBooksCollector:


    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()  # создаем экземпляр (объект) класса BooksCollector
        collector.add_new_book('Гордость и предубеждение и зомби')  # добавляем две книги
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        assert len(collector.books_genre) == 2


    def test_set_book_genre_with_existing_book_and_genre_updates_genre(self):
        collector = BooksCollector()
        collector.add_new_book('Сияние')
        collector.set_book_genre('Сияние', 'Ужасы')
        assert collector.books_genre['Сияние'] == 'Ужасы'


    @pytest.mark.parametrize(
        'book_name, genre, expected',
        [
            ('Сияние', 'Ужасы', 'Ужасы'),
            ('Несуществующая книга', None, None),
        ]
    )
    def test_get_book_genre_book_exists_returns_expected(self, book_name, genre, expected):
        collector = BooksCollector()
        if genre:
            collector.add_new_book(book_name)
            collector.set_book_genre(book_name, genre)
        assert collector.get_book_genre(book_name) == expected



    @pytest.mark.parametrize(
        'book_data,genre_query,expected',
        [
            ({'1984': 'Фантастика', 'Сияние': 'Ужасы'}, 'Фантастика', ['1984']),
            ({'1984': 'Фантастика'}, 'Комедии', [])
        ]
    )
    def test_get_books_with_specific_genre_returns_expected(self, book_data, genre_query, expected):
        collector = BooksCollector()
        for book, genre in book_data.items():
            collector.add_new_book(book)
            collector.set_book_genre(book, genre)
        assert collector.get_books_with_specific_genre(genre_query) == expected


    def test_get_books_genre_returns_all_books_with_genre(self):
        collector = BooksCollector()

        collector.add_new_book('1984')
        collector.add_new_book('Сияние')
        collector.add_new_book('Задача трех тел')

        collector.set_book_genre('1984', 'Фантастика')
        collector.set_book_genre('Сияние', 'Ужасы')
        collector.set_book_genre('Задача трех тел', 'Фантастика')

        expected = {'1984':'Фантастика',
                    'Сияние': 'Ужасы',
                    'Задача трех тел': 'Фантастика'
        }
        assert collector.get_books_genre() == expected


    @pytest.mark.parametrize(
        'book_data,expected',
        [
            ({'1984': 'Фантастика', 'Сияние': 'Ужасы', 'Задача трёх тел': 'Фантастика'}, ['1984', 'Задача трёх тел']),
            ({'Задача трёх тел': 'Фантастика', 'Маскарад': 'Комедии'}, ['Задача трёх тел', 'Маскарад']),
            ({'Оно': 'Ужасы'}, []),
        ]
    )
    def test_get_books_for_children_excludes_age_restricted_genres(self, book_data, expected):
        collector = BooksCollector()
        for book, genre in book_data.items():
            collector.add_new_book(book)
            collector.set_book_genre(book, genre)
        assert collector.get_books_for_children() == expected


    def test_add_book_in_favorites_book_exists_and_not_in_favorites_adds_book(self):
        collector = BooksCollector()
        collector.add_new_book('1984')
        collector.set_book_genre('1984', 'Фантастика')
        collector.add_book_in_favorites('1984')
        assert  collector.favorites == ['1984']


    def test_delete_book_from_favorites_book_exists_and_in_favorites_deletes_book(self):
        collector = BooksCollector()
        collector.add_new_book('1984')
        collector.set_book_genre('1984', 'Фантастика')
        collector.add_book_in_favorites('1984')
        collector.delete_book_from_favorites('1984')
        assert collector.favorites == []


    def test_get_list_of_favorites_books_returns_all_favorite_books(self):
        collector = BooksCollector()
        collector.add_new_book('1984')
        collector.add_new_book('Сияние')
        collector.add_new_book('Задача трех тел')

        collector.set_book_genre('1984', 'Фантастика')
        collector.set_book_genre('Сияние', 'Ужасы')
        collector.set_book_genre('Задача трех тел', 'Фантастика')

        collector.add_book_in_favorites('1984')
        collector.add_book_in_favorites('Сияние')

        assert collector.get_list_of_favorites_books() == ['1984', 'Сияние']