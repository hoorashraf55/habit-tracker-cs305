from django.contrib import admin

from .models import CheckIn, Habit


class CheckInInline(admin.TabularInline):
    model = CheckIn
    extra = 0


@admin.register(Habit)
class HabitAdmin(admin.ModelAdmin):
    list_display = ("name", "user", "created_at")
    list_filter = ("user",)
    search_fields = ("name", "user__username")
    inlines = [CheckInInline]


@admin.register(CheckIn)
class CheckInAdmin(admin.ModelAdmin):
    list_display = ("habit", "date")
    list_filter = ("date",)
