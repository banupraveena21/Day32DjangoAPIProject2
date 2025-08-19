from rest_framework.test import APITestCase
from django.urls import reverse
from .models import Author, Book

class LibraryAPITestCase(APITestCase):
    def setUp(self):
        self.author = Author.objects.create(first_name="Jane", last_name="Austen", birth_date="1775-12-16")
        self.book1 = Book.objects.create(title="Pride and Prejudice", published_date="1813-01-28", genre="Fiction", author=self.author)
        self.book2 = Book.objects.create(title="Emma", published_date="1815-12-23", genre="Romance", author=self.author)

    def test_create_author(self):
        response = self.client.post(reverse('author-list'), {
            "first_name": "George", "last_name": "Orwell", "birth_date": "1903-06-25"
        })
        self.assertEqual(response.status_code, 201)

    def test_get_authors_with_books(self):
        response = self.client.get(reverse('author-detail', kwargs={'pk': self.author.pk}))
        self.assertEqual(response.status_code, 200)
        self.assertIn('books', response.data)

    def test_filter_books_by_genre(self):
        response = self.client.get(reverse('book-list'), {'genre': 'Fiction'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(len(response.data), 1)

    def test_get_books_by_author(self):
        response = self.client.get(reverse('book-list'))
        self.assertEqual(response.status_code, 200)
        author_books = [book for book in response.data if book['author'] == self.author.id]
        self.assertEqual(len(author_books), 2)
