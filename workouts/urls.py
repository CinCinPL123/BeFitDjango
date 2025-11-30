from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('exercise-types/', views.exercisetype_list, name='exercisetype_list'),
    path('exercise-types/<int:pk>/', views.exercisetype_detail, name='exercisetype_detail'),
    path('exercise-types/create/', views.exercisetype_create, name='exercisetype_create'),
    path('exercise-types/<int:pk>/edit/', views.exercisetype_edit, name='exercisetype_edit'),
    path('exercise-types/<int:pk>/delete/', views.exercisetype_delete, name='exercisetype_delete'),

    path('sessions/', views.session_list, name='session_list'),
    path('sessions/<int:pk>/', views.session_detail, name='session_detail'),
    path('sessions/create/', views.session_create, name='session_create'),
    path('sessions/<int:pk>/edit/', views.session_edit, name='session_edit'),
    path('sessions/<int:pk>/delete/', views.session_delete, name='session_delete'),

    path('exercises/', views.exercise_list, name='exercise_list'),
    path('exercises/<int:pk>/', views.exercise_detail, name='exercise_detail'),
    path('exercises/create/', views.exercise_create, name='exercise_create'),
    path('exercises/<int:pk>/edit/', views.exercise_edit, name='exercise_edit'),
    path('exercises/<int:pk>/delete/', views.exercise_delete, name='exercise_delete'),

    path('stats/', views.stats, name='stats'),
]
