---
id: 001
title: Update Claude Code Rules for Project Requirements
stage: general
date: 2026-01-30
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: Update claude.md file based on my project requirements.
labels: ["project-setup", "agent-configuration"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - E:\New folder\GIAIC-Q4\Hack-02\TODO_APP\PhaseTwo\PhaseTwo\CLAUDE.md
tests:

---

## Prompt

Update the claude.md file based on my project requirements. In this file:

Use Auth Agent for authentication
Use Frontend Agent for frontend development (e.g., Next.js)
Use DB Agent for database design and operations
Use Backend Agent for FastAPI development
Below are my project requirements:
"""
Phase II: Todo Full-Stack Web Application
Basic Level Functionality
Objective: Using Claude Code and Spec-Kit Plus transform the console app into a modern multi-user web application with persistent storage.
💡Development Approach: Use the Agentic Dev Stack workflow: Write spec → Generate plan → Break into tasks → Implement via Claude Code. No manual coding allowed. We will review the process, prompts, and iterations to judge each phase and project.
Requirements
Implement all 5 Basic Level features as a web application
Create RESTful API endpoints
Build responsive frontend interface
Store data in Neon Serverless PostgreSQL database
Authentication – Implement user signup/signin using Better Auth
Technology Stack
Layer
Technology
Frontend
Next.js 16+ (App Router)
Backend
Python FastAPI
ORM
SQLModel
Database
Neon Serverless PostgreSQL
Spec-Driven
Claude Code + Spec-Kit Plus
Authentication
Better Auth

Better Auth can be configured to issue JWT (JSON Web Token) tokens when users log in. These tokens are self-contained credentials that include user information and can be verified by any service that knows the secret key.
How It Works
User logs in on Frontend → Better Auth creates a session and issues a JWT token
Frontend makes API call → Includes the JWT token in the Authorization: Bearer <token> header
Backend receives request → Extracts token from header, verifies signature using shared secret
Backend identifies user → Decodes token to get user ID, email, etc. and matches it with the user ID in the URL
Backend filters data → Returns only tasks belonging to that user


"""

## Response snapshot

Updated the `claude.md` file to include project-specific agent usage guidelines for Authentication, Frontend Development, Database Operations, and Backend Development.

## Outcome

- ✅ Impact: Updated project rules for agent usage.
- 🧪 Tests: N/A
- 📁 Files: One file updated (`CLAUDE.md`).
- 🔁 Next prompts: Proceed with project development using updated agent guidelines.
- 🧠 Reflection: Ensured `CLAUDE.md` accurately reflects project-specific agent usage, aligning with SDD principles.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A
