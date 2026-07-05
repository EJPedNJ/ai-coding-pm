# Project plan

This document breaks the MVP into milestone-based phases. Each milestone includes implementation steps, testing expectations, and success criteria. The agent should work through the checklist in order and pause for user approval before moving to the next milestone where required.

## Part 1: Plan and approval

- [ ] Review the existing repository structure, root guidance, and current frontend implementation.
- [ ] Expand this plan into detailed implementation steps for every milestone below.
- [ ] Create a frontend-specific guidance file at frontend/AGENTS.md describing the current app structure and conventions.
- [ ] Capture explicit tests and success criteria for each milestone.
- [ ] Present the plan to the user and wait for approval before implementation begins.

Tests
- [ ] Review confirms that the plan covers all requested milestones and that the frontend guidance file is present.

Success criteria
- [ ] The user can clearly understand the scope, order, and acceptance criteria for the full build.
- [ ] The repository has a documented plan and frontend guidance file before any implementation starts.

## Part 2: Scaffolding

- [ ] Create the Docker infrastructure for local development.
- [ ] Add a FastAPI backend in backend/ with a simple health endpoint and a sample API response.
- [ ] Add start and stop scripts in scripts/ for the local environment.
- [ ] Serve a simple hello world page from the backend to confirm the app runs locally.
- [ ] Confirm that the backend can return a simple API response from the same environment.
- [ ] Add a Docker run validation step so the app can be launched in a container and verified locally.

Tests
- [ ] A local startup command brings up the app successfully.
- [ ] A request to the health or sample API endpoint returns a successful response.
- [ ] A browser request to the root path shows the expected hello world output.
- [ ] A Docker run command starts the container successfully and serves the same endpoints.

Success criteria
- [ ] The project runs locally via the provided scripts.
- [ ] The backend responds successfully and the hello world page is visible in the browser.
- [ ] The app can also be launched and verified through Docker using a Docker run workflow.

## Part 3: Frontend integration

- [ ] Update the project so the Next.js frontend is built and served by the backend.
- [ ] Ensure the demo Kanban board appears at / when the app is running.
- [ ] Keep the existing board behavior intact, including column renaming, drag-and-drop, and card creation/deletion.
- [ ] Add unit tests for board logic and integration tests for the rendered experience.

Tests
- [ ] Unit tests cover board state changes and card movement logic.
- [ ] Integration tests verify that the Kanban board renders and supports core interactions.

Success criteria
- [ ] Visiting / shows the existing demo Kanban board through the backend-served app.
- [ ] The frontend build and runtime flow are stable and tested.

## Part 4: Lightweight backend authentication

- [ ] Add a simple sign-in experience on first load at /.
- [ ] Support the dummy credentials user and password.
- [ ] Use a lightweight backend auth flow rather than a heavy identity system, such as a simple session-based approach.
- [ ] Allow a signed-in user to log out and return to the login experience.
- [ ] Restrict board access until authentication succeeds.

Tests
- [ ] Unauthenticated users are redirected or blocked from the board.
- [ ] Valid credentials allow access to the board.
- [ ] Invalid credentials show an error and do not grant access.
- [ ] Logging out clears access and returns the user to the sign-in experience.

Success criteria
- [ ] The app has a simple but functional auth flow for the MVP.
- [ ] The board is only visible after authentication.

## Part 5: Database modeling

- [ ] Propose a database schema for the Kanban app.
- [ ] Save the schema as JSON in docs/pm-schema.json.
- [ ] Document the database approach in docs/ with the relevant assumptions and rationale.
- [ ] Keep the schema compatible with future multi-user support while supporting the current single-board MVP.
- [ ] Present the schema proposal to the user for approval before implementation.

Tests
- [ ] The schema file exists in docs/ and is valid JSON.
- [ ] The schema clearly describes users, boards, columns, cards, and any chat-related state needed for later milestones.

Success criteria
- [ ] The user has a concrete schema proposal to review.
- [ ] The implementation plan for the backend uses the approved schema as its reference.

## Part 6: Backend API and persistence

- [ ] Create the SQLite database if it does not already exist.
- [ ] Add backend routes to read a Kanban board for a given user.
- [ ] Add backend routes to update the board for a given user.
- [ ] Ensure the backend stores and retrieves data using the approved schema.
- [ ] Add backend unit tests covering success and failure cases.

Tests
- [ ] Backend tests verify reading a board for an authenticated user.
- [ ] Backend tests verify updating columns and cards persists correctly.
- [ ] Backend tests verify the database is created automatically on first use.

Success criteria
- [ ] The backend can persist the Kanban board for a user.
- [ ] The data survives a restart of the app.

## Part 7: Frontend and backend integration

- [ ] Connect the frontend to the backend API instead of relying only on local client state.
- [ ] Ensure board changes are persisted and reloaded correctly.
- [ ] Keep the experience smooth for create, edit, delete, and move actions.
- [ ] Add high-confidence tests for the end-to-end persistence flow.

Tests
- [ ] Frontend tests verify that board data is loaded from the backend.
- [ ] Frontend tests verify that changes are sent to the backend and reflected in the UI.
- [ ] Integration tests confirm that a refresh preserves board state.

Success criteria
- [ ] The app behaves as a persistent Kanban board rather than a local-only demo.
- [ ] User actions update the server-backed state reliably.

## Part 8: AI connectivity

- [ ] Add the first version of AI connectivity using OpenRouter.
- [ ] Start with a minimal connectivity check, such as a simple 2+2 prompt.
- [ ] Confirm the backend can reach the AI service successfully using the existing environment configuration.
- [ ] Keep this milestone intentionally narrow and verify the connection before expanding the feature.

Tests
- [ ] A backend test or manual request confirms that the AI service responds to a simple prompt.
- [ ] The app logs or reports a clear failure if the AI service is unavailable.

Success criteria
- [ ] The backend can successfully call the AI service for a basic prompt.
- [ ] The team has verified the integration before moving to board-aware AI behavior.

## Part 9: Structured AI board actions

- [ ] Extend the backend call to send the current Kanban board JSON, the user question, and conversation history.
- [ ] Require the AI response to use structured output with at least two fields: a response to the user and an optional board update.
- [ ] Support optional card or column updates based on the AI response.
- [ ] Add thorough test coverage for both successful and invalid AI responses.

Tests
- [ ] Backend tests verify that the AI request payload includes the board state and conversation context.
- [ ] Backend tests verify that structured output is parsed correctly.
- [ ] Backend tests verify that optional board updates are applied safely.

Success criteria
- [ ] The AI can understand the current board context and respond with structured actions.
- [ ] The system can apply approved board updates without breaking the board state.

## Part 10: AI chat sidebar

- [ ] Add a polished sidebar widget for AI chat in the UI.
- [ ] Allow the user to ask questions and receive responses from the AI.
- [ ] If the AI returns board updates, apply them automatically and refresh the UI.
- [ ] Keep the experience simple, responsive, and consistent with the existing design system.

Tests
- [ ] UI tests verify that the chat sidebar opens and sends messages.
- [ ] Tests verify that AI-driven board updates appear in the UI without a manual refresh.
- [ ] Regression tests ensure existing Kanban interactions still work after the chat feature is added.

Success criteria
- [ ] A user can chat with the AI from the app and see board updates reflected immediately when applicable.
- [ ] The final MVP feels cohesive and polished while remaining simple to maintain.