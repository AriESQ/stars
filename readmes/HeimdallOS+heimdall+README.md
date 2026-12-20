<!-- markdownlint-disable MD041 -->

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="brand/heimdallos-logo-dark.svg">
    <img alt="HeimdallOS" src="brand/heimdallos-logo-light.svg" width="420">
  </picture>
</p>

# HeimdallOS

[![OpenSSF Scorecard](https://api.scorecard.dev/projects/github.com/HeimdallOS/heimdall/badge)](https://scorecard.dev/viewer/?uri=github.com/HeimdallOS/heimdall)

HeimdallOS is a free, community-governed fork of [Talos Linux](https://github.com/siderolabs/talos), the immutable operating system for running Kubernetes.
Our first goal is compatibility with the Talos API, so that existing machine configurations, `talosctl` and the tools built on the Talos API keep working with HeimdallOS.
After that, we plan to develop the system in our own direction, and the people and organizations who run it will decide that direction together, in the open.

Everyone is welcome to join: use HeimdallOS, report problems, send pull requests, come to the weekly community meeting, and become a maintainer.

## Why we forked Talos

Talos Linux is a well-engineered system.
It has no shell and no SSH, it is managed entirely through an API protected by mutual TLS, and it upgrades atomically with a rollback path.
Many of us run it in production, and some of our own projects, such as the [Cozystack](https://github.com/cozystack/cozystack) platform, are built on it.

In September 2026, Yardi, a privately held enterprise software company, [acquired Sidero Labs](https://www.siderolabs.com/blog/sidero-labs-joins-yardi), the company that develops Talos.
Sidero Labs has said that Talos stays open source under MPL-2.0, and we have no reason to doubt that statement today.
Several things still worry us:

- One company controls the roadmap and governance of Talos, and outside contributors have no formal way to influence either.
- Important parts of the ecosystem are not open source. Omni is published under the Business Source License, and the discovery service that Talos uses by default is not under an open source license either.
- New capabilities, such as managing virtual machines and Kubernetes from one control plane, are arriving as commercial products.
- Talos is strongly opinionated. When our users need something different from what Sidero Labs has chosen, they can only ask, and the answer depends on the plans of one vendor.

An operating system that many companies depend on should not depend on the plans of one owner.
We forked Talos to give it a home that no single company controls, and we want to develop it together with everyone who relies on it.

## Who owns HeimdallOS

Nobody does, and that is the point.
Contributors keep the copyright in their own code, and the project never asks for a Contributor License Agreement, so no company or maintainer can move HeimdallOS to a closed or source-available license.
The code stays under Apache-2.0 and MPL-2.0, with the aim of moving entirely to Apache-2.0, and every feature stays open source.
The GitHub organization is owned by maintainers from more than one company, and no single employer controls more than a third of the votes.
[GOVERNANCE.md](GOVERNANCE.md) sets out these rules and how decisions are made.

## What we are doing

At first, HeimdallOS tracks Talos closely.
We keep the Talos API and machine configuration format compatible, so you can switch a cluster between the two systems without rewriting its configuration.
We also replace the services that Talos needs but that are not open source, starting with the discovery service.

Once the fork builds and releases on its own infrastructure, we will start our own development.
The community meeting and public issues decide what comes first.

We also want HeimdallOS to move to the Apache License 2.0, step by step.
New files are published under Apache-2.0, and code inherited from Talos stays under MPL-2.0 until its authors agree to relicense it or the community replaces it.
[LICENSING.md](LICENSING.md) describes how this works.
[ROADMAP.md](ROADMAP.md) lists the planned work in order.

## Join us

We hold a community meeting every week.
At the meeting we discuss where the project is going, review open issues and pull requests, and pick up tasks.
Anyone can attend and speak, and you do not need to contribute code first.
The meeting runs every Tuesday at 20:00 Almaty time (15:00 UTC) on [Google Meet](https://meet.google.com/fzo-kznk-eap).
Subscribe to the [community calendar](https://heimdallos.github.io/meeting/) to see it in your own time zone, and add topics to the agenda in [GitHub Discussions](https://github.com/HeimdallOS/heimdall/discussions).

We are glad to welcome whole organizations as well as individuals.
If your company runs Talos or builds a product on it, you can join as a contributor, send engineers to the meeting, and nominate maintainers.
[MAINTAINERS.md](MAINTAINERS.md) explains how to become one.

For bugs and feature requests, open an [issue](https://github.com/HeimdallOS/heimdall/issues).
For questions and proposals, use [GitHub Discussions](https://github.com/HeimdallOS/heimdall/discussions).
To chat with the community, join the [Telegram group](https://t.me/heimdallOS).

## Documentation

HeimdallOS keeps compatibility with Talos, so the [Talos documentation](https://docs.siderolabs.com/talos) still applies while we write our own.

## Contributing

Contributions are welcome.
Every commit needs a [Developer Certificate of Origin](https://developercertificate.org/) sign-off, which you add with `git commit --signoff`.
See [CONTRIBUTING.md](CONTRIBUTING.md) for the details.

## License

Code inherited from Talos is licensed under the [Mozilla Public License 2.0](LICENSE).
New files are licensed under the [Apache License 2.0](LICENSES/Apache-2.0.txt).
The SPDX header at the top of each file states which license applies to it.

Some of the software that HeimdallOS images include, such as the Linux kernel, is licensed under the GNU General Public License or other licenses that require us to provide the source code.
The source code for those components is available in the HeimdallOS repositories on GitHub.

## Trademarks

Talos Linux is a trademark of Sidero Labs, Inc.
HeimdallOS is an independent project and is not affiliated with or endorsed by Sidero Labs or Yardi.
