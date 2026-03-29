from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify

class User(AbstractUser):
    birthday = models.DateField(null=True, blank=True, verbose_name='Дата рождения')
    location = models.CharField(max_length=50, blank=True, verbose_name='Местоположение')
    user_slug = models.SlugField(max_length=50, unique=True, verbose_name='Слаг', default='')

    user_vk = models.CharField(max_length=40, blank=True, verbose_name='VK')
    user_facebook = models.CharField(max_length=40, blank=True, verbose_name='Facebook')
    user_instagram = models.CharField(max_length=40, blank=True, verbose_name='Instagram')
    user_x = models.CharField(max_length=40, blank=True, verbose_name='X (Twitter)')
    user_telegram = models.CharField(max_length=40, blank=True, verbose_name='Telegram')
    user_wa = models.CharField(max_length=40, blank=True, verbose_name='WhatsApp')
    user_github = models.CharField(max_length=40, blank=True, verbose_name='GitHub')

    def save(self, *args, **kwargs):
        if not self.user_slug:
            base_slug = slugify(self.username)
            self.user_slug = base_slug

            cnt = 1
            while User.objects.filter(user_slug=self.user_slug).exists():
                self.user_slug = f"{base_slug}-{cnt}"

        super().save(*args, **kwargs)

    class Meta:
        db_table = 'users'

        ordering = ['username']
        indexes = [
            models.Index(fields=['username']),
        ]
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'
