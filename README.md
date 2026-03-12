# 🧪 nopCommerce QA Automation

> End-to-end test suite for [demo.nopcommerce.com](https://demo.nopcommerce.com)  
> Built with **Python · Playwright · pytest · Docker · GitHub Actions**

![CI Status](https://github.com/<YOUR_USERNAME>/nopcommerce-qa/actions/workflows/qa-automation.yml/badge.svg)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Playwright](https://img.shields.io/badge/playwright-1.44-green)
![License](https://img.shields.io/badge/license-MIT-lightgrey)

---

## 📋 Test Coverage

### ✅ Core Test Cases

| ID | Scenario | Marker |
|----|----------|--------|
| TC-001 | **User Registration** — New user fills and submits the registration form successfully | `smoke` `regression` |
| TC-002 | **Product Search** — Keyword search returns relevant product listings | `smoke` `regression` |
| TC-003 | **Add to Cart** — A found product is added to the shopping cart and cart counter updates | `regression` |

### ⚠️ Edge Cases

| ID | Scenario | Marker |
|----|----------|--------|
| EC-001 | **Invalid Email on Registration** — Parametrized with 5 malformed email formats; form must reject each one | `edge` |
| EC-002 | **Search for Non-Existent Product** — Garbage/random/long queries must show a no-results message, not crash | `edge` |

---

## 🏗️ Project Structure

```
nopcommerce-qa/
├── pages/                        # Page Object Model layer
│   ├── base_page.py              # Shared base methods (navigate, notifications)
│   ├── register_page.py          # Registration form interactions
│   ├── login_page.py             # Login form interactions
│   └── search_cart_page.py       # Search bar + cart operations
│
├── tests/                        # Test files
│   ├── conftest.py               # Fixtures (browser, context, page, test data)
│   ├── test_tc001_registration.py
│   ├── test_tc002_search.py
│   ├── test_tc003_cart.py
│   └── test_edge_cases.py
│
├── reports/                      # Generated HTML reports (gitignored)
├── .github/
│   └── workflows/
│       └── qa-automation.yml     # CI/CD pipeline
│
├── config.py                     # Centralised config (reads .env)
├── pytest.ini                    # pytest settings & markers
├── requirements.txt              # Python dependencies
├── Dockerfile                    # Container for running tests
├── docker-compose.yml            # Compose services (all / smoke / edge)
└── .env                          # Local environment variables (gitignored)
```

---

## ⚡ Quick Start

### Prerequisites
- Python 3.12+
- Docker & Docker Compose (optional but recommended)

### 1. Clone the repo

```bash
git clone https://github.com/<YOUR_USERNAME>/nopcommerce-qa.git
cd nopcommerce-qa
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
playwright install chromium
playwright install-deps chromium
```

### 3. Run all tests

```bash
pytest
```

The HTML report is generated at `reports/report.html`.

---

## 🐳 Docker

### Run all tests in a container

```bash
docker compose run qa-tests
```

### Run only smoke tests

```bash
docker compose run qa-smoke
```

### Run only edge cases

```bash
docker compose run qa-edge
```

The `reports/` folder is mounted as a volume so the HTML report is accessible on your host machine after the container exits.

---

## 🎯 Running Specific Tests

```bash
# By marker
pytest -m smoke
pytest -m regression
pytest -m edge

# By test file
pytest tests/test_tc001_registration.py

# By test name (keyword match)
pytest -k "registration"

# With visible browser (not headless)
HEADLESS=false pytest

# Slow motion for debugging
HEADLESS=false SLOW_MO=500 pytest -k "add_product"
```

---

## ⚙️ Configuration

All settings live in `.env` (copy from `.env.example` if needed):

| Variable | Default | Description |
|----------|---------|-------------|
| `BASE_URL` | `https://demo.nopcommerce.com` | Target site URL |
| `BROWSER` | `chromium` | Browser engine: `chromium` / `firefox` / `webkit` |
| `HEADLESS` | `true` | Run browser headlessly |
| `SLOW_MO` | `0` | Milliseconds between actions (useful for demos) |

---

## 🔄 CI/CD Pipeline

The GitHub Actions workflow (`.github/workflows/qa-automation.yml`) runs automatically on:

| Trigger | Jobs |
|---------|------|
| Push to `main` or `develop` | Smoke → Full Regression → Docker Build |
| Pull Request to `main` | Smoke → Full Regression → Docker Build |
| Nightly at 02:00 UTC | Full suite |
| Manual dispatch | Choose a marker or run all |

### Artifacts

After each run, GitHub Actions publishes:
- **`smoke-report.html`** — Fast feedback report
- **`full-test-report.html`** — Complete test run report
- **`failure-screenshots/`** — Screenshots captured on failures

To download artifacts: Go to **Actions → select a run → Artifacts** section.

---

## 📐 Design Decisions

### Page Object Model (POM)
Every page has its own class inheriting from `BasePage`. Locators are class-level constants so a selector change is a one-line fix.

### Fixture hierarchy
`session` → `browser` | `function` → `context` → `page`  
Each test gets a fresh browser context (isolated cookies/storage) without the overhead of launching a new browser.

### Parametrized edge cases
`@pytest.mark.parametrize` drives EC-001 and EC-002 across multiple inputs from a single test function — keeping tests DRY and the report descriptive.

### Fake data
The `Faker` library generates unique emails per registration test, avoiding conflicts on the shared demo site.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| [Playwright](https://playwright.dev/python/) | Browser automation |
| [pytest](https://pytest.org) | Test runner & assertions |
| [pytest-html](https://pytest-html.readthedocs.io) | HTML report generation |
| [Faker](https://faker.readthedocs.io) | Realistic test data |
| [Docker](https://www.docker.com) | Reproducible test environment |
| [GitHub Actions](https://docs.github.com/en/actions) | CI/CD pipeline |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feat/my-new-test`
3. Follow the existing POM pattern for new pages
4. Tag tests with the appropriate marker (`smoke`, `regression`, `edge`)
5. Open a Pull Request — CI will run automatically

---

## 📄 License

MIT — see [LICENSE](LICENSE) for details.
