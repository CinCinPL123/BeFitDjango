from django.contrib.auth.decorators import login_required, permission_required
from django.shortcuts import get_object_or_404, redirect, render
from django.db.models import Sum, Avg, Max, Count, F
from datetime import datetime, timedelta
from .models import ExerciseType, Session, Exercise
from .forms import ExerciseTypeForm, SessionForm, ExerciseForm

def home(request):
    return render(request, "home.html")

def exercisetype_list(request):
    exercise_types = ExerciseType.objects.all()
    return render(request, 'workouts/exercisetype_list.html', {'exercise_types': exercise_types})

def exercisetype_detail(request, pk):
    exercise_type = get_object_or_404(ExerciseType, pk=pk)
    return render(request, 'workouts/exercisetype_detail.html', {'exercise_type': exercise_type})

@permission_required('workouts.add_exercisetype')
def exercisetype_create(request):
    if request.method == 'POST':
        form = ExerciseTypeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('exercisetype_list')
    else:
        form = ExerciseTypeForm()
    return render(request, 'workouts/exercisetype_form.html', {'form': form})

@permission_required('workouts.change_exercisetype')
def exercisetype_edit(request, pk):
    exercise_type = get_object_or_404(ExerciseType, pk=pk)
    if request.method == 'POST':
        form = ExerciseTypeForm(request.POST, instance=exercise_type)
        if form.is_valid():
            form.save()
            return redirect('exercisetype_list')
    else:
        form = ExerciseTypeForm(instance=exercise_type)
    return render(request, 'workouts/exercisetype_form.html', {'form': form, 'exercise_type': exercise_type})

@permission_required('workouts.delete_exercisetype')
def exercisetype_delete(request, pk):
    exercise_type = get_object_or_404(ExerciseType, pk=pk)
    if request.method == 'POST':
        exercise_type.delete()
        return redirect('exercisetype_list')
    return render(request, 'workouts/exercisetype_confirm_delete.html', {'exercise_type': exercise_type})

@login_required
def session_list(request):
    sessions = Session.objects.filter(created_by=request.user).order_by('-start_time')
    return render(request, 'workouts/session_list.html', {'sessions': sessions})

@login_required
def session_detail(request, pk):
    session = get_object_or_404(Session, pk=pk, created_by=request.user)
    return render(request, 'workouts/session_detail.html', {'session': session})

@login_required
def session_create(request):
    if request.method == 'POST':
        form = SessionForm(request.POST)
        if form.is_valid():
            session = form.save(commit=False)
            session.created_by = request.user
            session.save()
            return redirect('session_list')
    else:
        form = SessionForm()
    return render(request, 'workouts/session_form.html', {'form': form})

@login_required
def session_edit(request, pk):
    session = get_object_or_404(Session, pk=pk, created_by=request.user)
    if request.method == 'POST':
        form = SessionForm(request.POST, instance=session)
        if form.is_valid():
            form.save()
            return redirect('session_list')
    else:
        form = SessionForm(instance=session)
    return render(request, 'workouts/session_form.html', {'form': form, 'session': session})

@login_required
def session_delete(request, pk):
    session = get_object_or_404(Session, pk=pk, created_by=request.user)
    if request.method == 'POST':
        session.delete()
        return redirect('session_list')
    return render(request, 'workouts/session_confirm_delete.html', {'session': session})

@login_required
def exercise_list(request):
    exercises = Exercise.objects.filter(created_by=request.user).select_related('session', 'exercise_type')
    return render(request, 'workouts/exercise_list.html', {'exercises': exercises})

@login_required
def exercise_detail(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk, created_by=request.user)
    return render(request, 'workouts/exercise_detail.html', {'exercise': exercise})

@login_required
def exercise_create(request):
    if request.method == 'POST':
        form = ExerciseForm(request.POST)
        if form.is_valid():
            exercise = form.save(commit=False)
            exercise.created_by = request.user
            exercise.save()
            return redirect('exercise_list')
    else:
        form = ExerciseForm()
        form.fields['session'].queryset = Session.objects.filter(created_by=request.user)
    return render(request, 'workouts/exercise_form.html', {'form': form})

@login_required
def exercise_edit(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk, created_by=request.user)
    if request.method == 'POST':
        form = ExerciseForm(request.POST, instance=exercise)
        if form.is_valid():
            form.save()
            return redirect('exercise_list')
    else:
        form = ExerciseForm(instance=exercise)
        form.fields['session'].queryset = Session.objects.filter(created_by=request.user)
    return render(request, 'workouts/exercise_form.html', {'form': form, 'exercise': exercise})

@login_required
def exercise_delete(request, pk):
    exercise = get_object_or_404(Exercise, pk=pk, created_by=request.user)
    if request.method == 'POST':
        exercise.delete()
        return redirect('exercise_list')
    return render(request, 'workouts/exercise_confirm_delete.html', {'exercise': exercise})

@login_required
def stats(request):
    four_weeks_ago = datetime.now() - timedelta(weeks=4)
    
    statistics = Exercise.objects.filter(
        created_by=request.user,
        session__start_time__gte=four_weeks_ago
    ).values('exercise_type__name').annotate(
        execution_count=Count('id'),
        total_repetitions=Sum(F('series') * F('repetitions')),
        average_weight=Avg('weight'),
        max_weight=Max('weight')
    ).order_by('exercise_type__name')
    
    return render(request, 'workouts/stats.html', {'statistics': statistics})
