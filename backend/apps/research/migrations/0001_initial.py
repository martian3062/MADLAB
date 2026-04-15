from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="ResearchArtifact",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True,
                        primary_key=True,
                        serialize=False,
                        verbose_name="ID",
                    ),
                ),
                ("title", models.CharField(max_length=255)),
                (
                    "artifact_type",
                    models.CharField(
                        choices=[
                            ("filing", "Filing"),
                            ("news", "News"),
                            ("note", "Note"),
                            ("transcript", "Transcript"),
                            ("summary", "Summary"),
                        ],
                        default="note",
                        max_length=32,
                    ),
                ),
                ("source_url", models.URLField(blank=True)),
                ("metadata", models.JSONField(blank=True, default=dict)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
            ],
        ),
    ]

