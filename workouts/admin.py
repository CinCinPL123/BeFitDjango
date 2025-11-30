from django.contrib import admin
from .models import ExerciseType, Session, Exercise

admin.site.register(ExerciseType)
admin.site.register(Session)
admin.site.register(Exercise)
