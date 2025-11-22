from django.contrib import admin
from .models import Book, Author, Genre
from django.utils.html import format_html
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)



from django.utils.html import format_html

@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'get_author', 'get_genre', 'year', 'cover_tag')
    list_filter = ('author__name', 'genre__name', 'year')  # <-- исправлено
    search_fields = ('title', 'description', 'author__name')
    ordering = ('title',)
    list_per_page = 20

    def get_author(self, obj):
        return obj.author.name
    get_author.short_description = 'Автор'

    def get_genre(self, obj):
        return obj.genre.name
    get_genre.short_description = 'Жанр'

    def cover_tag(self, obj):
        if obj.cover:
            return format_html('<img src="{}" width="50" />', obj.cover.url)
        return "-"
    cover_tag.short_description = 'Обложка'
