"use client";

import { useRouter } from "next/navigation";
import { FormEvent, useState, useTransition } from "react";

import { API_BASE_URL } from "../lib/api";
import { starterPrompts } from "../lib/workbench";


export function HypothesisComposer() {
  const router = useRouter();
  const [name, setName] = useState("");
  const [hypothesis, setHypothesis] = useState("");
  const [message, setMessage] = useState("Queue a run and it will appear in the live experiment feed.");
  const [isPending, startTransition] = useTransition();

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();

    if (!name.trim() || !hypothesis.trim()) {
      setMessage("Give the run a name and a hypothesis first.");
      return;
    }

    const response = await fetch(`${API_BASE_URL}/experiments/`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        name,
        hypothesis,
        status: "queued",
        config: {
          source_mode: "firecrawl_first",
          reasoning_model: "llama-3.3-70b-versatile",
        },
      }),
    });

    if (!response.ok) {
      setMessage("The run could not be queued just yet. Check the backend and try again.");
      return;
    }

    setName("");
    setHypothesis("");
    setMessage("Queued. The desk will refresh with the new run.");
    startTransition(() => {
      router.refresh();
    });
  }

  function applyPrompt(prompt: string) {
    setHypothesis(prompt);
    if (!name.trim()) {
      setName(prompt.split(" ").slice(0, 5).join(" "));
    }
  }

  return (
    <section className="surface composer-surface">
      <div className="section-kicker">Hypothesis Desk</div>
      <div className="section-heading">
        <h2>Queue a fresh experiment</h2>
        <span className="status-badge">{isPending ? "Refreshing" : "Live sync"}</span>
      </div>
      <form className="composer-form" onSubmit={handleSubmit}>
        <label className="field">
          <span>Run name</span>
          <input
            value={name}
            onChange={(event) => setName(event.target.value)}
            placeholder="Quality rebound after guidance reset"
          />
        </label>
        <label className="field">
          <span>Hypothesis</span>
          <textarea
            value={hypothesis}
            onChange={(event) => setHypothesis(event.target.value)}
            placeholder="Describe the signal, the regime, and the evidence you want the system to test."
            rows={5}
          />
        </label>
        <div className="prompt-strip" aria-label="Starter prompts">
          {starterPrompts.map((prompt) => (
            <button
              className="prompt-chip"
              key={prompt}
              onClick={() => applyPrompt(prompt)}
              type="button"
            >
              {prompt}
            </button>
          ))}
        </div>
        <div className="composer-actions">
          <p>{message}</p>
          <button className="primary-action" disabled={isPending} type="submit">
            {isPending ? "Refreshing desk" : "Queue experiment"}
          </button>
        </div>
      </form>
    </section>
  );
}
