from django.contrib import admin
from .models import Customer, UserPreference


@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'email', 'phone', 'city', 'user')
    search_fields = ('full_name', 'email', 'phone')
    list_filter = ('city', 'country')


@admin.register(UserPreference)
class UserPreferenceAdmin(admin.ModelAdmin):
    list_display = ('user', 'preferred_genres', 'preferred_authors')
    search_fields = ('user__username',)