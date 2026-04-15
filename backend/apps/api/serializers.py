from rest_framework import serializers

from apps.experiments.models import ExperimentRun


class ExperimentRunSerializer(serializers.ModelSerializer):
    status_label = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = ExperimentRun
        fields = [
            "id",
            "name",
            "hypothesis",
            "status",
            "status_label",
            "config",
            "summary",
            "created_at",
            "updated_at",
        ]

