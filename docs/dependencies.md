# CodeInsight AI: dependency inventory

Source: `backend/requirements.txt` and `pipdeptree` output from the project venv.
Last audited with `pip-audit`: not yet run. Update this line each time you audit.

## 1. Environment

| Layer | Component | Version / note |
|---|---|---|
| Host | Windows + WSL2 | Ubuntu 22.04 |
| Language | Python | 3.10.12 |
| Packaging (in venv) | pip | 22.0.2 (old, see action 3) |
| Packaging (in venv) | setuptools | 59.6.0 (old, see action 3) |
| Source control | Git, GitHub | Check with `git --version` |
| Editor | VS Code + Python, Python Debugger, Python Environments, WSL extensions | Check the Extensions panel |
| CI | GitHub Actions | `ubuntu-latest`, `actions/checkout@v4`, `actions/setup-python@v5` |
| External services | GitHub REST API (Week 2), free LLM provider (Week 3) | Record provider and model here when chosen |

## 2. Direct dependencies (the five you installed)

| Package | Version | Role |
|---|---|---|
| fastapi | 0.162.5 | Web framework: routes, validation, Swagger docs |
| uvicorn (with `[standard]` extras) | 0.54.0 | Server that runs the app |
| httpx | 0.28.1 | HTTP client for calling GitHub |
| pydantic-settings | 2.15.0 | Reads `.env` into typed settings |
| pytest | 9.2.0 | Test runner (dev only) |

## 3. Dependency map

```mermaid
flowchart LR
  subgraph Direct
    FA["fastapi 0.162.5"]
    UV["uvicorn 0.54.0"]
    HX["httpx 0.28.1"]
    PS["pydantic-settings 2.15.0"]
    PT["pytest 9.2.0"]
  end
  FA --> ST["starlette 1.7.0"]
  FA --> PD["pydantic 2.14.3"]
  FA --> OT["opentelemetry-api 1.45.2"]
  FA --> TI["typing-inspection 0.4.5"]
  FA --> AD["annotated-doc 0.0.6"]
  ST --> AN["anyio 4.16.0"]
  HX --> AN
  HX --> HC["httpcore 1.0.9"]
  HX --> CE["certifi 2026.10.23"]
  HC --> H11["h11 0.16.0"]
  UV --> H11
  UV --> CL["click 8.5.1"]
  UV --> EX["extras: httptools, uvloop, websockets, PyYAML, python-dotenv"]
  UV --> WF["watchfiles 1.3.0"]
  WF --> AN
  PS --> PD
  PS --> DE["python-dotenv 1.2.4"]
  PD --> PC["pydantic_core 2.50.4"]
  PD --> AT["annotated-types 0.8.0"]
  PT --> PY["pluggy, iniconfig, packaging, Pygments"]
  AN --> ID["idna 3.20"]
  AN --> EG["exceptiongroup 1.3.1 (Python < 3.11 only)"]
```

## 4. Full inventory (31 packages in requirements.txt)

