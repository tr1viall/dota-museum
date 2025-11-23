from django.db import models

class Artifact(models.Model):
    name = models.CharField(max_length=200, verbose_name='Название артефакта')
    description = models.TextField(verbose_name='Описание')
    origin = models.TextField(verbose_name='Происхождение')
    image = models.ImageField(upload_to='artifacts/', verbose_name='Изображение')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Артефакт'
        verbose_name_plural = 'Артефакты'

    def __str__(self):
        return self.name