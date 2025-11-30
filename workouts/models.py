from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator

User = get_user_model()

class ExerciseType(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Session(models.Model):
    start_time = models.DateTimeField()
    end_time = models.DateTimeField(null=True, blank=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sessions')

    def __str__(self):
        return f"Session {self.id} - {self.start_time}"

class Exercise(models.Model):
    session = models.ForeignKey(Session, on_delete=models.CASCADE, related_name='exercises')
    exercise_type = models.ForeignKey(ExerciseType, on_delete=models.CASCADE, related_name='exercises')
    weight = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    series = models.IntegerField(validators=[MinValueValidator(1)])
    repetitions = models.IntegerField(validators=[MinValueValidator(1)])
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, related_name='exercises')

    def __str__(self):
        return f"{self.exercise_type.name} - {self.series}x{self.repetitions}"
