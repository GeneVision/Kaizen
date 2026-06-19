from rest_framework import generics
from rest_framework.permissions import (IsAuthenticated)
from rest_framework.views import APIView
from rest_framework.response import Response
from datetime import date, timedelta
from .models import KaizenArea, Challenge, FeynmanEntry, QuizQuestion, QuizAttempt, UserProgress
from .serializers import (KaizenAreaSerializer, ChallengeSerializer, 
                          FeynmanEntrySerializer, QuizAttemptSerializer, 
                          QuizQuestionSerializer, UserProgressSerializer,
                          DashboardSerializer)

# Create your views here.
def update_user_streak(user):

    progress, created = (
        UserProgress.objects.get_or_create(
            user=user
        )
    )

    today = date.today()

    if progress.last_activity_date is None:

        progress.current_streak = 1
        progress.longest_streak = 1

    elif (
        progress.last_activity_date
        == today
    ):

        return progress

    elif (
        progress.last_activity_date
        == today - timedelta(days=1)
    ):

        progress.current_streak += 1

        if (
            progress.current_streak
            > progress.longest_streak
        ):
            progress.longest_streak = (
                progress.current_streak
            )

    else:

        progress.current_streak = 1

    progress.last_activity_date = today

    progress.save()

    return progress

def add_xp(user,amount):

    progress, created = (
        UserProgress.objects.get_or_create(
            user=user
        )
    )

    progress.xp += amount

    progress.level = (
        progress.xp // 100
    ) + 1

    progress.save()

    return progress

class KaizenAreaListCreateView(generics.ListCreateAPIView):
    serializer_class = (KaizenAreaSerializer)

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return KaizenArea.objects.filter(user=self.request.user)

    def perform_create(
        self,
        serializer
    ):

        serializer.save(
            user=self.request.user
        )

class KaizenAreaDeleteView(generics.DestroyAPIView):

    serializer_class = (KaizenAreaSerializer)

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return KaizenArea.objects.filter(
            user=self.request.user
        )
    
class ChallengeListCreateView(generics.ListCreateAPIView):

    serializer_class = (ChallengeSerializer)

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return Challenge.objects.filter(
            area__user=self.request.user
        )
    
class CompleteChallengeView(APIView):

    permission_classes = [IsAuthenticated]

    def post(self,request,pk):

        challenge = Challenge.objects.get(pk=pk,area__user=request.user)

        challenge.completed = True

        challenge.save()

        update_user_streak(request.user)

        add_xp(request.user,10)

        return Response({
                "message":
                "Challenge completed"
        })
    
class FeynmanEntryListCreateView(generics.ListCreateAPIView):

    serializer_class = (FeynmanEntrySerializer)

    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return FeynmanEntry.objects.filter(
            user=self.request.user
        )

    def perform_create(self,serializer):

        serializer.save(
            user=self.request.user
        )

        add_xp(
        self.request.user,
        20
        )

class QuizQuestionListCreateView(generics.ListCreateAPIView):

    serializer_class = QuizQuestionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return QuizQuestion.objects.filter(
            area__user=self.request.user
        )
    
class QuizAttemptListCreateView(generics.ListCreateAPIView):

    serializer_class = QuizAttemptSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):

        return QuizAttempt.objects.filter(
            user=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            user=self.request.user
        )

        add_xp(
        self.request.user,
        30)

class UserProgressView(generics.RetrieveAPIView):

    serializer_class = (
        UserProgressSerializer
    )

    permission_classes = [
        IsAuthenticated
    ]

    def get_object(self):

        progress, created = (
            UserProgress.objects.get_or_create(
                user=self.request.user
            )
        )

        return progress
    
class DashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self,request):

        progress, created = (
            UserProgress.objects.get_or_create(
                user=request.user
            )
        )

        areas = KaizenArea.objects.filter(
            user=request.user
        )

        challenges = Challenge.objects.filter(
            area__user=request.user
        )

        completed_challenges = (
            challenges.filter(
                completed=True
            ).count()
        )

        quiz_attempts = (
            QuizAttempt.objects.filter(
                user=request.user
            )
        )

        avg_score = 0

        if quiz_attempts.exists():

            avg_score = sum(
                attempt.score
                for attempt in quiz_attempts
            ) / quiz_attempts.count()

        data = {

            "current_streak":
                progress.current_streak,

            "longest_streak":
                progress.longest_streak,

            "xp":
                progress.xp,

            "level":
                progress.level,

            "total_areas":
                areas.count(),

            "total_challenges":
                challenges.count(),

            "completed_challenges":
                completed_challenges,

            "total_feynman_entries":
                FeynmanEntry.objects.filter(
                    user=request.user
                ).count(),

            "total_quiz_attempts":
                quiz_attempts.count(),

            "average_quiz_score":
                round(avg_score, 2)
        }

        serializer = (
            DashboardSerializer(data)
        )

        return Response(
            serializer.data
        )