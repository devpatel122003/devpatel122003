# Dev Patel

I'm an MS Computer Science student at Northeastern University (graduating May 2027) and an Applied AI/ML Engineer Intern at Julia AI, where I build LLM agent workflows. I work on backend systems and applied AI, and I'm looking for full-time software engineering, backend or applied AI/ML roles starting June 2027.

[Portfolio](https://www.devpatel122003.com) · [LinkedIn](https://www.linkedin.com/in/devpatel122003) · [Contact](https://www.devpatel122003.com/#contact) · [Resume (PDF)](https://www.devpatel122003.com/Dev_Patel_Resume.pdf)

The projects below are personal projects, not employer work. Each one starts from a question I could measure, and the repo includes the raw results, the scripts that produce them, and what the project doesn't do.

## Storage and backend

**[FlashKV](https://github.com/devpatel122003/flashkv)** · C++20<br>
A key-value server with a write-ahead log, group commit, crash recovery and basic Redis protocol support. My first benchmark said 16 shards were slower than 1. In memory mode the Python benchmark client was the bottleneck; in durable mode it was a lock convoy on the single log lock. Group commit and releasing locks before the fsync took pipelined durable writes from 82.4k to 497k ops/s on one 4-CPU VM.
[Findings](https://github.com/devpatel122003/flashkv/blob/main/docs/FINDINGS.md) · [Durability design](https://github.com/devpatel122003/flashkv/blob/main/docs/DURABILITY.md) · [Benchmarks](https://github.com/devpatel122003/flashkv/blob/main/BENCHMARKS.md)

**[RelayQ](https://github.com/devpatel122003/relayq)** · Go, PostgreSQL<br>
A background job queue that keeps all of its state in PostgreSQL and recovers jobs from crashed workers. The interesting case is a worker that comes back after its job was reassigned: every write checks the lease token, so the late completion is rejected and logged instead of overwriting the new attempt. Side effects are deduplicated with an idempotency receipt, because a job can still run twice.
[How leases work](https://github.com/devpatel122003/relayq/blob/main/docs/semantics.md) · [Failure tests](https://github.com/devpatel122003/relayq/blob/main/docs/testing.md) · [Benchmarks](https://github.com/devpatel122003/relayq/blob/main/BENCHMARKS.md)

## Search and agents

**[RecallDB](https://github.com/devpatel122003/recalldb)** · Python, FastAPI, PostgreSQL + pgvector<br>
Search across versions of the same documentation that answers only with exact quotes cited to a line range in a stored release, and says "insufficient evidence" otherwise. A rule for questions that fall between releases cut wrongly answered unanswerable questions from 9 of 10 to 4 of 10. I also found PostgreSQL's reused plan for prepared statements skipping the full-text index; turning plan reuse off took NFCorpus text search from 600 ms to 2.4 ms at the median.
[Evaluation](https://github.com/devpatel122003/recalldb/blob/main/docs/RESULTS.md) · [Architecture](https://github.com/devpatel122003/recalldb/blob/main/docs/ARCHITECTURE.md)

**[AgentForge](https://github.com/devpatel122003/agentforge)** · TypeScript, Playwright<br>
Replays recorded browser tasks after a page changes. It finds renamed or moved controls with explainable rules, asks a model only when the rules can't decide, and pauses when two controls match (two invoice rows for the same customer) instead of guessing. On the simulator, rules alone completed 640 of 800 changed-page cases versus 372 for exact replay, with 0 unsafe actions.
[Try the demo](https://github.com/devpatel122003/agentforge/blob/main/docs/USAGE.md) · [Results](https://github.com/devpatel122003/agentforge/blob/main/docs/RESULTS.md) · [Design](https://github.com/devpatel122003/agentforge/blob/main/docs/DESIGN.md)

## Algorithms and vision

**[RouteX](https://github.com/devpatel122003/routex)** · Python, Flask<br>
A flight-route search lab that replays greedy, Dijkstra, A* and ALT step by step and checks every answer against networkx. On a 5,000-airport synthetic graph, Dijkstra expanded 2,480.0 airports on average, A* 491.6 and ALT 239.1 for identical routes, while greedy reached only 906 of 994 connected pairs.
[Benchmarks](https://github.com/devpatel122003/routex/blob/main/BENCHMARKS.md)

**[VisionEdge](https://github.com/devpatel122003/vision-edge)** · Python, PyTorch, OpenCV<br>
A CPU benchmark of eight visual anomaly detectors on public (VisA) and synthetic data. Shifting a part 4 pixels left PatchCore's ranking almost perfect but made it reject every good part at its frozen threshold; recalibrating only the threshold on 40 shifted images brought false rejections to 2.5%.
[Benchmarks](https://github.com/devpatel122003/vision-edge/blob/main/BENCHMARKS.md) · [How it works](https://github.com/devpatel122003/vision-edge/blob/main/docs/HOW_IT_WORKS.md)

Older and team projects, including FlightRoute (the basis of my IJIMS paper) and the HackPrinceton project SentiMind, are on my [portfolio](https://www.devpatel122003.com/#projects).
