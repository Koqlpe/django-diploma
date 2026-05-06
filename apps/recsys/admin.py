from django.contrib import admin
from .models import UserAction, RecommendationCache, RecommendationMetrics

# Register your models here.
@admin.register(UserAction)
class UserActionAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'action_type', 'rating_score', 'created_at')
    list_filter = ('action_type', 'created_at')
    search_fields = ('user__username', 'book__title')
    readonly_fields = ('created_at',)


@admin.register(RecommendationCache)
class RecommendationCacheAdmin(admin.ModelAdmin):
    list_display = ('user', 'cache_key', 'expires_at', 'is_expired')
    list_filter = ('cache_key', 'expires_at')
    search_fields = ('user__username',)
    readonly_fields = ('created_at',)
    
    def is_expired(self, obj):
        return obj.is_expired()
    is_expired.boolean = True
    is_expired.short_description = "Истёк"


@admin.register(RecommendationMetrics)
class RecommendationMetricsAdmin(admin.ModelAdmin):
    list_display = ('date', 'impressions_count', 'clicks_count', 'ctr', 'conversion_rate')
    readonly_fields = ('created_at',)
    
    def ctr(self, obj):
        return f"{obj.ctr}%"
    ctr.short_description = "CTR"
    
    def conversion_rate(self, obj):
        return f"{obj.conversion_rate}%"
    conversion_rate.short_description = "Конверсия"