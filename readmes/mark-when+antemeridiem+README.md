# Ante Meridiem

**Ante Meridiem** is the open-source, local-first [Markwhen](https://markwhen.com) web and desktop application (formerly `mark-when/markwhen`). Write plain-text `.mw` and `.md` files locally on your device and render them as interactive timelines, calendars, and resumes without requiring an account or cloud service.

It also serves as the shared application host (`@markwhen/antemeridiem`) consumed by connected [Meridiem](https://meridiem.markwhen.com).

## Getting started

Use Node 24 LTS (`.nvmrc`). From this directory:

```sh
npm ci --ignore-scripts --no-audit --no-fund
npm exec -- patch-package
npm run prepare:assets:local
```

### Run locally

- **Browser app:** `npm run dev`
- **Desktop (Electron) app:** `npm run start:local` (if Electron's postinstall script was skipped, run `node node_modules/electron/install.js` first)
- **Production web build:** `npm run build:local`
- **Unsigned desktop package / distributables:** `npm run package:electron:local` or `npm run make:local`
- **GitHub Releases (macOS & Windows):** see [docs/desktop-releases.md](docs/desktop-releases.md)

The desktop display name is **Ante Meridiem**. The `meridiem-local` protocol and **Meridiem Local** user-data and custom-icon profiles are retained so existing installs keep their data.

### Verify & test

```sh
npm run type-check
npm run test:unit -- --run
npm run check:electron
npm run build:local
npx playwright install chromium
npm run test:local
npm run package:electron:local
npm run test:desktop:local
```

Ordinary local browser and desktop smoke tests block external network requests; selecting custom remote views or content remains a separate user action. Native macOS file/folder picker checks require an operator: after packaging, run `MERIDIEM_NATIVE_PICKERS=1 npm run test:desktop:local -- native.spec.ts`.

## Architecture

- `products/local` — local entrypoints, asset manifest (`assets.json`), and the application API facade.
- `src` — shared editing, document contracts, workspace UI, and local persistence.
- `electron` — shared native desktop host (window, menu, and local file handling).

The declared package exports (`application`, `documents`, `services`, `ui`, etc.) define the integration contract consumed by connected Meridiem, while `build/*` and `native/*` are first-party host contracts.

## Editor and bundled views

`@markwhen/editor` is installed as a built JavaScript library with TypeScript declarations. `@markwhen/timeline`, `@markwhen/resume`, and `@markwhen/calendar` ship prebuilt HTML assets; `npm run prepare:assets:local` copies them into the app for offline use.

Versions are pinned in `package.json` and `package-lock.json`, so normal `npm ci` installs directly from npm without requiring sibling source checkouts. See [docs/dependency-releases.md](docs/dependency-releases.md) for the candidate workflow used when preparing new editor or view releases.

## License

MIT — see [LICENSE](LICENSE). Third-party font and asset notices are documented in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
