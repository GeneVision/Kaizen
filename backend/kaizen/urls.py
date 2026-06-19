from django.urls import path
from .views import (KaizenAreaListCreateView, KaizenAreaDeleteView, ChallengeListCreateView,
                    CompleteChallengeView, FeynmanEntryListCreateView, QuizQuestionListCreateView, 
                    QuizAttemptListCreateView, UserProgressView, DashboardView)

urlpatterns = [

    path(
        "areas/",
        KaizenAreaListCreateView.as_view(),
        name="areas"
    ),

    path(
        "areas/<int:pk>/",
        KaizenAreaDeleteView.as_view(),
        name="delete-area"
    ),

    path(
        "challenges/",
        ChallengeListCreateView.as_view(),
        name="challenges"
    ),

    path(
        "challenges/<int:pk>/complete/",
        CompleteChallengeView.as_view(),
        name="complete-challenge"
    ),

    path(
        "feynman/",
        FeynmanEntryListCreateView.as_view(),
        name="feynman"
    ),
    
    path(
        "quiz/questions/",
        QuizQuestionListCreateView.as_view(),
        name="quiz-questions"
    ),

    path(
        "quiz/attempts/",
        QuizAttemptListCreateView.as_view(),
        name="quiz-attempts"
    ),

    path(
        "progress/",
        UserProgressView.as_view(),
        name="progress"
    ),

    path(
        "dashboard/",
        DashboardView.as_view(),
        name="dashboard"
    )
]