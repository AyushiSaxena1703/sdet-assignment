#  SDET Assessment — SauceDemo Test Automation

## Overview

This is a take-home assessment for the ** SDET** role. You will build a
BDD test automation framework for [SauceDemo](https://www.saucedemo.com/) — a
sample e-commerce application — using Python, Selenium, and pytest-bdd.

| Detail          | Value               |
|-----------------|---------------------|
| **Time limit**  | 3–4 hours           |
| **Language**    | Python 3.10+        |
| **Framework**   | Selenium + pytest-bdd |
| **Target app**  | https://www.saucedemo.com/ |

---

## Setup

```bash
# 1. Create a virtual environment
python -m venv .venv
source .venv/bin/activate        # macOS / Linux
# .venv\Scripts\activate         # Windows

# 2. Install dependencies
pip install -r requirements.txt

# 3. Verify setup — the provided login tests should pass
pytest tests/saucedemo/step_defs/test_login.py -v
```

> **Headless mode:** Add `--headless` to run without a visible browser:
> `pytest tests/saucedemo/step_defs/test_login.py -v --headless`

---

## What Is Provided

The following files are **pre-built**. Study them carefully — they demonstrate
every pattern you must follow. **Do NOT modify these files.**

| File | Purpose |
|------|---------|
| `tests/base/web_actions.py` | **BasePage** — all Selenium/browser interaction lives here. Your page objects inherit from this class. |
| `tests/base/utils/assertion_utils.py` | **Assert** class — `assert_true`, `assert_equal_to`, `assert_contains`, `hard_assert`, `soft_assert`. Use this instead of bare `assert`. |
| `tests/base/utils/logging_utils.py` | **Loggen.loggen()** — returns a configured logger. Use this instead of `print()`. |
| `tests/conftest.py` | Browser fixture (session-scoped Chrome), TestData class, screenshot-on-failure hook. |
| `tests/params.py` | Wait timeout constants, BASE_URL. |
| `tests/saucedemo/pages/login_page.py` | **Reference page object** — demonstrates all required patterns. |
| `tests/saucedemo/features/login.feature` | **Reference feature file** — demonstrates BDD patterns. |
| `tests/saucedemo/step_defs/test_login.py` | **Reference step definitions** — demonstrates orchestration patterns. |

---

## Your Tasks

Build the page objects, feature files, and step definitions for the
SauceDemo application. Each task builds on the previous one.

### Task 1: Inventory Page (~60 min)

**Files to create:** `inventory_page.py`, `inventory.feature`, `test_inventory.py`

Automate the product listing page (`/inventory.html`). Required scenarios:

1. Products are displayed after login
2. Products can be sorted by name (A to Z)
3. Products can be sorted by name (Z to A)
4. Products can be sorted by price (low to high)
5. Products can be sorted by price (high to low)
6. A product can be added to the cart (cart badge count updates)
7. A product can be removed from the cart (cart badge count updates)

### Task 2: Cart Page (~30 min)

**Files to create:** `cart_page.py`, `cart.feature`, `test_cart.py`

Automate the shopping cart page (`/cart.html`). Required scenarios:

1. Added products appear in the cart with correct name and price
2. A product can be removed from the cart
3. User can continue shopping from the cart page
4. User can proceed to checkout from the cart page

### Task 3: Checkout Flow (~75 min)

**Files to create:** `checkout_step_one_page.py`, `checkout_step_two_page.py`,
`checkout_complete_page.py`, `checkout.feature`, `test_checkout.py`

Automate the full checkout flow. Required scenarios:

1. Checkout requires first name, last name, and zip code (use **Scenario Outline** with different missing-field combinations)
2. Order summary displays correct item total
3. Order completes successfully (confirmation message appears)

### Task 4: Fixtures (~15 min)

**File to create:** `fixtures.py`

Define `pytest` fixtures for each page object you created (module-scoped).
See the docstring in `tests/saucedemo/fixtures.py` for the expected pattern.

### Task 5: Shared Steps (Bonus)

Extract common step definitions (e.g., "the user is logged in and on the
inventory page") into `tests/shared_steps/` to avoid duplication across
feature files.

---

## Architecture Rules

These rules define the framework's layered architecture. Violations will be
flagged during evaluation.

### Layer Diagram

```
Feature Files   →   Step Definitions   →   Page Objects   →   BasePage (WebActions)
  (Gherkin)          (orchestration)       (user intent)       (browser actions)
```

### What Goes Where

| Concern | Belongs In | NEVER In |
|---------|-----------|----------|
| Selenium/browser code | BasePage (web_actions.py) only | Pages, Step Defs |
| Locators (`By.XPATH`, etc.) | Page Objects (private `_locators` dict) | Step Defs, BasePage |
| Business assertions | Step Definitions only | Page Objects, BasePage |
| User intent methods | Page Objects | Step Defs, BasePage |
| Test data access | Step Definitions | Page Objects, BasePage |

### Page Object Rules

- **No assertions** — no `Assert.*`, no bare `assert`. Return values and let step defs assert.
- **No Selenium execution APIs** — no `WebDriverWait`, `EC`, `ActionChains`, `browser.find_element()`. The `By` import for locator tuple definitions is expected and allowed.
- **Locators are private** — use a module-level `_locators` dict. Step defs should never access locators directly.
- **Methods represent user intent** — `add_product_to_cart(name)`, not `click_add_to_cart_button()`.
- **Every page has `is_loaded()`** — a readiness check returning `bool`.
- **State queries return typed values** — `get_cart_count() -> int`, `get_product_names() -> list[str]`.
- **No cross-page knowledge** — `InventoryPage` should not instantiate or import `CartPage`.
- **No test data awareness** — no `conftest.*`, `test_data.*` in page objects. Receive values as parameters.
- **Use `self.method()`** — not `BasePage.method(self, ...)`.

### Step Definition Rules

- **No Selenium imports** — all browser interaction through page objects.
- **No direct browser calls** — no `browser.get()`, `browser.find_element()`.
- **No `global` keyword** — use `test_data` fixture or function parameters.
- **One assertion per `@then` step** — if you need multiple checks, write multiple `Then` lines in the feature file.
- **Use `logger`** — not `print()`.
- **Use `Assert` utility** — not bare `assert`.
- **Instantiate pages inside functions** — not at module level.

### Feature File Rules

- **Declarative steps** — describe WHAT happens, not HOW. Write `When the user adds a product to the cart`, not `When I click the add-to-cart button`.
- **Use `Background:`** for steps shared by all scenarios in a feature.
- **Use `Scenario Outline`** with `Examples` table for data-driven tests.
- **Scenario titles describe behavior** — `Scenario: Products can be sorted by price`, not `Scenario: S001`.
- **Scenarios are independent** — no scenario should depend on state from a previous one.
- **Strict Given/When/Then** — no `When` after `Then` in the same scenario.
- **Feature-level description** — include `As a... I want... So that...`
- **Use tags** for filtering: `@smoke`, `@regression`, `@inventory`, etc.

### Automatic Disqualifiers

The following patterns will result in an automatic failure, regardless of
everything else:

| Pattern | Why It Fails |
|---------|-------------|
| `time.sleep()` anywhere | Shows no understanding of explicit waits |
| `global` keyword anywhere | Shows no understanding of fixture-based state |
| Selenium code in step definitions | Breaks the architecture layer boundary |
| Assertions in page objects | Violates separation of concerns |
| Bare `assert` instead of `Assert` utility | Ignores the provided framework utilities |

---

## Running Tests

```bash
# Run all tests
pytest -v

# Run a specific feature
pytest tests/saucedemo/step_defs/test_inventory.py -v

# Run by tag/marker
pytest -m inventory -v
pytest -m smoke -v

# Run headless
pytest -v --headless

# Generate Allure report
pytest --alluredir=reports -v
```

---

## SauceDemo Test Users

| Username | Behavior |
|----------|----------|
| `standard_user` | Normal user — use this for most tests |
| `locked_out_user` | Cannot log in — receives error message |
| `problem_user` | UI has intentional bugs |
| `performance_glitch_user` | Slow responses |
| `error_user` | Random errors during flows |
| `visual_user` | Visual differences in UI |

**Password for all users:** `secret_sauce`

> **Tip:** SauceDemo uses `data-test` attributes on most elements. Use your
> browser's DevTools to inspect elements and find reliable locators.

---

## Evaluation Criteria

Your submission is evaluated across four dimensions:

| Category | Weight | What We Look For |
|----------|--------|-----------------|
| **Page Objects** | 45% | Architecture discipline — no assertions, private locators, user-intent methods, `is_loaded()`, typed return values |
| **Step Definitions** | 25% | Thin orchestration — proper Assert usage, logger, no Selenium, no globals |
| **Feature Files** | 20% | BDD quality — declarative steps, Background, Scenario Outline, behavior-focused titles, independence |
| **Code Quality** | 10% | Type hints, docstrings, consistent naming, clean imports |

---

## Submission

1. **Ensure all tests pass:** `pytest -v` should show all green
2. **Do NOT modify provided files** — only create/edit files marked as `TODO`
3. **Record a video demo (MANDATORY):**
   - Record a **short screen recording** (5–10 minutes) demonstrating:
     - Your tests running and passing (terminal output visible)
     - A walkthrough of your code architecture — explain your design decisions
     - How you structured page objects, why you made specific locator choices
     - Any trade-offs or improvements you would make with more time
   - Upload the video to Google Drive, Loom, or YouTube (unlisted) and include
     the link in a `SUBMISSION.md` file at the repo root
4. **Commit your code** and push to your branch
5. Create a `SUBMISSION.md` at the repo root with:
   - Video demo link
   - Time spent on each task
   - Any assumptions or trade-offs you made
   - What you would improve given more time

---

## Project Structure

```
automation-assignment/
├── README.md                              ← You are here
├── requirements.txt
├── pytest.ini
│
├── tests/
│   ├── conftest.py                        [PROVIDED — do not modify]
│   ├── params.py                          [PROVIDED — do not modify]
│   │
│   ├── base/                              [PROVIDED — do not modify]
│   │   ├── web_actions.py                 BasePage with all browser methods
│   │   └── utils/
│   │       ├── assertion_utils.py         Assert class
│   │       └── logging_utils.py           Loggen logger
│   │
│   ├── saucedemo/
│   │   ├── fixtures.py                    ← YOU BUILD THIS
│   │   │
│   │   ├── pages/
│   │   │   ├── login_page.py              [PROVIDED — reference implementation]
│   │   │   ├── inventory_page.py          ← YOU BUILD THIS
│   │   │   ├── cart_page.py               ← YOU BUILD THIS
│   │   │   ├── checkout_step_one_page.py  ← YOU BUILD THIS
│   │   │   ├── checkout_step_two_page.py  ← YOU BUILD THIS
│   │   │   └── checkout_complete_page.py  ← YOU BUILD THIS
│   │   │
│   │   ├── features/
│   │   │   ├── login.feature              [PROVIDED — reference implementation]
│   │   │   ├── inventory.feature          ← YOU BUILD THIS
│   │   │   ├── cart.feature               ← YOU BUILD THIS
│   │   │   └── checkout.feature           ← YOU BUILD THIS
│   │   │
│   │   └── step_defs/
│   │       ├── test_login.py              [PROVIDED — reference implementation]
│   │       ├── test_inventory.py          ← YOU BUILD THIS
│   │       ├── test_cart.py               ← YOU BUILD THIS
│   │       └── test_checkout.py           ← YOU BUILD THIS
│   │
│   └── shared_steps/                      ← BONUS: shared step definitions
│       └── __init__.py
```
