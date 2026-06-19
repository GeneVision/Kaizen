from django.db import models
from django.conf import settings


class KaizenArea(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="areas"
    )

    name = models.CharField(
        max_length=100
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.name
    
class Challenge(models.Model):

    area = models.ForeignKey(
        KaizenArea,
        on_delete=models.CASCADE,
        related_name="challenges"
    )

    title = models.CharField(
        max_length=200
    )

    description = models.TextField(
        blank=True
    )

    challenge_date = models.DateField()

    completed = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title

class FeynmanEntry(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="feynman_entries"
    )

    challenge = models.ForeignKey(
        Challenge,
        on_delete=models.CASCADE,
        related_name="feynman_entries"
    )

    explanation = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return (
            f"{self.user.username} - "
            f"{self.challenge.title}"
        )
    
class QuizQuestion(models.Model):

    area = models.ForeignKey(
        KaizenArea,
        on_delete=models.CASCADE,
        related_name="quiz_questions"
    )

    question = models.TextField()

    answer = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.question
    
class QuizAttempt(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="quiz_attempts"
    )

    area = models.ForeignKey(
        KaizenArea,
        on_delete=models.CASCADE,
        related_name="quiz_attempts"
    )

    score = models.IntegerField()

    total_questions = models.IntegerField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

class UserProgress(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="progress"
    )
    
    xp = models.IntegerField(
    default=0
    )

    level = models.IntegerField(
        default=1
    )

    current_streak = models.IntegerField(
        default=0
    )

    longest_streak = models.IntegerField(
        default=0
    )

    last_activity_date = models.DateField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.user.username