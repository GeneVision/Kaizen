from rest_framework import serializers

from .models import KaizenArea, Challenge, FeynmanEntry, QuizAttempt, QuizQuestion, UserProgress


class KaizenAreaSerializer(serializers.ModelSerializer):

    class Meta:
        model = KaizenArea

        fields = [
            "id",
            "name",
            "created_at"
        ]

class ChallengeSerializer(serializers.ModelSerializer):

    class Meta:
        model = Challenge

        fields = [
            "id",
            "area",
            "title",
            "description",
            "challenge_date",
            "completed",
            "created_at"
        ]

class FeynmanEntrySerializer(serializers.ModelSerializer):

    class Meta:
        model = FeynmanEntry

        fields = [
            "id",
            "challenge",
            "explanation",
            "created_at"
        ]

class QuizQuestionSerializer(serializers.ModelSerializer):

    class Meta:
        model = QuizQuestion

        fields = [
            "id",
            "area",
            "question",
            "answer",
            "created_at"
        ]

class QuizAttemptSerializer(serializers.ModelSerializer):

    class Meta:
        model = QuizAttempt

        fields = [
            "id",
            "area",
            "score",
            "total_questions",
            "created_at"
        ]

class UserProgressSerializer(serializers.ModelSerializer):

    class Meta:
        model = UserProgress

        fields = [
            "current_streak",
            "longest_streak",
            "xp",
            "level",
            "last_activity_date"
        ]

class DashboardSerializer(serializers.Serializer):

    current_streak = serializers.IntegerField()

    longest_streak = serializers.IntegerField()

    xp = serializers.IntegerField()

    level = serializers.IntegerField()

    total_areas = serializers.IntegerField()

    total_challenges = serializers.IntegerField()

    completed_challenges = serializers.IntegerField()

    total_feynman_entries = serializers.IntegerField()

    total_quiz_attempts = serializers.IntegerField()

    average_quiz_score = serializers.FloatField()