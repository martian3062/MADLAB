from apps.experiments.models import ExperimentRun
from rest_framework.test import APITestCase


class ApiSmokeTests(APITestCase):
    def test_health_check(self):
        response = self.client.get("/api/health/")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}

    def test_stack_profile(self):
        response = self.client.get("/api/stack/profile/")
        assert response.status_code == 200
        body = response.json()
        assert body["reasoning"]["provider"] == "Groq"
        assert "vectorbt" in body["quant"]

    def test_create_experiment(self):
        response = self.client.post(
            "/api/experiments/",
            {
                "name": "Mean reversion around earnings drift",
                "hypothesis": "Post-earnings reversals cluster after guidance downgrades.",
                "status": "queued",
                "config": {"universe": "large_cap"},
            },
            format="json",
        )
        assert response.status_code == 201
        assert ExperimentRun.objects.count() == 1

    def test_dashboard_includes_recent_experiments(self):
        ExperimentRun.objects.create(
            name="Quality squeeze basket",
            hypothesis="High ROIC names recover faster after macro shocks.",
            status=ExperimentRun.Status.RUNNING,
        )
        response = self.client.get("/api/dashboard/")
        assert response.status_code == 200
        body = response.json()
        assert body["metrics"]["total_experiments"] == 1
        assert body["recent_experiments"][0]["name"] == "Quality squeeze basket"
