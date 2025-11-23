from django.db import models
from django.contrib.auth.models import User

class Hero(models.Model):
    HERO_TYPES = [
        ('STR', 'Сила'),
        ('AGI', 'Ловкость'),
        ('INT', 'Интеллект'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='Имя героя')
    title = models.CharField(max_length=200, verbose_name='Титул')
    description = models.TextField(verbose_name='Описание')
    hero_type = models.CharField(max_length=3, choices=HERO_TYPES, verbose_name='Тип героя')
    lore = models.TextField(verbose_name='История')
    abilities = models.TextField(verbose_name='Способности')
    image = models.ImageField(upload_to='heroes/', verbose_name='Изображение')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Герой'
        verbose_name_plural = 'Герои'

    def __str__(self):
        return self.name

class Item(models.Model):
    ITEM_TYPES = [
        ('BASIC', 'Базовый'),
        ('UPGRADED', 'Улучшенный'),
        ('NEUTRAL', 'Нейтральный'),
        ('RECIPE', 'Рецепт'),
    ]
    
    name = models.CharField(max_length=100, verbose_name='Название')
    description = models.TextField(verbose_name='Описание')
    cost = models.IntegerField(verbose_name='Стоимость')
    item_type = models.CharField(max_length=10, choices=ITEM_TYPES, verbose_name='Тип предмета')
    effects = models.TextField(verbose_name='Эффекты')
    image = models.ImageField(upload_to='items/', verbose_name='Изображение')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Предмет'
        verbose_name_plural = 'Предметы'

    def __str__(self):
        return self.name

class Event(models.Model):
    EVENT_TYPES = [
        ('TOURNAMENT', 'Турнир'),
        ('EXHIBITION', 'Выставка'),
        ('LECTURE', 'Лекция'),
        ('MEETUP', 'Встреча'),
        ('WORKSHOP', 'Мастер-класс'),
    ]
    
    title = models.CharField(max_length=200, verbose_name='Название события')
    description = models.TextField(verbose_name='Описание')
    detailed_description = models.TextField(verbose_name='Подробное описание', blank=True)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPES, default='MEETUP', verbose_name='Тип события')
    date = models.DateTimeField(verbose_name='Дата и время события')
    location = models.CharField(max_length=200, verbose_name='Место проведения', blank=True)
    max_participants = models.IntegerField(default=0, verbose_name='Максимум участников')
    image = models.ImageField(upload_to='events/', verbose_name='Изображение')
    is_active = models.BooleanField(default=True, verbose_name='Активное событие')
    created_at = models.DateTimeField(auto_now_add=True)
    participants = models.ManyToManyField(User, through='EventParticipation', related_name='events_participated', blank=True)

    class Meta:
        verbose_name = 'Событие'
        verbose_name_plural = 'События'
        ordering = ['-date']

    def __str__(self):
        return self.title

    def participants_count(self):
        return self.participants.count()

    def available_spots(self):
        if self.max_participants == 0:
            return "Неограничено"
        return self.max_participants - self.participants.count()

class EventParticipation(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name='Участник')
    event = models.ForeignKey(Event, on_delete=models.CASCADE, verbose_name='Событие')
    registered_at = models.DateTimeField(auto_now_add=True, verbose_name='Время регистрации')
    comment = models.TextField(blank=True, verbose_name='Комментарий участника')

    class Meta:
        verbose_name = 'Участие в событии'
        verbose_name_plural = 'Участия в событиях'
        unique_together = ['user', 'event']

    def __str__(self):
        return f'{self.user.username} - {self.event.title}'

class Exhibit(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название экспоната')
    description = models.TextField(verbose_name='Описание')
    history = models.TextField(verbose_name='История')
    related_hero = models.ForeignKey(Hero, on_delete=models.SET_NULL, null=True, blank=True, verbose_name='Связанный герой')
    image = models.ImageField(upload_to='exhibits/', verbose_name='Изображение')
    is_featured = models.BooleanField(default=False, verbose_name='Рекомендуемый')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Экспонат'
        verbose_name_plural = 'Экспонаты'

    def __str__(self):
        return self.name