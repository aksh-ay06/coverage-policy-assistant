"""HTTP API and a one-page demo: `uvicorn coverage_assistant.api:app`.

    GET  /         a small page to ask questions and see the cited answer
    GET  /health   corpus size and retriever
    POST /search   {"question": ..., "k": 5}  -> ranked chunks (no API cost)
    POST /ask      {"question": ..., "k": 5}  -> answer, conditions, citations (calls Claude)

Same pipeline as `coverage ask`: retriever (RETRIEVER env, default hybrid) -> context with rules
expansion -> answer_question (structured output, citation check, retry/downgrade). The index is
built once at startup. This is a demo for one user on localhost: no auth, no rate limits.
"""

from __future__ import annotations

import os
from contextlib import asynccontextmanager
from pathlib import Path

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

from .context import build_context, rules_index

ROOT = Path(__file__).resolve().parents[2]
CHUNKS = Path(os.environ.get("CHUNKS_PATH", ROOT / "data" / "processed" / "chunks.jsonl"))


class Query(BaseModel):
    question: str = Field(min_length=3, max_length=500)
    k: int = Field(default=5, ge=1, le=10)


class SearchHit(BaseModel):
    chunk_id: str
    ncd_id: str
    title: str
    section: str
    score: float
    text: str


class CitationOut(BaseModel):
    chunk_id: str
    ncd_id: str | None
    title: str | None
    quote: str


class AskResponse(BaseModel):
    supported: bool
    answer: str
    conditions: list[str]
    citations: list[CitationOut]
    context_chunk_ids: list[str]
    model: str
    attempts: int
    latency_ms: int
    cost_usd: float
    request_id: str


def create_app(retriever=None, chunks=None, answer_fn=None) -> FastAPI:
    """Build the app. Tests pass a retriever, chunks and a fake answer_fn; the server builds its own at startup."""
    state: dict = {}

    @asynccontextmanager
    async def lifespan(_app: FastAPI):
        nonlocal retriever, chunks, answer_fn
        if chunks is None:
            from .chunking import read_chunks

            if not CHUNKS.exists():
                raise RuntimeError(f"{CHUNKS} not found: run `coverage ingest` and `coverage chunk` first")
            chunks = read_chunks(CHUNKS)
        if retriever is None:
            from .retrieval import build_retriever

            state["retriever_name"] = os.environ.get("RETRIEVER", "hybrid")
            retriever = build_retriever(state["retriever_name"], chunks, cache_dir=CHUNKS.parent)
        if answer_fn is None:
            from .answer import answer_question

            answer_fn = answer_question
        state.update(retriever=retriever, chunks=chunks, rules=rules_index(chunks), answer_fn=answer_fn)
        yield

    app = FastAPI(title="Coverage Policy Assistant", lifespan=lifespan,
                  description="Cited answers about Medicare national coverage (NCDs). A reviewer aid, not a coverage decision.")

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok", "chunks": len(state["chunks"]), "retriever": state.get("retriever_name", "custom")}

    @app.post("/search", response_model=list[SearchHit])
    def search(q: Query) -> list[SearchHit]:
        hits = state["retriever"].search(q.question, q.k)
        return [SearchHit(chunk_id=h.chunk.chunk_id, ncd_id=h.chunk.ncd_id, title=h.chunk.title,
                          section=h.chunk.section, score=round(h.score, 4), text=h.chunk.text) for h in hits]

    @app.post("/ask", response_model=AskResponse)
    def ask(q: Query) -> AskResponse:
        hits = build_context(state["retriever"], q.question, q.k, "rules", state["rules"])
        try:
            r = state["answer_fn"](q.question, hits)
        except Exception as e:  # credentials missing, API down: say so instead of a bare 500
            name = type(e).__name__
            if "Authentication" in name or "api_key" in str(e).lower() or "credentials" in str(e).lower():
                raise HTTPException(503, "No Anthropic credentials: set ANTHROPIC_API_KEY (or run `ant auth login`).") from e
            raise HTTPException(502, f"Answering failed: {name}") from e
        by_id = {h.chunk.chunk_id: h.chunk for h in hits}
        cites = [CitationOut(chunk_id=c.chunk_id, quote=c.quote,
                             ncd_id=by_id[c.chunk_id].ncd_id if c.chunk_id in by_id else None,
                             title=by_id[c.chunk_id].title if c.chunk_id in by_id else None)
                 for c in r.answer.citations]
        return AskResponse(supported=r.answer.supported, answer=r.answer.answer, conditions=r.answer.conditions,
                           citations=cites, context_chunk_ids=[h.chunk.chunk_id for h in hits],
                           model=r.served_by or r.model, attempts=r.attempts, latency_ms=r.latency_ms,
                           cost_usd=r.cost_usd, request_id=r.request_id)

    @app.get("/", response_class=HTMLResponse)
    def page() -> str:
        return PAGE

    return app


