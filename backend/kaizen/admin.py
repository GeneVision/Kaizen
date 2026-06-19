from django.contrib import admin
from .models import KaizenArea, Challenge, FeynmanEntry, QuizQuestion, QuizAttempt, UserProgress

admin.site.register(KaizenArea)

admin.site.register(Challenge)

admin.site.register(FeynmanEntry)

admin.site.register(QuizQuestion)

admin.site.register(QuizAttempt)

admin.site.register(UserProgress)
