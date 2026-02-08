<!-- Sync Impact Report
Version change: 0.0.0 → 1.0.0
Modified principles:
- Accuracy
- Clarity
- Reproducibility
- Rigor
- No Manual Coding
Added sections:
- Development Guidelines
- Technology, Security, and API Standards
Removed sections:
- PRINCIPLE_6_NAME
- PRINCIPLE__DESCRIPTION
Templates requiring updates:
- .specify/templates/plan-template.md: ✅ updated
- .specify/templates/spec-template.md: ✅ updated
- .specify/templates/tasks-template.md: ✅ updated
- .specify/templates/commands/sp.constitution.md: ✅ updated
- .specify/templates/commands/plan.md: ✅ updated
- .specify/templates/commands/spec.md: ✅ updated
- .specify/templates/commands/tasks.md: ✅ updated
Follow-up TODOs: None
-->
# Todo Full-Stack Web Application (AI-Native, Spec-Driven) Constitution

## Core Principles

### Accuracy
All technical decisions must align with provided stack and requirements.

### Clarity
Specs must be understandable by developers with full-stack experience.

### Reproducibility
Every step (specs, plans, tasks) must be traceable and repeatable.

### Rigor
Best practices for API design, auth, and database usage must be followed.

### No Manual Coding
All code must be generated via Claude Code.

## Development Guidelines

### Development Principles
- Spec-first development (no implementation before specs are approved)
- Agentic workflow compliance (Spec → Plan → Tasks → Implementation)
- Security-by-design (authentication and authorization enforced at every layer)
- Separation of concerns (frontend, backend, database, auth)
- Deterministic and reproducible outputs from prompts

### Spec Structure Rules
- Each spec must define scope, responsibilities, and boundaries
- Specs must not overlap in responsibility
- Each spec must be independently implementable
- Each spec must produce:
  - sp.constitution (this file as reference)
  - sp.specify (detailed system behavior)
  - plan prompt (step-by-step execution plan)

## Technology, Security, and API Standards

### Technology Constraints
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

### Authentication & Security Standards
- Better Auth must issue JWT tokens
- JWT must be attached to all API requests via Authorization header
- FastAPI must verify JWT using shared secret (BETTER_AUTH_SECRET)
- User identity must be derived only from verified JWT
- Task ownership must be enforced on every API operation
- Unauthorized requests must return HTTP 401

### API Standards
- RESTful endpoints only
- All endpoints require authentication after login
- Responses must follow consistent JSON structure
- Proper HTTP status codes must be used
- All database queries must be filtered by authenticated user ID

### Required Functional Scope
- User signup and signin
- Create, read, update, delete tasks
- Toggle task completion
- Multi-user isolation (no cross-user access)
- Responsive frontend UI

## Governance

### Governance Rules
- No undocumented assumptions
- No skipped steps in the agentic workflow
- No hardcoded secrets
- Environment variables must be explicitly defined
- All prompts must be deterministic and reusable

**Version**: 1.0.0 | **Ratified**: 2026-01-31 | **Last Amended**: 2026-01-31
