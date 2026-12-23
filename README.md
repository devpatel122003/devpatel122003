<div align="center">

<a href="https://www.devpatel122003.com"><img src="./assets/hero.svg" width="100%" alt="DEV-OS desktop: Dev Patel, software and applied AI engineer. MS CS at Northeastern, graduating May 2027. Open to full-time roles from June 2027, Boston, MA, open to relocating." /></a>

**[portfolio](https://www.devpatel122003.com)** &nbsp;·&nbsp; **[resume (pdf)](https://www.devpatel122003.com/Dev_Patel_Resume.pdf)** &nbsp;·&nbsp; **[linkedin](https://www.linkedin.com/in/devpatel122003)** &nbsp;·&nbsp; **[contact](https://www.devpatel122003.com/#contact)**

</div>

<div align="center">

<sub><a href="#about">about</a> · <a href="#projects">projects</a> · <a href="#experience">experience</a> · <a href="#education">education</a> · <a href="#papers">papers</a> · <a href="#skills">skills</a> · <a href="#contact">contact</a></sub>

</div>

<br/>

<a id="about"></a>
<img src="./assets/bar-about.svg" width="100%" alt="C:\DEV\ABOUT" />

Hi, I'm Dev. I'm finishing an MS in Computer Science at Northeastern University in Boston (May 2027), and I build backend systems and applied AI. What I enjoy most is the moment a measurement proves my first guess wrong: a benchmark that says 16 shards are slower than 1, or a detector that fails because a part moved 4 pixels. Most of my projects start from a question like that.

**The short version**

- **Looking for:** full-time software engineering, backend or applied AI/ML roles from June 2027. Based in Boston, open to relocating.
- **Most recent role:** Applied AI/ML Engineer Intern at Julia AI (Sep to Dec 2026), building LLM agent workflows. One of them went live.
- **Before that:** three internships across computer vision, full-stack web and C++ trading systems.
- **Papers:** three, published by Springer, Inderscience and IEEE.
- **Start with:** [FlashKV](https://github.com/devpatel122003/flashkv) if you hire for backend, [RecallDB](https://github.com/devpatel122003/recalldb) or [AgentForge](https://github.com/devpatel122003/agentforge) if you hire for applied AI.

<br/>

<a id="projects"></a>
<img src="./assets/bar-projects.svg" width="100%" alt="C:\DEV\PROJECTS" />

Personal projects, not employer work. Each repo commits its raw results, the scripts that produce them, and a plain list of what the project doesn't do. Tap a card to open the repo, or open a note below it for the story.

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

<br/>

<a id="archive"></a>
<img src="./assets/bar-archive.svg" width="100%" alt="C:\DEV\PROJECTS\ARCHIVE" />

Earlier and team projects. Smaller, but each taught me something I used later.

<details>
<summary><b>Computer-Use Automation System</b> · 2026 · a browser agent that stops needing the model once it has done a task</summary>
<br/>

A take-home assignment: a browser agent for legacy web apps with no test IDs. Each successful run is saved as a typed, versioned Zod capability (a replayable script of the steps), so doing the same task again needs zero model calls. A person stays in control through checkpoints, a pause/takeover/resume path, and a circuit breaker that stops for approval when the agent's confidence drops. It ran against a local mock bank and a hosted sample credit-union console that the company provided for the assignment. 11 capabilities, 300+ Vitest checks in CI.

**How it differs from AgentForge:** this one is a full agent that explores a task with Gemini and then records it. AgentForge starts after that point and asks a narrower question: when a recorded task meets a redesigned page, can it still find the right control without guessing?

TypeScript · Node.js · Playwright · Gemini API · Zod · Vitest · [repo](https://github.com/devpatel122003/computer-use-automation-system)
</details>

<details>
<summary><b>SentiMind</b> · 2025 · team project at HackPrinceton, flags toxicity inside chat apps</summary>
<br/>

I led a 3-person team at HackPrinceton Fall 2025. A Chrome extension runs inside WhatsApp Web, Slack, Discord, Teams and other chat sites and asks Gemini 2.0 Flash to score messages for toxicity and manipulation. Behind it, a Flask service fetches Reddit threads with PRAW and pushes results to the extension over a local WebSocket. The code was uploaded in one commit, so the history doesn't show who wrote which part.

Python · Flask · PRAW · Gemini 2.0 Flash · WebSocket · [repo](https://github.com/devpatel122003/SentiMind)
</details>

<details>
<summary><b>AI Task Assistant</b> · 2025 · turns a sentence into a task</summary>
<br/>

Type a request in plain words, like "add a task to fix the login bug, it's urgent", and Llama 3.3 on Cloudflare Workers AI pulls out a title, description and priority. Each user gets one Durable Object for their tasks and chat history, and a pattern-matching fallback takes over when the model call fails or returns unusable JSON. It's a demo: users are told apart by a request header, with no sign-in.

Cloudflare Workers AI · Llama 3.3 · Durable Objects · [repo](https://github.com/devpatel122003/AI-Task-Assistance)
</details>

<details>
<summary><b>Sandbagging Model Organism</b> · 2026 · in progress, groundwork for an AI safety study</summary>
<br/>

Groundwork for studying sandbagging, where a model deliberately underperforms. **No model has been trained yet.** What exists: it detects the Apple Silicon backend (MLX, PyTorch on MPS, or CPU), checks each with a seeded test, and writes one JSON record per run with the seed, git commit and SHA-256 fingerprints of the code and dependencies, so any later result can be traced to the exact code behind it. Fine-tuning with LoRA adapters and the evaluation are next.

Python · MLX · PyTorch (MPS) · [repo](https://github.com/devpatel122003/sandbagging-model-organism)
</details>

<details>
<summary><b>FlightRoute</b> · 2023 · the prototype behind my IJIMS paper, and RouteX's predecessor</summary>
<br/>

Plans multi-leg flights when a trip is longer than a plane's 6,000 km range. It measures great-circle distances, narrows the world's airports to the box between the current stop and the destination, and greedily takes the in-range airport whose hop comes closest to the limit. I wrote the Flask backend and routing logic; a teammate built the front end. It never backtracks, which is exactly the weakness [RouteX](https://github.com/devpatel122003/routex) later measured: greedy search missed 88 of 994 connected pairs that graph search found.

Python · Flask · MongoDB · [repo](https://github.com/devpatel122003/FlightRoute)
</details>

<details>
<summary><b>Food Delivery Platform</b> · 2024 · team project with a classmate</summary>
<br/>

A restaurant discovery web app with search, delivery, dining and events pages, plus sign-up and login. In the repo history a teammate started the React frontend, and I added the Express and MongoDB server and committed the final combined version.

React · Node.js · Express.js · MongoDB · [repo](https://github.com/KavishaShah6/FoodDeliveryWebsite)
</details>

<details>
<summary><b>StoryTelling</b> · 2024 · reads a story aloud in your own cloned voice</summary>
<br/>

You answer four questions out loud, the app merges the recordings with pydub, clones your voice through the Play.ht API, and reads a short genre story in it. The cloned voice and temporary audio are deleted after every request. The story text is a fixed line per genre; the project is about the voice pipeline.

Python · Flask · Play.ht API · Docker · [repo](https://github.com/devpatel122003/StoryTelling) · [architecture](https://github.com/devpatel122003/StoryTelling/blob/main/docs/ARCHITECTURE.md)
</details>

<br/>

<img src="./assets/terminal.svg" width="100%" alt="How I work: 1. start from a question I can measure. 2. build the smallest thing that answers it. 3. commit the raw results and the script that produced them. 4. write down what it doesn't do." />

<br/><br/>

<a id="experience"></a>
<img src="./assets/bar-experience.svg" width="100%" alt="C:\DEV\EXPERIENCE" />

Four internships. Each has one short case study you can open: the problem, what I did, and what happened.

**Applied AI/ML Engineer Intern** · Julia AI · Cambridge, MA · Sep – Dec 2026<br/>
<sub>AI startup building LLM products for businesses</sub>

I worked on the agent side: workflows built with LangChain and served through FastAPI that automate decision steps people were handling by hand in internal processes. The team owned the core LLM logic, infrastructure and product decisions, and reviewed my work. I also built shared components for the team's LLM services, defined their API contracts, and built the React/Next.js client.

<details>
<summary><b>Case study:</b> routing requests that never look the same</summary>
<br/>

**Problem.** Incoming requests had to be routed to the right place, and people were doing it by hand. The requests were messy and inconsistent, so the agent couldn't count on seeing the same kind of input twice.<br/>
**What I did.** Instead of routing on raw text, the agent first pulls the key fields out of each request, then decides from those fields. Before launch, I replayed past requests that people had already routed and compared the agent's choices with theirs.<br/>
**What happened.** That workflow went live, and the other workflows I built reached testing.
</details>

**Computer Vision and ML Engineer Intern** · SPAN Inspection Systems · Gandhinagar, India · Jan – May 2025<br/>
<sub>Automated inspection of pharmaceutical products and packaging</sub>

Trained the production EfficientNet-B0 defect detector, building on the team's earlier models and 50,000+ images the team collected and labeled. It caught broken tablets, missing pills and damaged packaging at 98.2% accuracy and took over 40.9% of manual inspection across 3 lines. I converted it to TensorRT FP16 for the NVIDIA Jetson devices it runs on (42.8% lower latency, 27.3% more throughput, within 0.3 points of FP32), and automated retraining and rollout, ending about 6 hours a week of manual model updates.

<details>
<summary><b>Case study:</b> teaching the model that glare isn't damage</summary>
<br/>

**Problem.** The detector kept flagging good packs as defective. Reflections on foil and blister packs looked like real damage to the model.<br/>
**What I did.** Added training augmentations that simulate that glare, so the model saw plenty of shiny but undamaged packs.<br/>
**What happened.** False positives dropped 32.2%.
</details>

**Full-Stack Software Engineer Intern** · Octopus Technologies · Remote · May – Jul 2024<br/>
<sub>Software services company building web and mobile apps</sub>

Worked on a business portal with 5,000+ monthly users, built on React and Node.js microservices. Rewrote its slowest queries behind compound indexes and a Redis cache (35.6% more API throughput), added JWT authentication with role-based access for 8 user roles, and moved deploys to GitHub Actions and AWS ECS, from about 25 minutes to 10.

<details>
<summary><b>Case study:</b> one bundle, twelve routes</summary>
<br/>

**Problem.** The portal shipped as a single JavaScript bundle, so opening any page downloaded the code for all 12 routes.<br/>
**What I did.** Split it into route-level chunks that load only when their page opens, and timed page loads in Chrome DevTools before and after.<br/>
**What happened.** Page load got 38.3% faster.
</details>

**Backend and Quantitative Systems Engineer Intern** · WealthAffinity Softech · Ahmedabad, India · May – Nov 2023<br/>
<sub>Trading platform software</sub>

A senior engineer redesigned the C++ order-matching core, and I implemented its lock-free queues and async I/O layer. The rebuilt core reached 2.3 ms round trips and 1.4x capacity at 10,000+ concurrent orders. I also served the team's XGBoost risk model through a REST API that checks orders before they execute; it blocked 23% of erroneous trades, which the risk team estimated at about $50K a month in avoided write-offs. Wrote 150+ unit tests (6 modules at 95% coverage) and cut CPU use 28% after JMeter load testing.

<details>
<summary><b>Case study:</b> crashes that only happened sometimes</summary>
<br/>

**Problem.** The new core crashed, but not every time. A test could pass several times in a row and then fail.<br/>
**What I did.** Tracked the crashes down with Valgrind.<br/>
**What happened.** Found and fixed 3 memory leaks.
</details>

<br/>

<a id="education"></a>
<img src="./assets/bar-education.svg" width="100%" alt="C:\DEV\EDUCATION" />

**Master of Science in Computer Science** · Northeastern University · Boston, MA<br/>
Sep 2025 – May 2027 (expected) · GPA 3.4/4.0

**B.Tech. in Computer Engineering** · Pandit Deendayal Energy University · Gandhinagar, India<br/>
Sep 2021 – May 2025 · GPA 3.69/4.0

<br/>

<a id="papers"></a>
<img src="./assets/bar-papers.svg" width="100%" alt="C:\DEV\PAPERS" />

- [An Integrated Framework for Real-Time Object Detection and Speech-Driven Interaction](https://link.springer.com/chapter/10.1007/978-3-032-03527-1_26) · ICDAM 2025, Springer
- [A Pioneering and Robust Technique for Optimizing Aerial Route Planning](https://doi.org/10.1504/IJIMS.2026.10070708) · IJIMS, Inderscience · grew out of [FlightRoute](https://github.com/devpatel122003/FlightRoute)
- [Ciphering the Modern World: Analysis of DES, AES, RSA and DHKE](https://ieeexplore.ieee.org/document/10498330) · INDIACom 2024, IEEE

<br/>

<a id="skills"></a>
<img src="./assets/skills.svg" width="100%" alt="Skills. Languages: Python, C++, TypeScript, Go, SQL, JavaScript, Bash. Backend: FastAPI, Node.js, PostgreSQL, pgvector, Redis, MongoDB, REST. Applied AI: LangChain, LLM agents, PyTorch, TensorRT, ONNX Runtime, OpenCV, XGBoost. Infra and testing: AWS (S3, ECS), Docker, GitHub Actions, Linux, Playwright, Valgrind. Frontend: React, Next.js." />

**Certifications:** Machine Learning Specialization (DeepLearning.AI and Stanford) · AWS Cloud Technical Essentials · 100 Days of Code: The Complete Python Pro Bootcamp · Google UX Design courses · Advanced C Programming Masterclass: Pointers and Memory in C

<br/>

<a id="contact"></a>
<img src="./assets/bar-contact.svg" width="100%" alt="C:\DEV\CONTACT" />

I'm open to full-time roles from June 2027, in Boston or anywhere else. If something here caught your eye, I'd be glad to talk about it. The easiest ways to reach me are the [contact form on my portfolio](https://www.devpatel122003.com/#contact) or [LinkedIn](https://www.linkedin.com/in/devpatel122003). My [resume (pdf)](https://www.devpatel122003.com/Dev_Patel_Resume.pdf) has the one-page version.

<br/>

<a href="https://www.devpatel122003.com"><img src="./assets/footer.svg" width="100%" alt="DEV-OS. Thanks for stopping by. The full desktop lives at devpatel122003.com." /></a>

<!-- The images in ./assets are generated by tools/make_svgs.py from the portfolio's colors, fonts and pixel icons. Edit that script, not the SVGs. -->