| Package | Version | Type | Required by |
|---|---|---|---|
| annotated-doc | 0.0.6 | transitive | fastapi |
| annotated-types | 0.8.0 | transitive | pydantic |
| anyio | 4.16.0 | transitive | starlette, httpx, watchfiles |
| certifi | 2026.10.23 | transitive | httpx, httpcore |
| click | 8.5.1 | transitive | uvicorn |
| exceptiongroup | 1.3.1 | transitive (backport) | anyio, pytest |
| fastapi | 0.162.5 | **direct** | |
| h11 | 0.16.0 | transitive | httpcore, uvicorn |
| httpcore | 1.0.9 | transitive | httpx |
| httptools | 0.9.0 | transitive (uvicorn extra) | uvicorn[standard] |
| httpx | 0.28.1 | **direct** | |
| idna | 3.20 | transitive | anyio, httpx |
| iniconfig | 2.3.1 | transitive (dev) | pytest |
| opentelemetry-api | 1.45.2 | transitive | fastapi |
| packaging | 26.3 | transitive | pytest |
| pluggy | 1.7.0 | transitive (dev) | pytest |
| pydantic | 2.14.3 | transitive | fastapi, pydantic-settings |
| pydantic-settings | 2.15.0 | **direct** | |
| pydantic_core | 2.50.4 | transitive | pydantic |
| Pygments | 2.21.0 | transitive (dev) | pytest |
| pytest | 9.2.0 | **direct** (dev) | |
| python-dotenv | 1.2.4 | transitive | pydantic-settings, uvicorn[standard] |
| PyYAML | 6.0.3 | transitive (uvicorn extra) | uvicorn[standard] |
| starlette | 1.7.0 | transitive | fastapi |
| tomli | 2.5.0 | transitive (backport) | pytest |
| typing-inspection | 0.4.5 | transitive | fastapi, pydantic, pydantic-settings |
| typing_extensions | 4.16.0 | transitive | most of the above |
| uvicorn | 0.54.0 | **direct** | |
| uvloop | 0.23.0 | transitive (uvicorn extra) | uvicorn[standard] |
| watchfiles | 1.3.0 | transitive (uvicorn extra) | uvicorn[standard] |
| websockets | 16.1.1 | transitive (uvicorn extra) | uvicorn[standard] |

Note: pipdeptree lists the `uvicorn[standard]` extras at the top level because it does not show extras. The "required by" column for those rows is inferred from the extras.

Installed in the venv but not in `requirements.txt`: pip, setuptools, pipdeptree 4.2.5 and the packages it pulled in (nab and its sub-packages, build, installer, pyproject_hooks, truststore, urllib3).

## 5. Blast radius: what to check if a package is flagged

| If this is vulnerable | It affects | Where it matters |
|---|---|---|
| starlette | fastapi | The web layer, so any request handling |
| pydantic / pydantic_core | fastapi, pydantic-settings | Input validation and settings |
| anyio | starlette, httpx, watchfiles | Async handling in the server and client |
| httpx / httpcore / h11 / certifi | GitHub calls (Week 2) | Outbound HTTPS requests |
| uvicorn, httptools, websockets | The running server | Network-facing code |
| PyYAML, python-dotenv | Config loading | Only if you parse untrusted files |
| pytest and its dependencies | Tests only | Not in production |

## 6. Actions found while building this list

1. **`requirements.txt` has drifted from the venv.** It pins `packaging==26.3`, but the venv has 26.4 (installing pipdeptree upgraded it). CI installs 26.3, which is fine for pytest, but the two environments now differ.
2. **Don't rerun `pip freeze > requirements.txt` in this venv.** It would now include pipdeptree and about 15 of its dependencies. Recreate the venv from `requirements.txt` to get back in sync, or keep audit tools in a separate venv or a `requirements-dev.txt`.
3. **pip 22.0.2 and setuptools 59.6.0 are old.** Upgrade pip inside the venv with `python -m pip install --upgrade pip`, then run `pip-audit` with no arguments. That scans the whole environment (including pip and setuptools), whereas `pip-audit -r requirements.txt` checks only the file.
4. **Run `pip-audit -r requirements.txt` and record the date at the top of this file.**
5. **Python 3.10 pulls in backports** (`exceptiongroup`, `tomli`) that a newer Python won't need. Moving to 3.11 or later shrinks the list.
6. **Optional, later:** split runtime dependencies (fastapi, uvicorn, httpx, pydantic-settings) from dev ones (pytest) into `requirements.txt` and `requirements-dev.txt`.

## 7. When a vulnerability is announced

1. Search this file for the package name. If it's not here, you're not affected.
2. Check its version against the advisory's fixed version.
3. Use the "Required by" column or `pipdeptree -r -p <package>` to find which direct dependency brought it in.
4. On a branch, upgrade that direct dependency (or the package itself), run `pytest` and `pip-audit`, and open a PR.
5. After merging, update the versions and the "Last audited" line in this file.
