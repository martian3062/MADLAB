from django.db import models


class ResearchArtifact(models.Model):
    class ArtifactType(models.TextChoices):
        FILING = "filing", "Filing"
        NEWS = "news", "News"
        NOTE = "note", "Note"
        TRANSCRIPT = "transcript", "Transcript"
        SUMMARY = "summary", "Summary"

    title = models.CharField(max_length=255)
    artifact_type = models.CharField(
        max_length=32,
        choices=ArtifactType.choices,
        default=ArtifactType.NOTE,
    )
    source_url = models.URLField(blank=True)
    metadata = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self) -> str:
        return f"{self.artifact_type}: {self.title}"

