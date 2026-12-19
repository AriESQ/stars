# Migrate the Planet

`mtp` inventories cryptographic uses and assesses their path to post-quantum
cryptography. Its report links each verdict to the evidence and sources behind it.

## Quick start

Install Python 3.13 and `uv`, and sign in to the Claude or Codex CLI. From this
checkout, start the terminal menu:

```sh
uv sync --frozen
uv run --frozen mtp
```

The menu runs on macOS and Linux. It supports:

| Target | Sources |
| --- | --- |
| Code repositories | GitHub repositories and local Git checkouts |
| SSH keys | GitHub users and organizations; GitLab users, groups, and projects; GitHub and GitLab SSH endpoints |
| Cloud SSH keys | Live capture or saved JSON for AWS EC2 key pairs, DigitalOcean team keys, and Google Cloud OS Login; saved JSON for Google Workspace Directory and Azure Compute |

See the [interactive guide](docs/interactive.md) for navigation and access setup,
and the [cloud SSH guide](docs/cloud-ssh.md) for capture and export details.

The default output directory is `assessment/`. It contains `report.pdf`,
`cbom.cdx.json`, and, for menu runs, a reusable `targets.json` manifest.

## Install as a plugin

The repository also works as a Claude Code or Codex plugin. After installation,
ask the agent to assess post-quantum migration for your targets. The plugin needs
`uv` on `PATH`.

```sh
# Claude Code
claude plugin marketplace add trailofbits/migrate-the-planet
claude plugin install migrate-the-planet@migrate-the-planet

# Codex
codex plugin marketplace add trailofbits/migrate-the-planet
codex plugin add migrate-the-planet@migrate-the-planet
```

## Use a target manifest

Agents and scripts can reuse `targets.json` instead of choosing targets in the menu:

```sh
uv run --frozen mtp run --manifest targets.json --out assessment
```

The CLI commands are `run`, `collect`, `evaluate`, and `report`. See the
[manifest and CLI guide](docs/cli.md) for their arguments and output files.

[Pipeline design](docs/design/pipeline.md) ·
[Worked examples](docs/examples/pipeline/) ·
[Project plan](PROJECT_PLAN.md) ·
[Skills](skills/)
