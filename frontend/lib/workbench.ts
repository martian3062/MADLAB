export type ExperimentRun = {
  id: number;
  name: string;
  hypothesis: string;
  status: string;
  status_label: string;
  config: Record<string, unknown>;
  summary: string;
  created_at: string;
  updated_at: string;
};

export type DashboardSnapshot = {
  health: string;
  metrics: {
    total_experiments: number;
    active_runs: number;
    research_artifacts: number;
    completed_runs: number;
  };
  stack_profile: {
    project: string;
    reasoning: {
      provider: string;
      default_model: string;
      heavy_model: string;
      router_model: string;
    };
    web_ingestion: {
      public_web: string;
      interactive_web: string;
    };
    memory: {
      provider: string;
    };
    quant: string[];
    platform: string[];
  };
  workflow_blueprint: {
    entrypoint: string;
    nodes: string[];
    services: string[];
  };
  recent_experiments: ExperimentRun[];
};

export const starterPrompts = [
  "Estimate whether post-earnings drifts decay faster for crowded low-vol baskets.",
  "Compare dividend initiators versus buyback accelerators after soft macro prints.",
  "Test whether capex restraint predicts faster recovery after guidance resets.",
];

export const workspaceNav = [
  "Research Queue",
  "Evidence Browser",
  "Factor Lab",
  "Backtest Runs",
  "Postmortems",
];

export const watchlist = [
  { ticker: "NVDA", move: "+2.8%", note: "AI capex read-through" },
  { ticker: "MSFT", move: "+1.1%", note: "Cloud guidance steady" },
  { ticker: "JPM", move: "-0.6%", note: "Net interest margin watch" },
  { ticker: "TSM", move: "+3.4%", note: "Foundry pricing leverage" },
];

export const sourceBoard = [
  "Investor relations",
  "Earnings transcripts",
  "Macro calendars",
  "News wires",
  "Internal postmortems",
];

export const evidenceFeed = [
  {
    title: "Semiconductor demand outlook",
    note: "IR deck and supplier checks aligned on accelerated order visibility.",
    tag: "IR capture",
    image:
      "https://images.unsplash.com/photo-1516321318423-f06f85e504b3?auto=format&fit=crop&w=900&q=80",
  },
  {
    title: "Guidance reset watch",
    note: "Management language softened on margin durability while volumes held firm.",
    tag: "Earnings call",
    image:
      "https://images.unsplash.com/photo-1520607162513-77705c0f0d4a?auto=format&fit=crop&w=900&q=80",
  },
  {
    title: "Event-driven risk map",
    note: "Macro releases line up with crowded rebalance windows next week.",
    tag: "Macro tape",
    image:
      "https://images.unsplash.com/photo-1518186233392-c232efbf2373?auto=format&fit=crop&w=900&q=80",
  },
];

export const fallbackDashboard: DashboardSnapshot = {
  health: "offline",
  metrics: {
    total_experiments: 0,
    active_runs: 0,
    research_artifacts: 0,
    completed_runs: 0,
  },
  stack_profile: {
    project: "MADLAB",
    reasoning: {
      provider: "Groq",
      default_model: "llama-3.3-70b-versatile",
      heavy_model: "openai/gpt-oss-120b",
      router_model: "llama-3.1-8b-instant",
    },
    web_ingestion: {
      public_web: "Firecrawl",
      interactive_web: "TinyFish",
    },
    memory: {
      provider: "ChromaDB",
    },
    quant: ["Polars", "DuckDB", "vectorbt"],
    platform: ["Django", "Django REST Framework", "Next.js"],
  },
  workflow_blueprint: {
    entrypoint: "parse_hypothesis",
    nodes: ["parse_hypothesis", "plan_sources", "outline_experiment"],
    services: [
      "Groq reasoning",
      "Firecrawl ingestion",
      "TinyFish browser fallback",
      "Chroma memory",
      "Polars/DuckDB/vectorbt quant stack",
    ],
  },
  recent_experiments: [],
};
