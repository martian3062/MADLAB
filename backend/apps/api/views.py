import os

from django.db.models import Count
from rest_framework import generics
from rest_framework.response import Response
from rest_framework.views import APIView

from apps.api.serializers import ExperimentRunSerializer
from apps.experiments.models import ExperimentRun
from apps.research.models import ResearchArtifact
from services.workflows.research_graph import get_research_blueprint


class HealthCheckView(APIView):
    def get(self, request):
        return Response({"status": "ok"})


class StackProfileView(APIView):
    def get(self, request):
        return Response(
            {
                "project": "MADLAB",
                "reasoning": {
                    "provider": "Groq",
                    "default_model": os.getenv(
                        "GROQ_MODEL_DEFAULT", "llama-3.3-70b-versatile"
                    ),
                    "heavy_model": os.getenv(
                        "GROQ_MODEL_HEAVY", "openai/gpt-oss-120b"
                    ),
                    "router_model": os.getenv(
                        "GROQ_MODEL_ROUTER", "llama-3.1-8b-instant"
                    ),
                },
                "web_ingestion": {
                    "public_web": "Firecrawl",
                    "interactive_web": "TinyFish",
                },
                "memory": {"provider": "ChromaDB"},
                "quant": ["Polars", "DuckDB", "vectorbt"],
                "platform": ["Django", "Django REST Framework", "Next.js"],
            }
        )


class WorkflowBlueprintView(APIView):
    def get(self, request):
        return Response(get_research_blueprint())


class DashboardView(APIView):
    def get(self, request):
        recent_experiments = ExperimentRun.objects.order_by("-updated_at")[:5]
        status_counts = {
            entry["status"]: entry["total"]
            for entry in ExperimentRun.objects.values("status").annotate(total=Count("id"))
        }

        return Response(
            {
                "health": "ok",
                "metrics": {
                    "total_experiments": ExperimentRun.objects.count(),
                    "active_runs": status_counts.get("running", 0)
                    + status_counts.get("queued", 0),
                    "research_artifacts": ResearchArtifact.objects.count(),
                    "completed_runs": status_counts.get("succeeded", 0),
                },
                "stack_profile": StackProfileView().get(request).data,
                "workflow_blueprint": get_research_blueprint(),
                "recent_experiments": ExperimentRunSerializer(
                    recent_experiments,
                    many=True,
                ).data,
            }
        )


class ExperimentRunListCreateView(generics.ListCreateAPIView):
    serializer_class = ExperimentRunSerializer

    def get_queryset(self):
        return ExperimentRun.objects.order_by("-updated_at")


class ExperimentRunDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = ExperimentRunSerializer
    queryset = ExperimentRun.objects.order_by("-updated_at")
