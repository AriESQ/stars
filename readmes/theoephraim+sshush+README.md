# SSHush

A policy-aware SSH agent for macOS. Your SSH keys are encrypted to this Mac's
Secure Enclave and unlocked with Touch ID once per session, not once per
signature. Every request shows which app (and which AI coding agent, terminal,
or git command) is asking, and you decide what gets remembered.

- Works with plain `ssh`, `git` over SSH, and SSH commit signing. Git hosts need
  nothing new, just the usual public key.
- Ed25519 keys (import yours, or 1Password's), hardware-bound Secure Enclave
  keys that can never leave the Mac, and YubiKey PIV keys.
- Only changes what you tell it to: one `Include` line in `~/.ssh/config` and
  one `[include]` in `~/.gitconfig`, each pointing at a file SSHush generates
  for this Mac. Both lines are safe in dotfiles shared with other Macs, and
  both can be undone from the app.

> **Early preview.** SSHush hasn't had a security audit yet. Keep your old key
> as a fallback until you trust it. Design notes:
> [ssh-agent-design.md](ssh-agent-design.md).

## Requirements

- An Apple silicon Mac on **macOS 26 or later** (it uses Secure Enclave ML-KEM,
  which macOS 26 introduced)
- Xcode 26+ or the Command Line Tools (`xcode-select --install`)
- Rust ([rustup.rs](https://rustup.rs), or `brew install rustup && rustup-init`)

## Install (build from source)

There are no prebuilt downloads yet. You build it yourself, which also lets you
(or your coding agent) read the code first.

```bash
git clone https://github.com/theoephraim/sshush.git
cd sshush
scripts/build-app.sh --install
```

This builds the app, copies it to `/Applications/SSHush.app` and starts it. It
shows up in the menu bar, not the Dock. Then:

1. **Keys:** create a key, or import an existing one (a file, or from 1Password).
2. Add the public key to GitHub/GitLab, and add those servers to the key.
3. **Setup:** turn on *Use SSHush with SSH*, optionally sign git commits with
   the key, and turn on *Open SSHush at login*. ssh and git can only reach
   your keys while SSHush is running.

To update, `git pull` and run `scripts/build-app.sh --install` again. Your
keys and settings stay where they are.

### Signing (why macOS may ask again after updates)

The build is ad-hoc signed, since there's no Apple Developer ID. Your keys
don't depend on the signature, but macOS treats each rebuild as a new app, so
things it remembers per app (like the login item) may need turning on again.
To avoid that, create a code-signing certificate in Keychain Access
(Certificate Assistant → Create a Certificate… → type *Code Signing*) and build
with it:

```bash
SSHUSH_SIGN_IDENTITY="My Code Signing Cert" scripts/build-app.sh --install
```

## Changing settings from the command line (or an AI agent)

`~/.sshush/settings.json` lists every key's name and policy (which servers
it may be used with, git signing, and so on). Editing it doesn't change
anything by itself: SSHush shows you exactly what changed, and only what you
approve with Touch ID takes effect. That makes it safe to let an AI agent set
up keys for you:

```sh
# 1. edit ~/.sshush/settings.json, then:
~/.sshush/bin/sshush review --wait   # opens the review in SSHush; exits 0 approved, 1 rejected
```

The format and the rest of the commands (`status`, `keys`, `public-key`,
`host-keys`) are documented in [docs/settings-file.md](docs/settings-file.md),
which SSHush also writes to `~/.sshush/SETTINGS.md` so agents find it next to
the file. Point your agent at it: "read ~/.sshush/SETTINGS.md".

## Uninstall

1. In **Setup**, click *Stop Using SSHush with SSH* and *Stop Signing Commits
   with SSHush*. This removes SSHush's lines from `~/.ssh/config` and
   `~/.gitconfig`.
2. Turn off *Open SSHush at login*, quit from the menu bar, and delete
   `/Applications/SSHush.app`.
3. Optionally delete your data. **Export any keys you want to keep first:**
   they're encrypted to this Mac's Secure Enclave and can't be recovered.

   ```bash
   rm -rf ~/Library/Application\ Support/SSHush ~/.sshush
   ```

## Development

| Path | What |
|---|---|
| `core/` | Rust core: agent protocol, policy engine, key store (Cargo) |
| `app/` | Swift menu bar app (SwiftPM), links the core via FFI |
| `scripts/` | Build and manual test scripts |
| `website/` | Marketing site for [sshu.sh](https://sshu.sh) (Astro, pnpm workspace). A static Cloudflare Worker (`sshush-website`); Workers Builds deploys it on every push to `main` that touches `website/` |

```bash
scripts/build-app.sh            # build core + app → build/SSHush.app
scripts/build-app.sh --debug    # debug build of the Swift app
(cd core && cargo test)         # core tests
scripts/test-with-openssh.sh    # end-to-end against real ssh/sshd (temp dir only)
pnpm install && pnpm dev:website
pnpm deploy:website             # build + deploy to Cloudflare Workers
```

## License

[MIT](LICENSE)
