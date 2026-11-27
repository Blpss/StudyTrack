from django.db import models
from django.contrib.auth.models import User


class Subject(models.Model):

    name = models.CharField(
        max_length=100
    )

    description = models.TextField(
        blank=True,
        default=""
    )

    icon = models.CharField(
        max_length=20,
        blank=True,
        default=""
    )

    def __str__(self):
        return self.name


class Topic(models.Model):

    subject = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='topics'
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True,
        default=""
    )

    content = models.TextField(
        blank=True,
        default=""
    )

    def __str__(self):
        return self.title


class Progress(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    topic = models.CharField(
        max_length=100
    )

    completed = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.topic}"