from django.db import models
from django.conf import settings
from django.utils import timezone
from apps.catalog.models import Book

# UserAction, RecommendationCache, RecommendationMetrics
class UserAction(models.Model):
    class ActionType(models.TextChoices):
        VIEW = 'view', 'Просмотр'
        CLICK = 'click', 'Клик'
        RATE = 'rate', 'Оценка'
        FAVORITE = 'favorite', 'Избранное'
        PURCHASE = 'purchase', 'Покупка'
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='actions', verbose_name="Пользователь")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name='actions', verbose_name="Книга")
    action_type = models.CharField(max_length=20, choices=ActionType.choices, verbose_name="Тип действия")
    rating_score = models.SmallIntegerField(null=True, blank=True, verbose_name="Оценка")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата и время")
    
    class Meta:
        verbose_name = "Действие пользователя"
        verbose_name_plural = "Действия пользователей"
        indexes = [
            models.Index(fields=['user', 'action_type', 'created_at']),
        ]
    
    def __str__(self):
        action_name = self.get_action_type_display()
        return f"{self.user.username} — {action_name} — {self.book.title} ({self.created_at.strftime('%d.%m.%Y %H:%M')})"


class RecommendationCache(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='recommendation_cache', verbose_name="Пользователь")
    cache_key = models.CharField(max_length=50, verbose_name="Ключ кэша")  # 'personal', 'popular', 'similar'
    book_ids = models.JSONField(verbose_name="Список ID книг")  # список ID книг с порядком
    expires_at = models.DateTimeField(verbose_name="Дата истечения")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")
    
    class Meta:
        verbose_name = "Кэш рекомендаций"
        verbose_name_plural = "Кэш рекомендаций"
        indexes = [
            models.Index(fields=['user', 'cache_key']),
            models.Index(fields=['expires_at']),
        ]

    def __str__(self):
        return f"Кэш для {self.user.username} — {self.cache_key} (до {self.expires_at.strftime('%d.%m.%Y %H:%M')})"
    
    def is_expired(self):
        """Проверяет, истёк ли срок кэша"""
        return self.expires_at < timezone.now()

class RecommendationMetrics(models.Model):
    date = models.DateField(unique=True, verbose_name="Дата отчёта")
    impressions_count = models.IntegerField(default=0, verbose_name="Количество показов")
    clicks_count = models.IntegerField(default=0, verbose_name="Количество кликов")
    conversions_count = models.IntegerField(default=0, verbose_name="Количество конверсий")
    precision_k = models.FloatField(default=0, verbose_name="Точность (Precision@K)")
    recall_k = models.FloatField(default=0, verbose_name="Полнота (Recall@K)")
    rec_rmse = models.FloatField(default=0, verbose_name="RMSE (среднеквадратичная ошибка)")
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Метрика рекомендаций"
        verbose_name_plural = "Метрики рекомендаций"
        ordering = ['-date']
    
    def __str__(self):
        return f"Метрики за {self.date.strftime('%d.%m.%Y')}"

    @property
    def ctr(self):
        """Click-Through Rate (процент кликов к показам)"""
        if self.impressions_count == 0:
            return 0
        return round((self.clicks_count / self.impressions_count) * 100, 2)
    
    @property
    def conversion_rate(self):
        """Процент конверсий к кликам"""
        if self.clicks_count == 0:
            return 0
        return round((self.conversions_count / self.clicks_count) * 100, 2)