# 🌱 GreenSquare

**An automated GitHub activity logging project built with Python and GitHub Actions.**

GreenSquare periodically records automated repository activity, maintains timestamped logs, and generates SHA-256 fingerprints for individual activity entries.

> **Transparency notice:** GreenSquare generates automated commits. These commits represent software-generated activity records, not proof of personal coding or development work.

[![Python](https://img.shields.io/badge/Python-3.12-blue)](https://www.python.org/)
[![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-Automation-blueviolet)](https://github.com/features/actions)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

## 📌 Problem Statement

Maintaining recurring repository activity logs manually can be repetitive and time-consuming.

GreenSquare explores how Python and GitHub Actions can automate this process by executing scheduled tasks, recording timestamps, generating integrity fingerprints, and committing updated logs.

The project demonstrates workflow automation and activity tracking without misrepresenting automated activity as human development work.

## 🎯 Objectives

- Automate recurring repository activity logging.
- Maintain timestamped activity records.
- Generate SHA-256 fingerprints for log entries.
- Integrate Python scripts with GitHub Actions.
- Demonstrate scheduled and manually triggered workflows.
- Maintain transparent records of automated activity.

## 🏗️ System Architecture

GreenSquare follows a simple automation pipeline:

```mermaid
flowchart TD
    A[GitHub Actions Trigger] --> B[Checkout Repository]
    B --> C[Set Up Python]
    C --> D[Load config.json]
    D --> E[Run Python Scheduler]
    E --> F[Generate UTC Timestamp]
    F --> G[Generate SHA-256 Fingerprint]
    G --> H[Append to activity.md]
    H --> I[Git Add and Commit]
    I --> J[Push Updated Log]
```

### Component Responsibilities

| Component | Responsibility |
|---|---|
| GitHub Actions | Executes scheduled or manual workflows |
| `config.json` | Stores automation settings |
| `scheduler.py` | Generates activity records |
| SHA-256 | Generates fingerprints for log entries |
| `activity.md` | Stores automated activity history |
| Git | Tracks and commits log changes |

## ✨ Features

### Implemented

- **Scheduled automation:** Executes through GitHub Actions.
- **Manual execution:** Supports manual workflow triggering.
- **Configuration management:** Reads settings from JSON.
- **Timestamped logging:** Records activity using UTC timestamps.
- **SHA-256 fingerprinting:** Generates a fingerprint for each activity entry.
- **Automated commits:** Commits updated activity logs to the repository.
- **Automation disclosure:** Identifies records as automated activity.

### Planned

- Activity history dashboard.
- SHA-256 verification utility.
- Unit testing.
- Improved error handling.
- Execution reporting.
- More flexible scheduling options.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Automation logic |
| GitHub Actions | Workflow scheduling and execution |
| Git | Version control and automated commits |
| JSON | Configuration management |
| SHA-256 | Activity fingerprint generation |
| Markdown | Activity log storage |

## 📁 Project Structure

```text
GreenSquare/
│
├── .github/
│   └── workflows/
│       └── green-square.yml
│
├── greensquare/
│   └── scheduler.py
│
├── logs/
│   └── activity.md
│
├── config.json
├── .gitignore
├── LICENSE
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sirikolajahnavisrividya/GreenSquare.git
cd GreenSquare
```

### 2. Set up Python

Install Python 3.12 or later.

Run the scheduler locally from the repository root:

```bash
python -m greensquare.scheduler
```

The project currently uses Python standard-library modules and does not require external Python packages.

### 3. Configure GitHub Actions

1. Open your repository's **Settings**.
2. Navigate to **Actions → General**.
3. Enable GitHub Actions.
4. Under Workflow permissions, select **Read and write permissions**.
5. Save the settings.

### 4. Configure repository secrets

Navigate to:

**Settings → Secrets and variables → Actions**

Create these repository secrets:

| Secret | Purpose |
|---|---|
| `GS_AUTHOR_NAME` | Git commit author name |
| `GS_AUTHOR_EMAIL` | Git commit author email |

Use an email associated with your GitHub account if you want eligible commits to be attributed to your profile.

Never publish secret values in source code or documentation.

### 5. Run the workflow

1. Open the repository's **Actions** tab.
2. Select **GreenSquare Activity Scheduler**.
3. Click **Run workflow**.
4. Select the `main` branch.
5. Confirm the workflow execution.

The workflow can also execute automatically according to its configured schedule.

## 🔧 Configuration

GreenSquare uses `config.json` to store its settings.

Example:

```json
{
  "project_name": "GreenSquare",
  "version": "1.0.0",
  "enabled": true,
  "timezone": "Asia/Kolkata",
  "schedule": "daily",
  "activity_type": "automated_log",
  "disclose_automation": true,
  "hash_algorithm": "SHA-256"
}
```

| Setting | Description |
|---|---|
| `project_name` | Project identifier |
| `version` | Configuration version |
| `enabled` | Enables or disables the scheduler |
| `timezone` | Configured timezone |
| `schedule` | Describes the intended schedule |
| `activity_type` | Type of activity being recorded |
| `disclose_automation` | Documents automation disclosure preference |
| `hash_algorithm` | Configured fingerprint algorithm |

**Current implementation note:** The scheduler currently uses UTC timestamps and SHA-256 directly in Python. The timezone, schedule, and hash algorithm fields are stored in configuration but are not all dynamically interpreted by the scheduler.

## 🔄 How It Works

1. GitHub Actions starts the workflow through a scheduled or manual trigger.
2. The repository is checked out.
3. Python 3.12 is configured.
4. The scheduler loads `config.json`.
5. The scheduler checks whether automation is enabled.
6. A UTC timestamp is generated.
7. A SHA-256 fingerprint is calculated from the activity message.
8. The activity record and fingerprint are appended to `logs/activity.md`.
9. Git stages the updated log.
10. If changes exist, Git creates and pushes an automated commit.

## 📄 Sample Output

Example of an automatically generated record:

```text
- 2026-12-14T13:46:24.901337+00:00 | GreenSquare automated activity log
  SHA-256: `example_sha256_fingerprint`
```

The fingerprint above is illustrative, not an actual verification value.

## 🔐 Security and Integrity

GreenSquare uses SHA-256 to generate a fingerprint of each activity message.

This can help detect changes when the fingerprint is independently recomputed and compared with a trusted reference.

However, storing a fingerprint beside the original activity record does not independently establish authenticity or prevent tampering.

GitHub repository secrets are used for commit identity configuration. They should never be hardcoded or exposed publicly.

## ⚠️ Limitations

- GitHub Actions scheduled workflows may be delayed or skipped.
- GitHub determines contribution graph eligibility.
- Automated commits do not represent genuine human development work.
- SHA-256 fingerprints alone do not provide a complete audit or security system.
- GreenSquare does not guarantee GitHub contribution squares.
- The configured timezone and schedule are not yet dynamically interpreted by the scheduler.
- The project is an experimental automation tool, not a production-grade audit platform.

## 📢 Automated Activity Disclosure

GreenSquare creates automated repository activity records using GitHub Actions. These commits are generated by software and should not be interpreted as evidence of personal coding or development work.

## 🚀 Future Enhancements

- Interactive activity history dashboard.
- Configurable scheduling options.
- SHA-256 verification utility.
- Automated unit testing.
- Improved error handling and logging.
- Workflow execution reports.
- Better configuration validation.

## 🤝 Contributing

Contributions and suggestions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Make your changes.
4. Test your changes.
5. Submit a pull request with a clear description.

Please preserve the project's automated activity disclosure.

## 📜 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

**Developed as a Python and GitHub Actions automation project.**
