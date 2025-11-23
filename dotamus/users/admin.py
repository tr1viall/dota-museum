from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'favorite_hero', 'dota_experience', 'created_at')
    list_filter = ('dota_experience', 'created_at')
    search_fields = ('user__username', 'favorite_hero', 'bio')