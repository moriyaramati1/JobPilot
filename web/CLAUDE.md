# JobPilot Web

Next.js + TypeScript + Tailwind frontend for JobPilot. Talks to the FastAPI app in ../api.

@AGENTS.md

## Commands
- Dev: cd web && npm run dev
- Lint: cd web && npm run lint
- Build: cd web && npm run build

## Rules
- Style with Tailwind CSS utility classes. Avoid writing custom CSS as much as possible: no new .css files, CSS modules, inline `style` props, or styled-components. Keep `app/globals.css` limited to the Tailwind import and global theme tokens.
- Never read or edit .env files.
- Small commits with conventional messages (feat:, fix:, chore:).

## Project Architecture & Code Organization

Stack: Next.js 16.4 (App Router), React 19.3, Tailwind CSS 4.3, TypeScript (`strict: true`).
This Next.js version may differ from what you know. Before using a Next.js API, read its guide in `node_modules/next/dist/docs/` (for example `01-app/01-getting-started/02-project-structure.md`, `05-server-and-client-components.md`, `06-fetching-data.md`).

### 1. Folder Structure

The project does not use a `src/` folder. All folders sit at the `web/` root, and `@/*` resolves to `web/*`.

```text
web/
├── app/                      # routes only
│   ├── page.tsx
│   ├── layout.tsx
│   └── globals.css
│
├── components/
│   └── [feature]/
│       ├── [Feature]Page.tsx
│       └── [Component].tsx
│
├── services/
│   └── [feature]Service.ts
│
├── hooks/
├── types/
├── utils/
├── constants/
└── public/                   # static assets
```

Create a folder only when the first file for it is needed. Do not move or rename existing files unless there is a clear reason.

### 2. Separation of Responsibilities

- **app/**: Next.js routes, layouts, and route-level configuration. Keep `page.tsx` minimal: it should mainly compose components and load the data they need.
- **components/**: reusable UI components, grouped by feature or domain (for example `components/health/`), not all in one flat folder.
- **services/**: API calls, data fetching, and communication with external services (for example the FastAPI backend). Keep data-fetching logic out of UI components.
- **hooks/**: reusable React hooks (client-only).
- **types/**: shared TypeScript interfaces and types, including API response types that mirror the backend Pydantic models.
- **utils/**: reusable, pure helper functions.
- **constants/**: shared constants and configuration values, such as the API base URL, routes, and status enums. Never hard-code these inline.

### 3. Component Architecture

- Give each component one clear responsibility.
- Split large JSX blocks into smaller, reusable components.
- Keep UI components focused on presentation.
- Pass data to components through typed props.
- Do not duplicate UI or business logic.
- Use consistent names: PascalCase for component files and components, camelCase for services, hooks (`useX`), and utils.

### 4. Data Fetching & Business Logic

- Put API requests and data-fetching functions in `services/`.
- Use async Server Components for server-side data fetching whenever that fits.
- `page.tsx` coordinates data retrieval and rendering.
- Components should not call APIs directly unless there is a specific reason. If one does, document why in a short comment.
- Never expose secrets or private API credentials to client code. Only `NEXT_PUBLIC_*` env vars reach the browser, so never put secrets in them.

### 5. Next.js Conventions

- Use the App Router architecture.
- Default to Server Components.
- Add `"use client"` only when a component needs interactivity, browser APIs, or React client hooks. Keep client components as small and as deep in the tree as possible.
- Follow the installed Next.js version and its local docs in `node_modules/next/dist/docs/`.
- Do not use deprecated APIs or conventions, and heed deprecation warnings.

### 6. General Rules

- Use TypeScript everywhere (`.ts` / `.tsx`).
- Keep typing strict and avoid `any`. Use `unknown` and narrow it when a type is genuinely unknown.
- Keep files small, readable, and maintainable.
- Use absolute imports with the `@/` alias (for example `@/components/health/HealthStatus`) instead of deep relative paths.
- Follow existing project conventions where they do not conflict with these rules.
