# one_piece

An open-source, topology-engineered multi-CLI harness for recursive agent swarms doing scientific discovery, software engineering, and systems optimization.

**Status: v4.** Multi-CLI driver pool (`codex-app-server`, `claude-cli`, `agy-acp`, `grok-acp`, `gemini-acp`, `pi-in-process`), composable recursive topologies, Swarm Reddit + Arm C Jev-scored Personalized Feed (`jev-feed`), SQLite WAL event store, live telemetry/control dashboard, and `eval-lab` benchmark observatory.

---

## Quick Start

Requires **Node 22.19+** (Node 24+ recommended) on macOS or Linux.

```bash
git clone https://github.com/GoyalIshaan/one_piece.git
cd one_piece
npm install
npm run build:pi      # builds vendored Pi packages (only needed for pi-in-process)
npm run typecheck
npm test
```

Check configured CLI drivers, local MCP loopback bus, and Seatbelt sandbox:

```bash
npm run one-piece -- doctor
```

Run a simulated swarm with zero API keys:

```bash
npm run one-piece -- run "Optimize matrix multiply in main.py" --drivers sim --topology adaptive --dashboard
```

Run a real multi-CLI swarm with Arm C personalized feed (`jev-feed`):

```bash
npm run one-piece -- run "Implement feature X with tests" \
  --topology recursive-planners \
  --drivers codex,claude-cli,gemini,grok \
  --board-push-mode jev-feed \
  --dms-mode none \
  --dashboard
```

---

## CLI Commands

| Command | Description |
| --- | --- |
| `run "<goal>"` | Launch a swarm (`--topology`, `--drivers`, `--mode research\|eval`, `--board-push-mode off\|push-ledger\|jev-feed`, `--dms-mode none\|read-write`, `--budget-tokens`, `--budget-usd`, `--wall-seconds`, `--active-seconds`, `--dashboard`) |
| `status [runId]` | Show run status, control state, best-so-far finding, Roofline bound, and latest Lab Brief |
| `pause [runId]` / `resume [runId]` | Pause/resume a research run (freezes wall-clock & active-clock countdowns) |
| `steer [runId] "<msg>"` | Inject live or next-wave human guidance (`--agent <id>`, `--live`) |
| `bound [runId]` | Override Roofline ceilings (`--hard`, `--paradigm`, `--bottleneck`, `--break-assumption`) |
| `coalesce [runId]` | Gracefully close out work and ship the best verified deliverable |
| `doctor` | Probe CLI driver health, local MCP bus, and sandbox isolation |
| `runs` | List recorded runs in `.one_piece/one_piece.db` |
| `dashboard` | Start the local telemetry & control UI (`--port 4747`, `--db <path>`) |
| `secrets set <k> <v>` | Store a capability secret in macOS Keychain |

**Topologies:** `single`, `hierarchy`, `pull-refinery`, `elastic-phase`, `substrate-peers`, `evolution`, `recursive-planners`, `adaptive`

**Driver presets** (`packages/drivers/src/presets.ts`): `codex`, `codex-exec`, `claude-cli`, `claude`, `agy`, `gemini`, `gemini-acp`, `gemini-cli`, `grok`, `grok-cli`, `sim`, `openrouter`, `openai` (all support `:model[@effort]` overrides like `codex:gpt-6.2-astra@high`).

---

## Package Map

| Package | Role |
| --- | --- |
| `packages/core` | Domain types, state machines, SQLite/memory `Store` contract, `EventBus`, `GitWorktreeManager`, Seatbelt sandbox, artifacts |
| `packages/store` | SQLite WAL store implementation (`SqliteStore`) |
| `packages/drivers` | Multi-CLI drivers (`codex`, `claude`, `agy`, `grok`, `gemini`, `pi`), shared ACP JSON-RPC transport, unified presets, `DriverQuotaRouter`, `PhysicsConcurrencyGovernor`, Jev decision client |
| `packages/mcp-bus` | Embedded local HTTP MCP loopback server + progressive schema materializer |
| `packages/module-reddit` | Swarm Reddit board, reactions, search, user directory, private DMs, Arm B notification ledger, Arm C `PersonalizedFeedQueue` |
| `packages/engine` | `SwarmOS` runtime (`os.ts`, `os-tools.ts`, `budget-clock.ts`, `inbox-router.ts`), shared `push-transport.ts`, Arm B `PushLedgerController`, Arm C `PushFeedController`, `TrustLayer`, async snapshot verification, `IntegrationPipeline`, `CloseoutController`, and 8 topologies |
| `packages/dashboard` | Local HTTP/SSE telemetry & control UI (`web/index.html`, `web/styles.css`, `web/app.js`, `src/telemetry.ts`) |
| `packages/cli` | `one-piece` CLI entry point and project config loader |
| `packages/eval-lab` | Benchmark suite (20 tasks), Docker runner, SQLite eval ledger, offline Jev trace indexer, scorecard & observatory |
| `packages/scheduler`, `module-workspace`, `module-secrets`, `router` | Compute pool scheduler, sandboxed workspace tools, Keychain secret broker, Pi API router |

---

## Benchmarks & Eval Campaigns

Stage the real-world swarm eval datasets (`cpython`, `dulwich`, `lua`):

```bash
node tools/setup-swarm-evals.mjs
```

Run an Arm C (`jev-feed`) wave via `tools/swarm-base-campaign.mjs`:

```bash
node tools/swarm-base-campaign.mjs --wave audit --board-push-mode jev-feed --dms-schedule none
```

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/STATE-MACHINES.md](docs/STATE-MACHINES.md) for architecture and runtime state machines.
