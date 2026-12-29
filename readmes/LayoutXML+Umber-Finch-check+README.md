# umber-finch-check

Did Claude Desktop's hidden device check run on your computer?

*Made by [Rokas](https://rokas.dev), who is also making [Nopular](https://nopular.com), a free daily game launching on 10 January.*

In December 2026, [LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report) found an encrypted module called Umber Finch inside Claude Desktop. Anthropic's servers could unlock it after you signed in, and it could then collect details about your computer. An Anthropic engineer [said](https://x.com/addyosmani/status/2137276318526148657) it was a test on some accounts to catch account farms and resellers, that it didn't read chats, and that it has been turned off. Version 20.3155.2 removed it.

This script reads the records Claude Desktop saved on your computer and searches its logs for the line written when the module starts. It then tells you how far the check got: no trace, started, activated, or report accepted by the server. It also lists which affected versions appear in your logs, and when.

## Usage

Download `umber_finch_check.py`, read it, then run it with Python 3.9 or newer:

```
python3 umber_finch_check.py
```

The script only reads files and doesn't use the network.

## Affected versions

The module shipped between 15 and 28 December 2026, in four series: 19.28495.x, 19.39161.0 to 19.39161.7, 19.56994.x, and 20.3155.0 and 20.3155.1. It was removed in 19.39161.8 and 20.3155.2. 20.5529.0 for Windows is also reported to contain it ([#7](https://github.com/LayoutXML/Umber-Finch-check/issues/7)), so a higher number doesn't always mean it's gone. Having one of these versions doesn't mean the check ran.

Sources: [SteamDB](https://steamdb.com/en/ai/claude-desktop-umber-finch-device-check) and [ZeroTB](https://www.zerotb.ai/blogs/claude-desktop-umber-finch-device-check-soc-2/) looked inside the installers for each series, [XenoSpectrum](https://xenospectrum.com/en/claude-desktop-device-check-test/) and [AI Game Dev](https://ai-game.dev/blog/claude-desktop-device-fingerprinting-game-developers) traced the first version, and [LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report) confirmed the removal in 20.3155.2.

This only applies to the Claude Desktop app. If you only use Claude Code in a terminal, which keeps its files in `~/.claude`, there's nothing for this script to check.

## What it looks for

The app keeps small records in its data folder and writes a log line when it starts the module. The data folder is:

- **macOS:** `~/Library/Application Support/Claude`
- **Windows:** `%LOCALAPPDATA%\Claude-Data` or `%APPDATA%\Claude`, depending on the version
- **Linux:** `~/.config/Claude`

| Trace | When it's written | Result |
|---|---|---|
| `umber-finch.json` | Just before the first request to the server, if the check is switched on for your account | Started |
| `[umber-finch] worker forked` in the logs | When the module starts, which needs a key from the server | Activated |
| `umber-finch-2.json` | At the Apple attestation step, after the server has sent the key (macOS) | Activated |
| `umber-finch-3.json` | After the server accepts a report | Ran |

These come from the JavaScript in the macOS builds of the six versions [listed below](#how-this-was-verified). The only code that starts the module is behind the check for the server's key. The third record is only saved once the final request succeeds.

The script also shows the last saved value of the remote switch (`4002574122`), which the app keeps in a file called `fcache`. This is only for information and doesn't affect the result, because Claude overwrites the file and it only shows the most recent value. The script finds out whether the switch was on for you in the past by checking `umber-finch.json`, which the app only writes when the switch is on for your account.

## Results

Finding nothing isn't proof that nothing happened. Logs get rotated and records can be deleted. The server also doesn't always ask for the values stored in the second and third records, so a missing file doesn't rule out a report.

The app logs the same "worker forked" line for its other helpers. If your logs cover an affected version and show other helpers starting in that period, but not this one, it probably didn't run then. The script tells you whether your logs are good enough to say that.

## How this was verified

I downloaded the six main affected macOS versions and used Claude to read the code in `app.asar`, without running the apps.

| Version | Source | SHA-256 |
|---|---|---|
| 20.3155.1 | [Anthropic](https://downloads.claude.ai/releases/darwin/universal/20.3155.1/Claude-36341367c8cb1f07dc05a61b28902830e86018f4.zip) | `0b9b6cd05c500d56c5bb2ac48a2fdbd3e13206d7e8577eb3d49cef2da717bea4` |
| 19.56994.1 | [GitHub mirror](https://github.com/aikeyword/claude-desktop-here/releases/tag/claude-desktop-v19.56994.1) | `078c6bf89f18f7174b26f31be14d6e5671c6d6ffc8ff56f40f096a74af9126d2` |
| 19.39161.7 | [Anthropic](https://downloads.claude.ai/releases/darwin/universal/19.39161.7/Claude-8886f361d995f1da5d3c7526d77094a0002371a4.dmg) | `02f2ab921bc767814b2783ba1282dc71460aeef02cc5bb8e1c53cb75e3c9fe72` |
| 19.39161.4 | [GitHub mirror](https://github.com/aikeyword/claude-desktop-here/releases/tag/claude-desktop-v19.39161.4) | `8cc99938dbd1f247a3be4ba34b5f264b33d8656a12e4126a0ecfbd7fb454dee2` |
| 19.39161.1 | [GitHub mirror](https://github.com/aikeyword/claude-desktop-here/releases/tag/claude-desktop-v19.39161.1) | `28ee00ba2a242701284fff21d22f100a1d3f464a3398310d058bd3ba7d784507` |
| 19.28495.1 | [GitHub mirror](https://github.com/aikeyword/claude-desktop-here/releases/tag/claude-desktop-v19.28495.1) | `6239450fffb2a35dbaf8fb0980939da09f403fdaf211896263d9da17af4e0721` |

[Uptodown](https://claude.en.uptodown.com/mac/versions) lists the same hashes for 20.3155.1 and 19.39161.4.

In all six versions, the code shows:

- the names of the three records, where they're saved, and when each one is written
- that only one place starts the module, and it stops early if the server hasn't sent a key
- that starting the module logs `[umber-finch] worker forked`, using the same code that logs the app's other helpers
- that `umber-finch-3.json` is only saved after the final request succeeds
- that the remote switch is saved in `fcache`, and which value the app reads to decide if it's on

On my Mac, the logs did show other helpers starting while I had an affected version, so that kind of line does get logged in practice.

## Limitations

- It found no trace on my Mac. People have reported that it found the check ran on their computers. In [#2](https://github.com/LayoutXML/Umber-Finch-check/issues/2), the file and log times match what the code does. I can't verify these reports independently.
- I didn't run the old app or watch it create these records. What they mean comes from reading the code.
- I've only run it on a Mac. People have also run it on Windows ([#4](https://github.com/LayoutXML/Umber-Finch-check/issues/4), [#6](https://github.com/LayoutXML/Umber-Finch-check/pull/6)) and Linux ([#5](https://github.com/LayoutXML/Umber-Finch-check/issues/5)), with no trace reported. I haven't read the code of an affected Windows or Linux build.
- I haven't read the code of minor builds such as 19.28495.0, 19.39161.0 or 20.3155.0.
- It can't tell you what was in a report.

If it finds something on your computer, please open an issue with the output. Remove your username from the paths first, and **don't post the record files themselves**, because they can contain keys and a hash of your account ID.

## Tests

```
python3 -m unittest
```

Run this from the project folder. On Windows, use `py` instead of `python3`. The tests use made-up files, and you don't need them to use the script.

## Credits

This script builds on other people's research:

- **[LiteLoaderCC](https://github.com/LiteLoaderCC/claude-risk-control-report)** and **[WildVariable](https://x.com/WildVariable01)** found the check, decrypted the module and made it public. Their [detailed report](https://github.com/LiteLoaderCC/LiteloaderCC/blob/main/docs/device-check-umber-finch-conclusions.md) also describes some of the local records and the remote switch.
- **[B1anYu](https://github.com/B1anYu/claude-telemetry-audit)** audited the app's telemetry and described all three local records.
- **[Kingy AI](https://kingy.ai/blog/claude-desktop-umber-finch-mac/)** matched the module on a Mac to the Windows one, and looked for signs that it had run there.
- **[Sulat](https://news.sulat.com/2026/12/28/claude-desktop-device-check/)** traced the module back to a Linux release from 15 December.

Thanks also to the people who helped test and improve the script:

- [MatthewPDingle](https://github.com/MatthewPDingle) and [DeltaCorvi](https://github.com/DeltaCorvi) tested it on Windows and helped fix it there.
- [KingNeville](https://github.com/KingNeville) reported another affected version.
- [ablears](https://github.com/ablears), [jimmykl](https://github.com/jimmykl), [romanboy](https://github.com/romanboy), [copperlynx](https://github.com/copperlynx), [NPap0](https://github.com/NPap0) and everyone else who shared their results in the [issues](https://github.com/LayoutXML/Umber-Finch-check/issues?q=is%3Aissue).

If I've missed someone, please open an issue.

## News coverage

- [BleepingComputer](https://www.bleepingcomputer.com/news/security/anthropic-removes-claude-app-system-scanner-after-backlash/): Anthropic removes Claude app system scanner after privacy backlash
- [Tom's Hardware](https://www.tomshardware.com/tech-industry/artificial-intelligence/anthropic-disables-hidden-claude-desktop-device-inspection-test-following-spyware-accusations-umber-finch-component-could-tally-keypresses-check-open-ports-and-scan-hardware-to-detect-misuse): Anthropic disables hidden Claude Desktop device-inspection test
- [The Next Web](https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic): Anthropic removes a hidden Claude check that scanned some computers
- [Decrypt](https://decrypt.co/385700/claude-desktop-spyware-keystrokes-scan-pc-anthropic): Users find 'spyware' in Claude Desktop. Anthropic calls it a test
- [XDA](https://www.xda-developers.com/people-are-accusing-claude-of-spying-on-their-computers-as-anthropic-removes-test-code-to-catch-resellers/): People are accusing Claude of spying on their computers
- [Hacker News discussion](https://news.ycombinator.com/item?id=51080837)

This project isn't affiliated with Anthropic.

## Also by me: Nopular

<a href="https://nopular.com"><img src="nopular-banner.png" alt="Nopular: a daily game of outthinking the crowd. Launching Sunday 10 January. Get early access." width="100%"></a>

Everyone gets the same daily question. Give a popular answer and you're out, so you dodge the obvious one. So does everyone else.

It's free and launches on Sunday 10 January. **[Get early access](https://nopular.com)** to play before then.
