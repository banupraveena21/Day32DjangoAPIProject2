from django.contrib import admin
from .models import Author, Book

class BookInline(admin.TabularInline):
    model = Book
    extra = 1  # Number of empty book forms shown by default

class AuthorAdmin(admin.ModelAdmin):
    list_display = ('first_name', 'last_name', 'birth_date')
    search_fields = ('first_name', 'last_name')
    inlines = [BookInline]

class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'published_date', 'genre')
    list_filter = ('genre', 'published_date')
    search_fields = ('title', 'author__first_name', 'author__last_name')

admin.site.register(Author, AuthorAdmin)
admin.site.register(Book, BookAdmin)
