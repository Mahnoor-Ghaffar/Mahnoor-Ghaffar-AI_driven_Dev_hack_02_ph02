---
id: 1
title: Amend Constitution to v1.0.0
stage: constitution
date: 2026-01-31
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: N/A
command: /sp.constitution
labels: ["constitution", "amendment"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
- .specify/memory/constitution.md
tests:

---

## Prompt

Project: Todo Full-Stack Web Application (AI-Native, Spec-Driven)

Objective:
Transform a console-based Todo application into a modern, secure, multi-user full-stack web application using an agentic development workflow. The system must be fully generated, planned, and implemented through specs and AI agents without manual coding.

Development Principles:
- Spec-first development (no implementation before specs are approved)
- Agentic workflow compliance (Spec → Plan → Tasks → Implementation)
- Security-by-design (authentication and authorization enforced at every layer)
- Separation of concerns (frontend, backend, database, auth)
- Deterministic and reproducible outputs from prompts

Core Principles:
- Accuracy: All technical decisions must align with provided stack and requirements
- Clarity: Specs must be understandable by developers with full-stack experience
- Reproducibility: Every step (specs, plans, tasks) must be traceable and repeatable
- Rigor: Best practices for API design, auth, and database usage must be followed
- No Manual Coding: All code must be generated via Claude Code

Technology Constraints:
Frontend:
- Next.js 16+ (App Router only)
- Better Auth for authentication
- JWT-based session handling

Backend:
- Python FastAPI
- RESTful API architecture
- SQLModel ORM

Database:
- Neon Serverless PostgreSQL
- Persistent storage for users and tasks

Authentication & Security Standards:
- Better Auth must issue JWT tokens
- JWT must be attached to all API requests via Authorization header
- FastAPI must verify JWT using shared secret (BETTER_AUTH_SECRET)
- User identity must be derived only from verified JWT
- Task ownership must be enforced on every API operation
- Unauthorized requests must return HTTP 401

API Standards:
- RESTful endpoints only
- All endpoints require authentication after login
- Responses must follow consistent JSON structure
- Proper HTTP status codes must be used
- All database queries must be filtered by authenticated user ID

Required Functional Scope:
- User signup and signin
- Create, read, update, delete tasks
- Toggle task completion
- Multi-user isolation (no cross-user access)
- Responsive frontend UI

Spec Structure Rules:
- Each spec must define scope, responsibilities, and boundaries
- Specs must not overlap in responsibility
- Each spec must be independently implementable
- Each spec must produce:
  - sp.constitution (this file as reference)
  - sp.specify (detailed system behavior)
  - plan prompt (step-by-step execution plan)

Constraints:
- No undocumented assumptions
- No skipped steps in the agentic workflow
- No hardcoded secrets
- Environment variables must be explicitly defined
- All prompts must be deterministic and reusable

Success Criteria:
- All 5 basic-level features implemented as a web app
- Authentication fully enforced via JWT
- Each user only accesses their own data
- Backend and frontend operate independently with shared auth secret
- Project can be fully regenerated using only specs and prompts
- Hackathon evaluation can review specs, plans,

## Response snapshot

The project constitution has been updated to version 1.0.0, incorporating detailed development principles, technology constraints, and security standards for the Todo Full-Stack Web Application. The update includes new sections for Development Guidelines and Technology, Security, and API Standards, reflecting a MAJOR version bump.

## Outcome

- ✅ Impact: Constitution updated with new project requirements.
- 🧪 Tests: N/A
- 📁 Files: .specify/memory/constitution.md modified
- 🔁 Next prompts: Next step is to proceed with feature specification.
- 🧠 Reflection: Successfully updated the constitution and generated PHR with agent-native tools after script failure.

## Evaluation notes (flywheel)

- Failure modes observed: `create-phr.sh` script not found.
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Ensure `create-phr.sh` is available or always use agent-native for PHR creation.
