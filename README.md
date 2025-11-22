# Playwright tests for AIAGENTMCP

This directory contains a lightweight Playwright test scaffold (TypeScript).

Quick start (Windows PowerShell):

```powershell
cd d:\A_I\AIAgentMCP\playwright
npm install
npx playwright install
npm test
```

Useful scripts:
- `npm test` — run tests headless
- `npm run test:headed` — run tests headed (visible browser)
- `npm run test:debug` — run tests in debug mode

Files:
- `package.json` — scripts and devDependencies
- `playwright.config.ts` — Playwright configuration
- `tsconfig.json` — TypeScript config for tests
- `tests/example.spec.ts` — example test

If you want Playwright CLI helpers and to generate the initial config interactively, run:

```powershell
npx playwright init
```

