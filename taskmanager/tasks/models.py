import uuid

from django.db import models


class Task(models.Model):
    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
        verbose_name='UUID',
    )

    title = models.CharField(
        max_length=150,
        verbose_name='Название',
        unique=True,
    )

    description = models.TextField(
        verbose_name='Описание'
    )

    class Status(models.TextChoices):
        CREATED = 'Создано', 'Создано'
        IN_PROGRESS = 'В работе', 'В работе'
        DONE = 'Завершено', 'Завершено'

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.CREATED,
        db_index=True,
        verbose_name='Статус',
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Создано'
    )

    def __str__(self):
        return self.title

    class Meta:
        ordering = ('created_at'),
        verbose_name = 'Задача'
        verbose_name_plural = 'Задачи'
