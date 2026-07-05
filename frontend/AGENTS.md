# Frontend guidance

This folder contains the Next.js frontend for the Kanban MVP.

## Current app shape

- The app entry point is src/app/page.tsx.
- The main interactive experience lives in src/components/KanbanBoard.tsx.
- The board data model and movement logic are in src/lib/kanban.ts.
- Card and column UI pieces are split into the component files in src/components/.
- Tests are organized under src/components/ and src/lib/ for unit tests, with Playwright coverage in tests/.

## Existing behavior

- The current frontend is a client-side demo Kanban board.
- It supports drag-and-drop card movement, column renaming, card creation, and card deletion.
- The board state is currently held in local React state rather than a backend service.

## Development notes

- Keep changes simple and aligned with the project standards in the repository root AGENTS.md.
- Prefer small, focused updates over broad rewrites.
- Preserve the existing visual language and styling conventions already used in the current components.
- When adding features, keep the tests close to the affected logic and UI behavior.
