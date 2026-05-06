from django.contrib import admin
from .models import Rating, Review, Favorite


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'score', 'is_verified', 'created_at')
    list_filter = ('score', 'is_verified')
    search_fields = ('user__username', 'book__title')


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'content_preview', 'is_verified_purchase', 'created_at')
    list_filter = ('is_verified_purchase',)
    search_fields = ('user__username', 'book__title')
    
    def content_preview(self, obj):
        return obj.content[:50] + "..." if len(obj.content) > 50 else obj.content
    content_preview.short_description = "Отзыв"


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ('user', 'book', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('user__username', 'book__title')
