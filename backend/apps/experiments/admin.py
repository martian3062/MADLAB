from django.contrib import admin

from apps.experiments.models import ExperimentRun


@admin.register(ExperimentRun)
class ExperimentRunAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "created_at", "updated_at")
    search_fields = ("name", "hypothesis")
    list_filter = ("status", "created_at")

