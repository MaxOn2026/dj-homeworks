import json
from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from datetime import datetime, timedelta
from .models import Book
from main.settings import BASE_DIR

def books_view(request):
    template = 'books/books_list.html'
    context = {}
    return render(request, template, context)

def book_by_date_view(request, pub_date):
    # Преобразуем строку даты в объект datetime
    try:
        current_date = datetime.strptime(pub_date, '%Y-%m-%d').date()
    except ValueError:
        # Если формат даты некорректный, возвращаем 404
        from django.http import Http404
        raise Http404("Некорректная дата")
    
    # Находим книги за эту дату
    books = Book.objects.filter(pub_date=current_date)
    
    # Находим предыдущую дату, когда были книги
    prev_date = Book.objects.filter(pub_date__lt=current_date).order_by('-pub_date').first()
    if prev_date:
        prev_date = prev_date.pub_date
    else:
        prev_date = None
    
    # Находим следующую дату, когда были книги
    next_date = Book.objects.filter(pub_date__gt=current_date).order_by('pub_date').first()
    if next_date:
        next_date = next_date.pub_date
    else:
        next_date = None
    
    context = {
        'current_date': current_date,
        'books': books,
        'prev_date': prev_date,
        'next_date': next_date,
    }
    
    return render(request, 'books/book_by_date.html', context)