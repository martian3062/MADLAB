from typing import TypedDict

from langgraph.graph import END, START, StateGraph


class ResearchState(TypedDict, total=False):
    hypothesis: str
    parsed_hypothesis: dict
    source_plan: list[str]
    experiment_outline: dict


def parse_hypothesis(state: ResearchState) -> ResearchState:
    hypothesis = state["hypothesis"]
    return {
        "parsed_hypothesis": {
            "statement": hypothesis,
            "tasks": [
                "collect public evidence",
                "rank candidate factors",
                "design backtest slices",
            ],
        }
    }


def plan_sources(state: ResearchState) -> ResearchState:
    statement = state["parsed_hypothesis"]["statement"]
    return {
        "source_plan": [
            f"Firecrawl public research sweep for: {statement}",
            "TinyFish fallback for gated or dynamic pages",
            "Chroma save for reusable evidence chunks",
        ]
    }


def outline_experiment(state: ResearchState) -> ResearchState:
    return {
        "experiment_outline": {
            "reasoning_model": "llama-3.3-70b-versatile",
            "data_plane": ["Polars", "DuckDB"],
            "backtest_engine": "vectorbt",
            "steps": [
                "ingest evidence",
                "derive factors",
                "assemble panel",
                "run parameter sweep",
                "write postmortem",
            ],
        }
    }


def build_research_graph():
    graph = StateGraph(ResearchState)
    graph.add_node("parse_hypothesis", parse_hypothesis)
    graph.add_node("plan_sources", plan_sources)
    graph.add_node("outline_experiment", outline_experiment)
    graph.add_edge(START, "parse_hypothesis")
    graph.add_edge("parse_hypothesis", "plan_sources")
    graph.add_edge("plan_sources", "outline_experiment")
    graph.add_edge("outline_experiment", END)
    return graph.compile()


def get_research_blueprint() -> dict:
    return {
        "entrypoint": "parse_hypothesis",
        "nodes": [
            "parse_hypothesis",
            "plan_sources",
            "outline_experiment",
        ],
        "services": [
            "Groq reasoning",
            "Firecrawl ingestion",
            "TinyFish browser fallback",
            "Chroma memory",
            "Polars/DuckDB/vectorbt quant stack",
        ],
    }

