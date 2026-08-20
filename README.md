# SOC Automation Lab

A Python-based SOC automation lab for analysing security events, detecting suspicious activity, integrating threat intelligence, and automating incident response workflows.

## Project Goals

- Analyse security logs
- Detect suspicious activity
- Integrate threat intelligence sources
- Automate incident response workflows
- Develop practical defensive security engineering skills

## Architecture

    Security Logs
         ↓
    Log Ingestion
         ↓
    Event Parsing
         ↓
    Failed Login Detection
         ↓
    Threat Intelligence Lookup
         ↓
    Alert Generation
         ↓
    JSON Reporting

## Planned Technologies

- Python
- REST APIs
- Docker
- GitHub Actions
- Security monitoring tools
- Threat intelligence platforms

## Development Progress

### Phase 1 — Foundation [Complete]

- [x] Repository setup
- [x] Project structure created
- [x] Git version control configured
- [x] Development environment prepared

### Phase 2 — Security Event Analysis [Complete]

- [x] Log ingestion module
- [x] Security event parsing
- [x] Suspicious activity detection
- [x] Security alert generation
- [x] JSON alert reporting
- [x] Automated tests for detection and alerting

### Phase 3 — Threat Intelligence Integration [Complete]

- [x] External threat intelligence API
- [x] IP reputation checks
- [x] API error handling
- [x] Automated threat intelligence tests
- [x] Event enrichment

### Phase 4 — Automation & Deployment

- [ ] Incident reporting
- [ ] Docker deployment
- [x] CI/CD pipeline

## Repository Structure

    SOCAutomationLab/
    ├── .github/
    │   └── workflows/
    │       └── test.yml
    ├── src/
    ├── tests/
    ├── logs/
    ├── reports/
    ├── docs/
    ├── screenshots/
    ├── Dockerfile
    ├── requirements.txt
    └── README.md

## Testing & CI

The project uses pytest for automated testing.

GitHub Actions automatically:

1. Sets up Python 3.13
2. Installs project dependencies
3. Runs the automated test suite

The test suite currently contains 8 tests covering detection, alert generation, reporting, threat intelligence, and API failure handling.

## Demo

### Automated Tests

![Automated tests passing](screenshots/tests_passing.png)

### Security Alert Generation

![Security alert output](screenshots/security_alert.png) 

## Status

Phase 3 is complete and Phase 4 is in progress.

The project currently provides a Python-based SOC automation pipeline capable of ingesting security logs, detecting repeated failed login attempts, generating alerts, querying GreyNoise for threat intelligence, enriching alerts, and storing the results as JSON reports.

GitHub Actions automatically validates the project by running the test suite on pushes and pull requests.

Docker configuration has been created, but container deployment remains pending because Docker Desktop currently requires virtualization support on the development machine.