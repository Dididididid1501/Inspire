from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse
from imagekit.models import ImageSpecField
from imagekit.processors import ResizeToFill


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True, verbose_name="Название")
    slug = models.SlugField(max_length=110, unique=True, verbose_name="URL-идентификатор")
    icon = models.CharField(max_length=50, blank=True, help_text="Название иконки Font Awesome", verbose_name="Иконка")

    class Meta:
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('pins:category', kwargs={'slug': self.slug})


class Pin(models.Model):
    MEDIA_TYPES = (
        ('image', 'Изображение'),
        ('video', 'Видео'),
    )

    title = models.CharField(max_length=200, verbose_name="Название")
    description = models.TextField(blank=True, verbose_name="Описание")
    media_type = models.CharField(max_length=10, choices=MEDIA_TYPES, default='image', verbose_name="Тип медиа")

    # Для изображений
    image = models.ImageField(upload_to='pins/images/%Y/%m/', blank=True, null=True, verbose_name="Изображение")
    image_thumbnail = ImageSpecField(
        source='image',
        processors=[ResizeToFill(300, 300)],
        format='JPEG',
        options={'quality': 85}
    )
    image_medium = ImageSpecField(
        source='image',
        processors=[ResizeToFill(600, 600)],
        format='JPEG',
        options={'quality': 90}
    )

    # Для видео
    video_file = models.FileField(upload_to='pins/videos/%Y/%m/', blank=True, null=True, verbose_name="Видеофайл")
    external_video_url = models.URLField(blank=True, verbose_name="Ссылка на YouTube/Vimeo")

    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name='pins', verbose_name="Автор")
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='pins', verbose_name="Категория")

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Создан")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлён")

    class Meta:
        verbose_name = "Пин"
        verbose_name_plural = "Пины"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['-created_at']),
        ]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('pins:detail', kwargs={'pk': self.pk})

    @property
    def likes_count(self):
        return self.likes.count()

    @property
    def saves_count(self):
        return self.saves.count()


class Like(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='likes', verbose_name="Пользователь")
    pin = models.ForeignKey(Pin, on_delete=models.CASCADE, related_name='likes', verbose_name="Пин")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Поставлен")

    class Meta:
        verbose_name = "Лайк"
        verbose_name_plural = "Лайки"
        unique_together = ('user', 'pin')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} лайкнул {self.pin.title}"


class Save(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saves', verbose_name="Пользователь")
    pin = models.ForeignKey(Pin, on_delete=models.CASCADE, related_name='saves', verbose_name="Пин")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Сохранён")

    class Meta:
        verbose_name = "Сохранение"
        verbose_name_plural = "Сохранения"
        unique_together = ('user', 'pin')
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} сохранил {self.pin.title}"


class Comment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments', verbose_name="Пользователь")
    pin = models.ForeignKey(Pin, on_delete=models.CASCADE, related_name='comments', verbose_name="Пин")
    text = models.TextField(verbose_name="Текст комментария")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Написан")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="Обновлён")

    class Meta:
        verbose_name = "Комментарий"
        verbose_name_plural = "Комментарии"
        ordering = ['-created_at']

    def __str__(self):
        return f"Комментарий от {self.user.username} к {self.pin.title}"