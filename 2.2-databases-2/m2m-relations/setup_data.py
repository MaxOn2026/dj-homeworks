import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'website.settings')
django.setup()

from django.core.management import call_command
from io import BytesIO

# Загружаем данные из JSON
call_command('loaddata', 'articles.json')

from articles.models import Article, Tag, Scope

# Создаем теги
tech = Tag.objects.create(title='Технологии')
science = Tag.objects.create(title='Наука')
health = Tag.objects.create(title='Здоровье')

# Связываем статьи с тегами
article1 = Article.objects.get(pk=1)
article2 = Article.objects.get(pk=2)
article3 = Article.objects.get(pk=3)

Scope.objects.create(article=article1, tag=tech, is_main=True)
Scope.objects.create(article=article2, tag=health, is_main=True)
Scope.objects.create(article=article3, tag=science, is_main=True)
Scope.objects.create(article=article3, tag=tech, is_main=False)

print('Теги и связи созданы')
print(f'Статей: {Article.objects.count()}')
print(f'Тегов: {Tag.objects.count()}')
print(f'Связей: {Scope.objects.count()}')
