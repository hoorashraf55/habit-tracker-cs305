from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone


class Habit(models.Model):
    """A habit owned by exactly one user."""

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="habits")
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]
        constraints = [
            # A user cannot have two habits with the same name.
            models.UniqueConstraint(fields=["user", "name"], name="unique_habit_name_per_user"),
        ]

    def __str__(self):
        return f"{self.name} ({self.user})"

    # NOTE: these methods read self.checkins.all(), so when the view uses
    # prefetch_related("checkins") no extra queries are made per habit.
    def _dates(self):
        return {c.date for c in self.checkins.all()}

    def total_completions(self):
        return len(self.checkins.all())

    def checked_in_today(self):
        return timezone.localdate() in self._dates()

    def current_streak(self):
        """
        Number of consecutive days ending today (if checked in today) or
        ending yesterday (if today is not checked in yet, so the streak is
        still "alive"). A missed day before that resets the streak to 0.
        """
        dates = self._dates()
        today = timezone.localdate()
        day = today if today in dates else today - timedelta(days=1)
        streak = 0
        while day in dates:
            streak += 1
            day -= timedelta(days=1)
        return streak


class CheckIn(models.Model):
    """One completion of a habit on one calendar day."""

    habit = models.ForeignKey(Habit, on_delete=models.CASCADE, related_name="checkins")
    date = models.DateField(default=timezone.localdate)

    class Meta:
        ordering = ["-date"]
        constraints = [
            # Database-level guarantee: one check-in per habit per day.
            models.UniqueConstraint(fields=["habit", "date"], name="unique_checkin_per_habit_per_day"),
        ]

    def __str__(self):
        return f"{self.habit.name} on {self.date}"
