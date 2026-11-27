from datetime import timedelta

from django.contrib.auth.models import User
from django.db import IntegrityError, transaction
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import CheckIn, Habit


class HabitTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user("alice", password="pass12345!")
        self.other = User.objects.create_user("bob", password="pass12345!")
        self.habit = Habit.objects.create(user=self.user, name="Read")
        self.today = timezone.localdate()

    def checkin(self, days_ago):
        CheckIn.objects.create(habit=self.habit, date=self.today - timedelta(days=days_ago))

    def streak(self):
        return Habit.objects.get(pk=self.habit.pk).current_streak()

    # ---- streaks
    def test_no_checkins_is_zero(self):
        self.assertEqual(self.streak(), 0)

    def test_streak_including_today(self):
        for d in (0, 1, 2):
            self.checkin(d)
        self.assertEqual(self.streak(), 3)

    def test_streak_alive_if_only_yesterday(self):
        for d in (1, 2):
            self.checkin(d)
        self.assertEqual(self.streak(), 2)

    def test_streak_resets_after_missed_day(self):
        for d in (2, 3):
            self.checkin(d)
        self.assertEqual(self.streak(), 0)

    def test_gap_breaks_streak(self):
        for d in (0, 1, 3, 4):
            self.checkin(d)
        self.assertEqual(self.streak(), 2)

    # ---- duplicate constraint
    def test_db_constraint_blocks_duplicate(self):
        self.checkin(0)
        with self.assertRaises(IntegrityError), transaction.atomic():
            self.checkin(0)

    def test_view_blocks_duplicate(self):
        self.client.login(username="alice", password="pass12345!")
        url = reverse("habit_checkin", args=[self.habit.pk])
        self.client.post(url)
        self.client.post(url)
        self.assertEqual(CheckIn.objects.filter(habit=self.habit).count(), 1)

    # ---- security
    def test_login_required(self):
        response = self.client.get(reverse("index"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_cannot_touch_other_users_habit(self):
        self.client.login(username="bob", password="pass12345!")
        self.assertEqual(self.client.post(reverse("habit_checkin", args=[self.habit.pk])).status_code, 404)
        self.assertEqual(self.client.post(reverse("habit_delete", args=[self.habit.pk])).status_code, 404)
        self.assertTrue(Habit.objects.filter(pk=self.habit.pk).exists())

    def test_delete_requires_post(self):
        self.client.login(username="alice", password="pass12345!")
        response = self.client.get(reverse("habit_delete", args=[self.habit.pk]))
        self.assertEqual(response.status_code, 405)