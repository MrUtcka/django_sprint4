from django.db import models
from django.db.models import Count
from django.contrib.auth import get_user_model
from django.urls import reverse_lazy
from django.utils import timezone

User = get_user_model()


class BaseModel(models.Model):
    is_published = models.BooleanField('Опубликовано',
                                       default=True,
                                       help_text=(
                                           'Снимите галочку, '
                                           'чтобы скрыть публикацию.'
                                       ))
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        abstract = True


class Category(BaseModel):
    title = models.CharField('Заголовок', max_length=256)
    description = models.TextField('Описание')
    slug = models.SlugField('Идентификатор',
                            unique=True,
                            help_text=(
                                'Идентификатор страницы для URL; '
                                'разрешены символы латиницы, '
                                'цифры, дефис и подчёркивание.'
                            ))

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'Категории'


class Location(BaseModel):
    name = models.CharField('Название места', max_length=256)

    class Meta:
        verbose_name = 'местоположение'
        verbose_name_plural = 'Местоположения'


class PostQuerySet(models.QuerySet):
    """Набор запросов для модели Post."""

    def published(self):
        return self.filter(
            pub_date__lte=timezone.now(),
            is_published=True,
            category__is_published=True,
        )

    def with_comment_count(self):
        return self.annotate(comment_count=Count('comments'))


class PostManager(models.Manager.from_queryset(PostQuerySet)):
    """Менеджер модели Post."""


class Post(BaseModel):
    title = models.CharField('Заголовок', max_length=256)
    text = models.TextField('Текст')
    pub_date = models.DateTimeField('Дата и время публикации',
                                    help_text=(
                                        'Если установить дату и время '
                                        'в будущем — можно делать '
                                        'отложенные публикации.'
                                    ))
    author = models.ForeignKey(User,
                               on_delete=models.CASCADE,
                               verbose_name='Автор публикации')
    location = models.ForeignKey(Location,
                                 on_delete=models.SET_NULL,
                                 blank=True,
                                 null=True,
                                 verbose_name='Местоположение')
    category = models.ForeignKey(Category,
                                 on_delete=models.SET_NULL,
                                 null=True,
                                 verbose_name='Категория')
    image = models.ImageField('Изображение',
                              upload_to='posts_images',
                              blank=True)

    objects = PostManager()

    def get_absolute_url(self):
        return reverse_lazy('blog:post_detail', kwargs={'post_id': self.pk})

    class Meta:
        verbose_name = 'публикация'
        verbose_name_plural = 'Публикации'
        ordering = ('-pub_date', )


class Comment(models.Model):
    text = models.TextField('Текст комментария')
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post,
                             on_delete=models.CASCADE,
                             related_name='comments')
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    class Meta:
        ordering = ('created_at',)
        verbose_name = 'комментарий'
        verbose_name_plural = 'Комментарии'
