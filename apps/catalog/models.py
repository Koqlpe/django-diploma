from django.db import models

# Book, Author, Genre, BookAuthor, BookGenre

class Genre(models.Model):
    name = models.CharField(max_length=50, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name = "Жанр книг"
        verbose_name_plural = "Жанры книг"
    
    def __str__(self):
        return f"Жанр {self.name}"


class Author(models.Model):
    full_name = models.CharField(max_length=200)
    author_description = models.TextField(blank=True)
    birth_year = models.IntegerField(null=True, blank=True)
    death_year = models.IntegerField(null=True, blank=True)

    class Meta:
        verbose_name = "Автор книг"
        verbose_name_plural = "Авторы книг"
    
    def __str__(self):
        return f"{self.full_name} ({self.email})"


class Book(models.Model):
    class FormatChoices(models.TextChoices):
        PAPERBACK = 'paperback', 'Бумажная'
        EBOOK = 'ebook', 'Электронная'
        AUDIOBOOK = 'audiobook', 'Аудиокнига'
    
    isbn = models.CharField(max_length=13, unique=True, blank=True)
    title = models.CharField(max_length=500, db_index=True)
    description = models.TextField(blank=True)
    format = models.CharField(max_length=20, choices=FormatChoices.choices, default=FormatChoices.EBOOK)
    page_count = models.IntegerField(null=True, blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    avg_rating = models.DecimalField(max_digits=3, decimal_places=2, default=0)
    ratings_count = models.IntegerField(default=0)

    authors = models.ManyToManyField(Author, through='BookAuthor', related_name='books')
    genres = models.ManyToManyField(Genre, through='BookGenre', related_name='books')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"

    def __str__(self):
        return f"{self.title} ({self.get_format_display()})"

class BookAuthor(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    author = models.ForeignKey(Author, on_delete=models.CASCADE)
    
    class Meta:
        verbose_name = "Связь книги и автора"
        verbose_name_plural = "Связи книг и авторов"
        unique_together = ('book', 'author')

    def __str__(self):
        return f"{self.book.title} → {self.genre.name}"
        

class BookGenre(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    
    class Meta:
        verbose_name = "Связь книги и жанра"
        verbose_name_plural = "Связи книг и жанров"
        unique_together = ('book', 'genre')
    
    def __str__(self):
        return f"{self.book.title} → {self.author.full_name}"