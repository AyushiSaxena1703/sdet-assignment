# Submission

## Candidate Information

**Name:** Ayushi Saxena

---

## GitHub Repository

**Repository:** <https://github.com/AyushiSaxena1703/sdet-assignment.git>

---

## Demo Video

**Video Link:** <https://www.loom.com/share/7f8c5562d250460898d075a4b38a0d59>

---

## Time Spent

| Task | Time Spent |
|------|------------|
| Task 1 – Inventory Page | ~1 hour |
| Task 2 – Cart Page | ~45 minutes |
| Task 3 – Checkout Flow | ~1.5 hours |
| Task 4 – Fixtures | ~15 minutes |
| Debugging & Framework Validation | ~2 hours |

**Total Time:** ~5 hours

---

## Completed Tasks

- ✅ Inventory Page Object, Feature File, and Step Definitions
- ✅ Cart Page Object, Feature File, and Step Definitions
- ✅ Checkout Page Objects (Step One, Step Two, Complete)
- ✅ Checkout Feature File and Step Definitions
- ✅ Page Object Model implementation
- ✅ BDD Feature Files using pytest-bdd
- ✅ Logging using the provided Loggen utility
- ✅ Assertions using the provided Assert utility
- ✅ Reusable BasePage methods
- ✅ All scenarios passing successfully

---

## Assumptions

- The SauceDemo application is available and functioning correctly.
- Chrome browser is installed on the execution machine.
- Tests are executed using the provided browser fixture.
- `standard_user` is used for all positive end-to-end scenarios.
- The provided framework files (`web_actions.py`, `conftest.py`, `assertion_utils.py`, etc.) remain unchanged as instructed.

---

## Design Decisions

- Followed the provided Page Object Model architecture.
- Kept all Selenium interactions inside the BasePage (`web_actions.py`).
- Stored page locators in private module-level `_locators` dictionaries.
- Implemented user-intent methods (e.g., `add_product_to_cart()`, `finish_checkout()`) instead of low-level click methods.
- Kept assertions only in the step definition layer to maintain separation of concerns.
- Added `is_loaded()` readiness checks to every page object.
- Used reusable helper methods from BasePage to avoid code duplication.

---

## Trade-offs

- Prioritized compliance with the provided architecture and coding guidelines.
- Used dynamic locators where appropriate (e.g., product-specific Add to Cart and Remove buttons).
- Focused on readability and maintainability rather than introducing additional abstraction.

---

## Improvements (Given More Time)

- Add cross-browser execution support (Firefox, Edge).
- Integrate GitHub Actions for Continuous Integration.
- Add parallel execution using `pytest-xdist`.
- Externalize test data into JSON or YAML files.
- Enhance reporting with Allure dashboards and environment details.
- Implement shared step definitions (`tests/shared_steps`) to reduce duplication across feature files.
- Add negative scenarios for Cart and Checkout beyond the required scope.

---

## Test Execution

All implemented scenarios pass successfully.

To execute the full suite:

```bash
pytest -v
```

To run in headless mode:

```bash
pytest -v --headless
```

---

## Thank You

Thank you for reviewing my submission. I enjoyed working on this assessment and appreciate the opportunity to demonstrate my automation testing skills.