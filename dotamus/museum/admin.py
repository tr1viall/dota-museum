from django.contrib import admin
from .models import Hero, Item, Event, Exhibit, EventParticipation

@admin.register(Hero)
class HeroAdmin(admin.ModelAdmin):
    list_display = ('name', 'hero_type', 'created_at')
    list_filter = ('hero_type', 'created_at')
    search_fields = ('name', 'title')

@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('name', 'item_type', 'cost', 'created_at')
    list_filter = ('item_type', 'created_at')
    search_fields = ('name',)

@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ('title', 'event_type', 'date', 'is_active', 'participants_count', 'created_at')
    list_filter = ('is_active', 'event_type', 'date')
    search_fields = ('title', 'description')
    # Убрали filter_horizontal для participants, так как используется промежуточная модель

@admin.register(EventParticipation)
class EventParticipationAdmin(admin.ModelAdmin):
    list_display = ('user', 'event', 'registered_at', 'comment')
    list_filter = ('registered_at', 'event')
    search_fields = ('user__username', 'event__title', 'comment')
    readonly_fields = ('registered_at',)

@admin.register(Exhibit)
class ExhibitAdmin(admin.ModelAdmin):
    list_display = ('name', 'related_hero', 'is_featured', 'created_at')
    list_filter = ('is_featured', 'created_at')
    search_fields = ('name', 'related_hero__name')