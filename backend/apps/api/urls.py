from django.urls import path

from apps.api.views import (
    DashboardView,
    ExperimentRunDetailView,
    ExperimentRunListCreateView,
    HealthCheckView,
    StackProfileView,
    WorkflowBlueprintView,
)


urlpatterns = [
    path("health/", HealthCheckView.as_view(), name="health-check"),
    path("dashboard/", DashboardView.as_view(), name="dashboard"),
    path("stack/profile/", StackProfileView.as_view(), name="stack-profile"),
    path("experiments/", ExperimentRunListCreateView.as_view(), name="experiment-list"),
    path(
        "experiments/<int:pk>/",
        ExperimentRunDetailView.as_view(),
        name="experiment-detail",
    ),
    path(
        "workflows/research-blueprint/",
        WorkflowBlueprintView.as_view(),
        name="research-blueprint",
    ),
]
