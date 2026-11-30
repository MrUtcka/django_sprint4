from django.contrib import admin
from django.contrib.admin.decorators import register
from .models import Post, Category, Location, Comment


@register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'pub_date',
        'author',
        'location',
        'category',
        'is_published',
        'created_at',
    )
    list_editable = (
        'is_published',
        'location',
        'category',
    )
    search_fields = (
        'title',
        'text',
        'author__username',
        'author__first_name',
        'author__last_name',
    )
    list_filter = (
        'is_published',
        'category',
        'location',
        'pub_date',
        'author',
    )


@register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'slug',
        'is_published',
        'created_at',
    )
    list_editable = ('is_published',)
    search_fields = (
        'title',
        'description',
        'slug',
    )
    list_filter = (
        'is_published',
        'created_at',
    )


@register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'is_published',
        'created_at',
    )
    list_editable = ('is_published',)
    search_fields = ('name',)
    list_filter = (
        'is_published',
        'created_at',
    )


@register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = (
        'text',
        'author',
        'post',
        'created_at',
    )
    search_fields = (
        'text',
        'author__username',
        'post__title',
    )
    list_filter = (
        'created_at',
        'author',
    )
