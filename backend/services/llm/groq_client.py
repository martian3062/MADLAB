from dataclasses import dataclass
import os

from openai import OpenAI


@dataclass(frozen=True)
class GroqModelPolicy:
    default_model: str
    heavy_model: str
    router_model: str


def get_model_policy() -> GroqModelPolicy:
    return GroqModelPolicy(
        default_model=os.getenv("GROQ_MODEL_DEFAULT", "llama-3.3-70b-versatile"),
        heavy_model=os.getenv("GROQ_MODEL_HEAVY", "openai/gpt-oss-120b"),
        router_model=os.getenv("GROQ_MODEL_ROUTER", "llama-3.1-8b-instant"),
    )


def build_groq_client() -> OpenAI:
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("Missing GROQ_API_KEY environment variable.")
    return OpenAI(
        api_key=api_key,
        base_url="https://api.groq.com/openai/v1",
    )


def choose_model(workload: str = "default") -> str:
    policy = get_model_policy()
    if workload == "heavy":
        return policy.heavy_model
    if workload == "router":
        return policy.router_model
    return policy.default_model

