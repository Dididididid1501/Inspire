from django.contrib import admin
from .models import Category, Pin, Like, Save, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


class LikeInline(admin.TabularInline):
    model = Like
    extra = 0
    readonly_fields = ['user', 'created_at']


class SaveInline(admin.TabularInline):
    model = Save
    extra = 0
    readonly_fields = ['user', 'created_at']


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ['user', 'created_at']


@admin.register(Pin)
class PinAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'media_type', 'created_at', 'likes_count', 'saves_count']
    list_filter = ['media_type', 'category', 'created_at']
    search_fields = ['title', 'description', 'author__username']
    readonly_fields = ['created_at', 'updated_at', 'likes_count', 'saves_count']
    inlines = [LikeInline, SaveInline, CommentInline]
    fieldsets = (
        (None, {
            'fields': ('title', 'description', 'author', 'category', 'media_type')
        }),
        ('Медиа', {
            'fields': ('image', 'video_file', 'external_video_url')
        }),
        ('Метаданные', {
            'fields': ('created_at', 'updated_at', 'likes_count', 'saves_count')
        }),
    )

    def likes_count(self, obj):
        return obj.likes.count()
    likes_count.short_description = 'Лайков'

    def saves_count(self, obj):
        return obj.saves.count()
    saves_count.short_description = 'Сохранений'


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ['user', 'pin', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'pin__title']


@admin.register(Save)
class SaveAdmin(admin.ModelAdmin):
    list_display = ['user', 'pin', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'pin__title']


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['user', 'pin', 'text_preview', 'created_at']
    list_filter = ['created_at']
    search_fields = ['user__username', 'pin__title', 'text']

    def text_preview(self, obj):
        return obj.text[:50] + '...' if len(obj.text) > 50 else obj.text
    text_preview.short_description = 'Текст'