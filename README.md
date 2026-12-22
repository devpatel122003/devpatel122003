# Dev Patel

**Backend systems and applied AI** · [Portfolio](https://portfolio-seven-virid-97.vercel.app) · [LinkedIn](https://www.linkedin.com/in/devpatel122003)

I build software around questions I can test. What survives a power loss? Can a worker retry a job without repeating a payment? When should a search system decline to answer?

## Storage and reliability

**[FlashKV](https://github.com/devpatel122003/flashkv)** · C++20<br>
A key-value server with a write-ahead log, group commit and a Redis-compatible protocol. One benchmark investigates why 16 shards appeared slower than one. [Read the findings](https://github.com/devpatel122003/flashkv/blob/main/docs/FINDINGS.md).

**[RelayQ](https://github.com/devpatel122003/relayq)** · Go, PostgreSQL<br>
A background job queue that recovers work after a worker disappears. The interesting case is when the original worker returns after another worker has claimed the job. [See how leases work](https://github.com/devpatel122003/relayq/blob/main/docs/semantics.md).

## Search and automation

**[RecallDB](https://github.com/devpatel122003/recalldb)** · Python, FastAPI, pgvector<br>
Search across versions of technical documentation. Answers quote source lines so readers can check which release a claim applies to. [Explore the evaluation](https://github.com/devpatel122003/recalldb/blob/main/docs/RESULTS.md).

**[AgentForge](https://github.com/devpatel122003/agentforge)** · TypeScript, Playwright<br>
Replay a browser task after the interface changes. In the invoice demo, a renamed control can be recovered, while two matching invoice rows should make the run pause. [Try the demo](https://github.com/devpatel122003/agentforge/blob/main/docs/USAGE.md).

## Visual experiments

| Project | Question |
| --- | --- |
| [RouteX](https://github.com/devpatel122003/routex) · Python, Flask | How much of an airport graph do Dijkstra, A* and ALT explore to reach the same destination? |
| [VisionEdge](https://github.com/devpatel122003/vision-edge) · Computer vision | Why does a small camera shift cause an anomaly detector to reject good parts? |
