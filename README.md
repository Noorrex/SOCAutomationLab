# SOC Automation Lab

A Python-based SOC automation lab for analysing security events, detecting suspicious activity, integrating threat intelligence, and automating incident response workflows.

## Project Goals

* Analyse security logs
* Detect suspicious activity
* Integrate threat intelligence sources
* Automate incident response workflows
* Develop practical defensive security engineering skills

## Planned Technologies

* Python
* REST APIs
* Docker
* GitHub Actions
* Security monitoring tools
* Threat intelligence platforms

## Development Progress

### Phase 1 — Foundation [Complete]

* [x] Repository setup
* [x] Project structure created
* [x] Git version control configured
* [x] Development environment prepared

### Phase 2 — Security Event Analysis [Complete]

* [x] Log ingestion module
* [x] Security event parsing
* [x] Suspicious activity detection
* [x] Security alert generation
* [x] JSON alert reporting
* [x] Automated tests for detection and alerting

### Phase 3 — Threat Intelligence Integration

- [x] External threat intelligence API
- [x] IP reputation checks
- [x] API error handling
- [x] Automated threat intelligence tests
- [ ] Event enrichment

### Phase 4 — Automation & Deployment

* [ ] Incident reporting
* [ ] Docker deployment
* [ ] CI/CD pipeline

## Repository Structure

```text
SOCAutomationLab/

├── src/ # Application source code
├── tests/ # Automated tests
├── logs/ # Sample security logs
├── reports/ # Generated reports
├── docs/ # Documentation
├── screenshots/ # Project visuals

├── Dockerfile
├── requirements.txt
└── README.md
```

## Status

Phase 2 is complete and Phase 3 is currently in development.

The project currently provides a Python-based security event analysis engine capable of ingesting and parsing security logs, detecting repeated failed login attempts, generating security alerts, storing alert history as JSON reports, and querying GreyNoise for threat intelligence.

The threat intelligence module includes API timeout handling, HTTP error handling, 404 handling, and automated tests.

The next stage is to integrate threat intelligence directly into security alerts through event enrichment.