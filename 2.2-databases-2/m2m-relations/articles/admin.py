from django.contrib import admin
from django.contrib.admin import TabularInline

from .models import Article, Tag, Scope

class ScopeInline(TabularInline):
    model = Scope
    fields = ('tag', 'is_main')
    extra = 1
    ordering = ('-is_main', 'tag')

@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    inlines = [ScopeInline]

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    pass