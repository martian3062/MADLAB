import { HypothesisComposer } from "../components/hypothesis-composer";
import { getDashboardSnapshot } from "../lib/api";
import { evidenceFeed, sourceBoard, watchlist, workspaceNav } from "../lib/workbench";


export const dynamic = "force-dynamic";


function formatStatus(status: string) {
  return status.replaceAll("_", " ");
}


export default async function HomePage() {
  const dashboard = await getDashboardSnapshot();
  const { metrics, recent_experiments, stack_profile, workflow_blueprint, health } = dashboard;

  return (
    <main className="app-shell">
      <header className="topbar">
        <div>
          <p className="topbar-label">MADLAB</p>
          <h1>Research desk</h1>
        </div>
        <div className="topbar-chips">
          <span className={`status-badge ${health === "ok" ? "is-live" : "is-soft"}`}>
            Backend {health}
          </span>
          <span className="status-badge">{stack_profile.reasoning.default_model}</span>
          <span className="status-badge">{workflow_blueprint.entrypoint}</span>
        </div>
      </header>

      <div className="workspace-grid">
        <aside className="left-rail">
          <section className="surface rail-section">
            <div className="section-kicker">Workspace</div>
            <ul className="rail-list">
              {workspaceNav.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </section>

          <section className="surface rail-section">
            <div className="section-kicker">Watchlist</div>
            <ul className="watchlist">
              {watchlist.map((item) => (
                <li key={item.ticker}>
                  <div>
                    <strong>{item.ticker}</strong>
                    <span>{item.note}</span>
                  </div>
                  <em>{item.move}</em>
                </li>
              ))}
            </ul>
          </section>

          <section className="surface rail-section">
            <div className="section-kicker">Source stack</div>
            <ul className="rail-list compact">
              {sourceBoard.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </section>
        </aside>

        <section className="main-stage">
          <section className="surface context-band">
            <div className="context-copy">
              <p className="section-kicker">Live research flow</p>
              <h2>Move from signal idea to postmortem without leaving the desk.</h2>
              <p>
                Firecrawl handles the open web, TinyFish handles navigation when pages get
                slippery, and Groq-hosted models carry the reasoning pass through comparison and
                write-up.
              </p>
              <div className="metric-strip">
                <div>
                  <strong>{metrics.total_experiments}</strong>
                  <span>Total runs</span>
                </div>
                <div>
                  <strong>{metrics.active_runs}</strong>
                  <span>Active now</span>
                </div>
                <div>
                  <strong>{metrics.research_artifacts}</strong>
                  <span>Memory artifacts</span>
                </div>
                <div>
                  <strong>{metrics.completed_runs}</strong>
                  <span>Completed</span>
                </div>
              </div>
            </div>
            <div className="market-frame">
              <img
                alt="Trading floor display wall with live data"
                src="https://images.unsplash.com/photo-1611974789855-9c2a0a7236a3?auto=format&fit=crop&w=1400&q=80"
              />
            </div>
          </section>

          <HypothesisComposer />

          <section className="surface workspace-section">
            <div className="section-heading">
              <h2>Evidence stream</h2>
              <span className="status-badge is-soft">Firecrawl first</span>
            </div>
            <div className="evidence-list">
              {evidenceFeed.map((item) => (
                <article className="evidence-row" key={item.title}>
                  <img alt={item.title} src={item.image} />
                  <div>
                    <span className="inline-tag">{item.tag}</span>
                    <h3>{item.title}</h3>
                    <p>{item.note}</p>
                  </div>
                </article>
              ))}
            </div>
          </section>

          <section className="surface workspace-section">
            <div className="section-heading">
              <h2>Recent experiments</h2>
              <span className="status-badge">{recent_experiments.length} visible</span>
            </div>
            {recent_experiments.length ? (
              <div className="experiment-list">
                {recent_experiments.map((experiment) => (
                  <article className="experiment-row" key={experiment.id}>
                    <div className="experiment-heading">
                      <div>
                        <h3>{experiment.name}</h3>
                        <p>{experiment.hypothesis}</p>
                      </div>
                      <span className={`run-state is-${experiment.status}`}>
                        {experiment.status_label ?? formatStatus(experiment.status)}
                      </span>
                    </div>
                    <div className="experiment-meta">
                      <span>Updated {new Date(experiment.updated_at).toLocaleString()}</span>
                      <span>{Object.keys(experiment.config ?? {}).length} config keys</span>
                    </div>
                  </article>
                ))}
              </div>
            ) : (
              <div className="empty-state">
                <h3>No experiments yet</h3>
                <p>Queue one from the hypothesis desk and it will land here immediately.</p>
              </div>
            )}
          </section>
        </section>

        <aside className="right-rail">
          <section className="surface rail-section">
            <div className="section-heading">
              <h2>Workflow track</h2>
              <span className="status-badge is-soft">LangGraph</span>
            </div>
            <ol className="workflow-list">
              {workflow_blueprint.nodes.map((node, index) => (
                <li key={node}>
                  <strong>{String(index + 1).padStart(2, "0")}</strong>
                  <div>
                    <h3>{formatStatus(node)}</h3>
                    <p>{workflow_blueprint.services[index] ?? "Shared orchestration service"}</p>
                  </div>
                </li>
              ))}
            </ol>
          </section>

          <section className="surface rail-section">
            <div className="section-heading">
              <h2>Model routing</h2>
              <span className="status-badge is-soft">{stack_profile.reasoning.provider}</span>
            </div>
            <dl className="detail-grid">
              <div>
                <dt>Default</dt>
                <dd>{stack_profile.reasoning.default_model}</dd>
              </div>
              <div>
                <dt>Heavy</dt>
                <dd>{stack_profile.reasoning.heavy_model}</dd>
              </div>
              <div>
                <dt>Router</dt>
                <dd>{stack_profile.reasoning.router_model}</dd>
              </div>
              <div>
                <dt>Memory</dt>
                <dd>{stack_profile.memory.provider}</dd>
              </div>
            </dl>
          </section>

          <section className="surface rail-section">
            <div className="section-heading">
              <h2>Execution fabric</h2>
              <span className="status-badge is-soft">Quant stack</span>
            </div>
            <ul className="rail-list compact">
              {stack_profile.quant.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
            <div className="divider" />
            <ul className="rail-list compact">
              <li>{stack_profile.web_ingestion.public_web}</li>
              <li>{stack_profile.web_ingestion.interactive_web}</li>
              {stack_profile.platform.map((item) => (
                <li key={item}>{item}</li>
              ))}
            </ul>
          </section>
        </aside>
      </div>
    </main>
  );
}
