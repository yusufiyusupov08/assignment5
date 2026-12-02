# AGENTS.md — Repository Instructions & Operating Boundaries

## 1. Project Purpose & Architecture
This repository contains `BookingSystem`, a student event ticket booking and discount validator written in standard Python 3.10+.
- `booking.py`: Core module separated into three methods inside `BookingSystem`:
  1. `validate_booking_input()` — input type, length, regex, and promo validation.
  2. `process_booking()` — duplicate email check, seat capacity check, discount calculation, and state update.
  3. `format_output()` — user-facing status string formatter.
- `test_booking.py`: Automated acceptance test suite covering 8 boundary and functional scenarios.

## 2. Setup & Safe Commands
- Dependencies: Python 3.10+ standard library only (`re`, `unittest`). No external `pip` packages.
- Safe verification commands:
  - `python3 test_booking.py`
  - `python3 -m py_compile booking.py test_booking.py`

## 3. Coding Conventions & Test Expectations
- Maintain strict separation between input validation, business logic, and output formatting.
- Preserve all 5 acceptance criteria (capacity = 20, max 5 tickets/order, 20% discount for `KBTU20`, unique email per booking).
- Every behavioral change must be accompanied by deterministic `assert` tests.

## 4. Forbidden Actions (Strict Boundaries)
- **NO Secrets or Personal Data:** Never commit API keys, tokens, passwords, or real student names/emails.
- **NO Production Deployments:** Do not add deployment scripts, webhooks, or external network calls.
- **NO Destructive Git Operations:** Never force-push (`git push --force`), rewrite history, or delete `test_booking.py`.
- **NO Unreviewed Dependencies:** Do not add third-party packages or `requirements.txt` entries without explicit human approval.
