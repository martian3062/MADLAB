from django.contrib import admin

from apps.research.models import ResearchArtifact


@admin.register(ResearchArtifact)
class ResearchArtifactAdmin(admin.ModelAdmin):
    list_display = ("title", "artifact_type", "created_at")
    search_fields = ("title", "source_url")
    list_filter = ("artifact_type", "created_at")

