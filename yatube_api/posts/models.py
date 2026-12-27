from django.contrib.auth import get_user_model
from django.db import models

MAX_LENGTH = 200
MAX_PREVIEW_LENGTH = 60

User = get_user_model()


class Group(models.Model):
    title = models.CharField(max_length=MAX_LENGTH)
    slug = models.SlugField(unique=True)
    description = models.TextField()

    def __str__(self):
        return self.title[:MAX_PREVIEW_LENGTH]


class Post(models.Model):
    text = models.TextField()
    pub_date = models.DateTimeField('Дата публикации', auto_now_add=True)
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='posts/', null=True, blank=True)
    group = models.ForeignKey(
        Group,
        on_delete=models.SET_NULL,
        blank=True,
        null=True
    )

    class Meta:
        default_related_name = 'posts'

    def __str__(self):
        return f'{self.pk}. {self.text[:MAX_PREVIEW_LENGTH]}'


class Comment(models.Model):
    author = models.ForeignKey(User, on_delete=models.CASCADE)
    post = models.ForeignKey(Post, on_delete=models.CASCADE)
    text = models.TextField()
    created = models.DateTimeField('Дата добавления', auto_now_add=True)

    class Meta:
        default_related_name = 'comments'

    def __str__(self):
        return f'{self.pk}. {self.text[:MAX_PREVIEW_LENGTH]}'
