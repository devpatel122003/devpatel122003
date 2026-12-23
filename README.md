<div align="center">

<a href="https://www.devpatel122003.com"><img src="./assets/hero.svg" width="100%" alt="DEV-OS desktop: Dev Patel, software and applied AI engineer. MS CS at Northeastern, graduating May 2027. Open to full-time roles from June 2027, Boston, MA, open to relocating." /></a>

**[portfolio](https://www.devpatel122003.com)** &nbsp;·&nbsp; **[resume (pdf)](https://www.devpatel122003.com/Dev_Patel_Resume.pdf)** &nbsp;·&nbsp; **[linkedin](https://www.linkedin.com/in/devpatel122003)** &nbsp;·&nbsp; **[contact](https://www.devpatel122003.com/#contact)**

</div>

<br/>

<img src="./assets/bar-about.svg" width="100%" alt="C:\DEV\ABOUT" />

I'm Dev, an MS Computer Science student at Northeastern University, graduating in May 2027. I work on backend systems and applied AI, and I like projects where I can measure whether an idea actually worked.

Most recently I was an Applied AI/ML Engineer Intern at Julia AI, building LLM agent workflows that automate decisions people were making by hand. I'm looking for full-time software engineering, backend or applied AI/ML roles starting June 2027.

<br/>

<img src="./assets/bar-projects.svg" width="100%" alt="C:\DEV\PROJECTS" />

Personal projects, not employer work. Each repo includes the raw results, the scripts that produce them, and what the project doesn't do. Click a card to open the repo.

<p>
<a href="https://github.com/devpatel122003/flashkv"><picture><source media="(max-width: 600px)" srcset="./assets/card-flashkv-mobile.svg" /><img src="./assets/card-flashkv.svg" width="49%" alt="FlashKV: key-value server in C++20 with a write-ahead log, group commit and crash recovery. 82.4k to 497k durable ops/s." /></picture></a>
<a href="https://github.com/devpatel122003/relayq"><picture><source media="(max-width: 600px)" srcset="./assets/card-relayq-mobile.svg" /><img src="./assets/card-relayq.svg" width="49%" alt="RelayQ: job queue in Go that keeps its state in PostgreSQL and recovers jobs from crashed workers. 4,318 to 7,354 jobs/s at 32 workers." /></picture></a>
<a href="https://github.com/devpatel122003/recalldb"><picture><source media="(max-width: 600px)" srcset="./assets/card-recalldb-mobile.svg" /><img src="./assets/card-recalldb.svg" width="49%" alt="RecallDB: search across documentation versions that answers only with quotes cited to a line range. Text search 600 ms to 2.4 ms median." /></picture></a>
<a href="https://github.com/devpatel122003/agentforge"><picture><source media="(max-width: 600px)" srcset="./assets/card-agentforge-mobile.svg" /><img src="./assets/card-agentforge.svg" width="49%" alt="AgentForge: replays recorded browser tasks after a page changes. 640 of 800 changed pages completed, 0 unsafe actions." /></picture></a>
<a href="https://github.com/devpatel122003/routex"><picture><source media="(max-width: 600px)" srcset="./assets/card-routex-mobile.svg" /><img src="./assets/card-routex.svg" width="49%" alt="RouteX: flight-route search lab with every answer checked against networkx. A* expanded 491.6 airports versus 2,480.0 for Dijkstra." /></picture></a>
<a href="https://github.com/devpatel122003/vision-edge"><picture><source media="(max-width: 600px)" srcset="./assets/card-visionedge-mobile.svg" /><img src="./assets/card-visionedge.svg" width="49%" alt="VisionEdge: CPU benchmark of eight visual anomaly detectors. False rejections 100% to 2.5% after recalibrating the threshold." /></picture></a>
</p>

<details>
<summary><b>flashkv.txt</b> · why it exists and what I found</summary>
<br/>

A key-value server with a write-ahead log, group commit, crash recovery and basic Redis protocol support. My first benchmark said 16 shards were slower than 1. In memory mode the Python benchmark client was the bottleneck; in durable mode it was a lock convoy on the single log lock. Group commit and releasing locks before the fsync took pipelined durable writes from 82.4k to 497k ops/s on one 4-CPU VM.

[Findings](https://github.com/devpatel122003/flashkv/blob/main/docs/FINDINGS.md) · [Durability design](https://github.com/devpatel122003/flashkv/blob/main/docs/DURABILITY.md) · [Benchmarks](https://github.com/devpatel122003/flashkv/blob/main/BENCHMARKS.md)
</details>

<details>
<summary><b>relayq.txt</b> · leases, stale workers and duplicate side effects</summary>
<br/>

A background job queue that keeps all of its state in PostgreSQL and recovers jobs from crashed workers. The interesting case is a worker that comes back after its job was reassigned: every write checks the lease token, so the late completion is rejected and logged instead of overwriting the new attempt. Side effects are deduplicated with an idempotency receipt, because a job can still run twice.

[How leases work](https://github.com/devpatel122003/relayq/blob/main/docs/semantics.md) · [Failure tests](https://github.com/devpatel122003/relayq/blob/main/docs/testing.md) · [Benchmarks](https://github.com/devpatel122003/relayq/blob/main/BENCHMARKS.md)
</details>

<details>
<summary><b>recalldb.txt</b> · cited answers, or "insufficient evidence"</summary>
<br/>

Search across versions of the same documentation that answers only with exact quotes cited to a line range in a stored release, and says "insufficient evidence" otherwise. A rule for questions that fall between releases cut wrongly answered unanswerable questions from 9 of 10 to 4 of 10. I also found PostgreSQL's reused plan for prepared statements skipping the full-text index; turning plan reuse off took NFCorpus text search from 600 ms to 2.4 ms at the median.

[Evaluation](https://github.com/devpatel122003/recalldb/blob/main/docs/RESULTS.md) · [Architecture](https://github.com/devpatel122003/recalldb/blob/main/docs/ARCHITECTURE.md)
</details>

<details>
<summary><b>agentforge.txt</b> · replay that survives a redesign without guessing</summary>
<br/>

Replays recorded browser tasks after a page changes. It finds renamed or moved controls with explainable rules, asks a model only when the rules can't decide, and pauses when two controls match (two invoice rows for the same customer) instead of guessing. On the simulator, rules alone completed 640 of 800 changed-page cases versus 372 for exact replay, with 0 unsafe actions.

[Try the demo](https://github.com/devpatel122003/agentforge/blob/main/docs/USAGE.md) · [Results](https://github.com/devpatel122003/agentforge/blob/main/docs/RESULTS.md) · [Design](https://github.com/devpatel122003/agentforge/blob/main/docs/DESIGN.md)
</details>

<details>
<summary><b>routex.txt</b> · how much of the graph each search explores</summary>
<br/>

A flight-route search lab that replays greedy, Dijkstra, A* and ALT step by step and checks every answer against networkx. On a 5,000-airport synthetic graph, Dijkstra expanded 2,480.0 airports on average, A* 491.6 and ALT 239.1 for identical routes, while greedy reached only 906 of 994 connected pairs.

[Benchmarks](https://github.com/devpatel122003/routex/blob/main/BENCHMARKS.md)
</details>

<details>
<summary><b>visionedge.txt</b> · when a 4-pixel shift breaks a good detector</summary>
<br/>

A CPU benchmark of eight visual anomaly detectors on public (VisA) and synthetic data. Shifting a part 4 pixels left PatchCore's ranking almost perfect but made it reject every good part at its frozen threshold; recalibrating only the threshold on 40 shifted images brought false rejections to 2.5%.

[Benchmarks](https://github.com/devpatel122003/vision-edge/blob/main/BENCHMARKS.md) · [How it works](https://github.com/devpatel122003/vision-edge/blob/main/docs/HOW_IT_WORKS.md)
</details>

Older and team projects, including FlightRoute (the basis of my IJIMS paper) and the HackPrinceton project SentiMind, are on my [portfolio](https://www.devpatel122003.com/#projects).

<br/>

<img src="./assets/terminal.svg" width="100%" alt="How I work: 1. start from a question I can measure. 2. build the smallest thing that answers it. 3. commit the raw results and the script that produced them. 4. write down what it doesn't do." />

<br/><br/>

<img src="./assets/bar-experience.svg" width="100%" alt="C:\DEV\EXPERIENCE" />

**Applied AI/ML Engineer Intern** · Julia AI · Cambridge, MA · Sep – Dec 2026<br/>
LLM agent workflows on LangChain and FastAPI that automate decisions people made by hand. The request-routing workflow went live.

**Computer Vision and ML Engineer Intern** · SPAN Inspection Systems · Gandhinagar, India · Jan – May 2025<br/>
Trained the defect detector for pharmaceutical lines, and taught it to stop mistaking glare on foil packs for damage.

**Full-Stack Software Engineer Intern** · Octopus Technologies · Remote · May – Jul 2024<br/>
Split a portal's single JavaScript bundle into route-level chunks, and sped up its slowest APIs with indexes and a Redis cache.

**Backend and Quantitative Systems Engineer Intern** · WealthAffinity Softech · Ahmedabad, India · May – Nov 2023<br/>
Built the lock-free queues and async I/O for a C++ order-matching core redesign, and served a risk model that checks orders before they execute.

Three papers: ICDAM 2025 (Springer), IJIMS (Inderscience) and INDIACom 2024 (IEEE). Full details are in my [resume](https://www.devpatel122003.com/Dev_Patel_Resume.pdf).

<br/>

<img src="./assets/skills.svg" width="100%" alt="Skills. Languages: Python, C++, TypeScript, Go, SQL, JavaScript, Bash. Backend: FastAPI, Node.js, PostgreSQL, pgvector, Redis, MongoDB, REST. Applied AI: LangChain, LLM agents, PyTorch, TensorRT, ONNX Runtime, OpenCV, XGBoost. Infra and testing: AWS (S3, ECS), Docker, GitHub Actions, Linux, Playwright, Valgrind. Frontend: React, Next.js." />

<br/><br/>

<img src="./assets/bar-contact.svg" width="100%" alt="C:\DEV\CONTACT" />

I'm open to full-time roles from June 2027, in Boston or elsewhere. The easiest ways to reach me are the [contact form on my portfolio](https://www.devpatel122003.com/#contact) or [LinkedIn](https://www.linkedin.com/in/devpatel122003).

<br/>

<a href="https://www.devpatel122003.com"><img src="./assets/footer.svg" width="100%" alt="DEV-OS. Thanks for stopping by. The full desktop lives at devpatel122003.com." /></a>

<!-- The images in ./assets are generated by tools/make_svgs.py from the portfolio's colors, fonts and pixel icons. Edit that script, not the SVGs. -->
