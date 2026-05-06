from django.db import models
from django.contrib.auth.models import User  # стандартный User
from django.contrib.postgres.fields import ArrayField  # для PostgreSQL

from apps.catalog.models import Genre, Author

# Customer, UserPreference

# Таблица для пользователя
class Customer(models.Model):
    """
    Покупатель (платёжные данные, адрес доставки)
    """
    user = models.OneToOneField(
        User,  # ссылаемся на стандартного User
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='customer'
    )
    full_name = models.CharField(max_length=200, verbose_name="ФИО")
    email = models.EmailField(verbose_name="Email покупателя")
    phone = models.CharField(max_length=20, blank=True, verbose_name="Телефон")
    country = models.CharField(max_length=100, default='Россия', verbose_name="Страна")
    city = models.CharField(max_length=100, verbose_name="Город")
    address = models.TextField(verbose_name="Адрес доставки")
    postcode = models.CharField(max_length=20, blank=True, verbose_name="Индекс")
    date_created = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    date_updated = models.DateTimeField(auto_now=True, verbose_name="Дата обновления")
    
    class Meta:
        verbose_name = "Покупатель"
        verbose_name_plural = "Покупатели"
    
    def __str__(self):
        return f"{self.full_name} ({self.email})"
    
class UserPreference(models.Model):
    """
    Предпочтения пользователя (для холодного старта рекомендаций)
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='preference',
        verbose_name="Пользователь"
    )

    preferred_genres = models.JSONField(default=list, blank=True, verbose_name="Любимые жанры (ID)")
    preferred_authors = models.JSONField(default=list, blank=True, verbose_name="Любимые авторы (ID)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Предпочтение пользователя"
        verbose_name_plural = "Предпочтения пользователей"
    
    def __str__(self):
        return f"Предпочтения {self.user.username}"
    
    def get_genres(self):
        """Получение жанров (автоочистка)"""
        if not self.preferred_genres:
            return []
        genres = Genre.objects.filter(id__in=self.preferred_genres)
        self._cleanup_genres(genres)
        return genres
    
    def get_authors(self):
        """Получение авторов"""
        if not self.preferred_authors:
            return []
        authors = Author.objects.filter(id__in=self.preferred_authors)
        return authors

    def _cleanup_genres(self, genres):
        """Ленивая очистка несуществующих жанров"""
        existing_ids = set(genres.values_list('id', flat=True))
        current_ids = set(self.preferred_genres)
        if current_ids != existing_ids:
            self.preferred_genres = list(existing_ids)
            UserPreference.objects.filter(pk=self.pk).update(
                preferred_genres=self.preferred_genres
            )