PAGE = """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Coverage Policy Assistant</title>
<style>
  body { font: 16px/1.5 system-ui, sans-serif; max-width: 760px; margin: 2rem auto; padding: 0 1rem; color: #1a1a1a; }
  h1 { font-size: 1.4rem; margin-bottom: .25rem; } .sub { color: #555; margin-top: 0; }
  form { display: flex; gap: .5rem; margin: 1.5rem 0; }
  input { flex: 1; padding: .6rem .8rem; font: inherit; border: 1px solid #bbb; border-radius: 6px; }
  button { padding: .6rem 1rem; font: inherit; border: 0; border-radius: 6px; background: #1f4e79; color: #fff; cursor: pointer; }
  button:disabled { opacity: .6; cursor: wait; }
  .verdict { font-weight: 600; } .yes { color: #1b6e2d; } .no { color: #8a4b00; }
  blockquote { margin: .5rem 0; padding: .4rem .8rem; border-left: 3px solid #1f4e79; background: #f3f6fa; }
  .meta, .src { color: #666; font-size: .85rem; } .err { color: #a40000; }
  .examples button { background: #e8eef5; color: #1f4e79; margin: 0 .3rem .3rem 0; font-size: .85rem; padding: .3rem .6rem; }
</style></head>
<body>
<h1>Coverage Policy Assistant</h1>
<p class="sub">Cited answers from Medicare National Coverage Determinations. A draft for a reviewer, not a coverage decision.</p>
<form id="f"><input id="q" placeholder="Will Medicare pay for a breathing machine for sleep apnea?" required minlength="3" maxlength="500">
<button id="b">Ask</button></form>
<div class="examples">Try:
  <button type="button">How many acupuncture visits for chronic low back pain?</button>
  <button type="button">Will Medicare pay for my hearing aids?</button>
  <button type="button">I get up several times a night to urinate. Will Medicare cover a PSA test?</button>
</div>
<div id="out"></div>
<script>
const f = document.getElementById('f'), q = document.getElementById('q'), b = document.getElementById('b'), out = document.getElementById('out');
const esc = s => String(s).replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
document.querySelectorAll('.examples button').forEach(x => x.onclick = () => { q.value = x.textContent; f.requestSubmit(); });
f.onsubmit = async e => {
  e.preventDefault(); b.disabled = true; out.innerHTML = '<p class="meta">Retrieving policy text and drafting an answer...</p>';
  try {
    const r = await fetch('/ask', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({question: q.value})});
    const d = await r.json();
    if (!r.ok) throw new Error(d.detail || r.statusText);
    let h = `<p class="verdict ${d.supported ? 'yes' : 'no'}">${d.supported ? 'Answered from policy' : 'Not answered by national policy'}</p><p>${esc(d.answer)}</p>`;
    if (d.conditions.length) h += '<ul>' + d.conditions.map(c => `<li>${esc(c)}</li>`).join('') + '</ul>';
    for (const c of d.citations) h += `<blockquote>${esc(c.quote)}<div class="src">NCD ${esc(c.ncd_id)}: ${esc(c.title)} (${esc(c.chunk_id)})</div></blockquote>`;
    h += `<p class="meta">${esc(d.model)} · ${(d.latency_ms/1000).toFixed(1)} s · $${d.cost_usd.toFixed(3)} · request ${esc(d.request_id)}</p>`;
    out.innerHTML = h;
  } catch (err) { out.innerHTML = `<p class="err">${esc(err.message)}</p>`; }
  b.disabled = false;
};
</script>
</body></html>
"""

app = create_app()
