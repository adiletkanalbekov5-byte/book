from rest_framework import viewsets, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Book, Author, Genre
from .serializers import BookSerializer, AuthorSerializer, GenreSerializer
from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from django.shortcuts import render

from django.core.paginator import Paginator

def home(request):
    books = Book.objects.all()

    # Поиск по названию
    q = request.GET.get("q")
    if q:
        books = books.filter(title__icontains=q)

    # Автор
    author = request.GET.get("author")
    if author:
        books = books.filter(author_id=author)

    # Жанр
    genre = request.GET.get("genre")
    if genre:
        books = books.filter(genre_id=genre)

    # Пагинация
    paginator = Paginator(books, 8)
    page = request.GET.get("page")
    books = paginator.get_page(page)

    authors = Author.objects.all()
    genres = Genre.objects.all()

    return render(request, "library/home.html", {
        "books": books,
        "authors": authors,
        "genres": genres,
    })



def index(request):
    books = Book.objects.all()
    return render(request, 'library/index.html', {
        'books': books,
        'year': timezone.now().year
    })

def book_detail(request, pk):
    book = get_object_or_404(Book, pk=pk)
    return render(request, "library/book_detail.html", {"book": book})

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.all()
    serializer_class = BookSerializer

class BookViewSet(viewsets.ModelViewSet):
    queryset = Book.objects.prefetch_related('authors', 'genres').all()
    serializer_class = BookSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['genres__name', 'authors__name', 'published_date']
    search_fields = ['title', 'description', 'isbn', 'authors__name']
    ordering_fields = ['published_date', 'created_at']

class AuthorViewSet(viewsets.ModelViewSet):
    queryset = Author.objects.all()
    serializer_class = AuthorSerializer
    search_fields = ['name']

class GenreViewSet(viewsets.ModelViewSet):
    queryset = Genre.objects.all()
    serializer_class = GenreSerializer

