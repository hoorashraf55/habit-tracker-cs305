import json
from datetime import timedelta

from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_POST

from .forms import HabitForm, RegisterForm
from .models import CheckIn, Habit


def register(request):
    """Create an account and log the new user in."""
    if request.user.is_authenticated:
        return redirect("index")
    form = RegisterForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, "Welcome! Your account was created.")
        return redirect("index")
    return render(request, "registration/register.html", {"form": form})


def _last_7_days_chart(user):
    """Return {'labels': [...], 'data': [...]} of completions per day, oldest first."""
    today = timezone.localdate()
    days = [today - timedelta(days=i) for i in range(6, -1, -1)]
    rows = (
        CheckIn.objects.filter(habit__user=user, date__gte=days[0], date__lte=today)
        .values("date")
        .annotate(total=Count("id"))
    )
    counts = {row["date"]: row["total"] for row in rows}
    return {
        "labels": [d.strftime("%a %d") for d in days],
        "data": [counts.get(d, 0) for d in days],
    }


@login_required
def index(request):
    """Dashboard: only the current user's habits are queried."""
    if request.method == "POST":
        form = HabitForm(request.POST, user=request.user)
        if form.is_valid():
            habit = form.save(commit=False)
            habit.user = request.user
            habit.save()
            messages.success(request, f'Habit "{habit.name}" created.')
            return redirect("index")
    else:
        form = HabitForm(user=request.user)

    habits = Habit.objects.filter(user=request.user).prefetch_related("checkins")
    context = {
        "form": form,
        "habits": habits,
        "chart_json": _last_7_days_chart(request.user),
    }
    return render(request, "tracker/index.html", context)


@login_required
@require_POST
def habit_delete(request, pk):
    # Filtering by user means other users' habits return 404, never data.
    habit = get_object_or_404(Habit, pk=pk, user=request.user)
    name = habit.name
    habit.delete()
    messages.success(request, f'Habit "{name}" deleted.')
    return redirect("index")


@login_required
@require_POST
def habit_checkin(request, pk):
    habit = get_object_or_404(Habit, pk=pk, user=request.user)
    # View-level check: get_or_create is atomic and falls back to a fetch if the
    # DB unique constraint rejects a concurrent duplicate.
    _, created = CheckIn.objects.get_or_create(habit=habit, date=timezone.localdate())
    if created:
        messages.success(request, f'Checked in "{habit.name}" for today. Nice work!')
    else:
        messages.warning(request, f'"{habit.name}" is already checked in today.')
    return redirect("index")
