import json
from django.core.management.base import BaseCommand

from books.models import Book
from main.settings import BASE_DIR


class Command(BaseCommand):
    def handle(self, *args, **kwargs):
        with open(f'{BASE_DIR}/fixtures/books.json') as f:
            books_data = json.load(f)
            books = [Book(**book_data['fields']) for book_data in books_data]
            Book.objects.bulk_create(books)