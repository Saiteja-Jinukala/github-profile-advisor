# OctoOptimizer 🐙
### Autonomous AI Multi-Agent System for GitHub Profile HR Analysis & Career Advice

[![CrewAI](https://img.shields.io/badge/Powered%20by-CrewAI-00ffff.svg)](https://crewai.com)
[![Python Version](https://img.shields.io/badge/Python-3.10%20%7C%203.11%20%7C%203.12-blue.svg)](https://www.python.org/downloads/)
[![UV Dependency Manager](https://img.shields.io/badge/Dependency%20Manager-UV-orange.svg)](https://docs.astral.sh/uv/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](https://opensource.org/licenses/MIT)

**OctoOptimizer** is a production-grade multi-agent AI system powered by [CrewAI](https://crewai.com). It automates the process of analyzing developer GitHub profiles from a technical recruiter's perspective and generating actionable, high-impact career advice. 

By utilizing a dedicated **GitHub API Tool** alongside web scraping capabilities, OctoOptimizer reviews code quality, repository structure, contribution frequency, and public presentation to help developers stand out to hiring managers and recruiters.

---

## 🏗️ Multi-Agent Architecture

The system orchestrates two specialized agents in a sequential pipeline to process profile analysis and deliver optimized feedback:

```mermaid
graph TD
    User([GitHub Username]) --> A[github_profile_analyzer]
    A -->|Fetches Profile & Repos via GitHub API & Scraper| B(Raw Profile Metrics & Repo Details)
    B --> C[career_development_advisor]
    C -->|Generates Strategic Improvement Plan| D[Final Output Reports]
    D --> E[profile_analysis_report.md]
    D --> F[improvement_plan.md]
    
    style A fill:#4F46E5,stroke:#312E81,stroke-width:2px,color:#fff
    style C fill:#0D9488,stroke:#115E59,stroke-width:2px,color:#fff
    style E fill:#1E293B,stroke:#0F172A,stroke-width:1px,color:#fff
    style F fill:#1E293B,stroke:#0F172A,stroke-width:1px,color:#fff
```

1. **GitHub Profile Analyzer Agent**: Evaluates profile completeness, technical stacks, repo organization, and coding standards. Uses public profile endpoints.
2. **Career Development Advisor Agent**: Takes the profile analysis and builds a prioritized checklist of quick wins, mid-term additions, and long-term positioning.

---

## ⚡ Quick Start

### 1. Prerequisites
- **Python**: Version `>= 3.10` and `< 3.14`
- **UV**: Fast Python package installer and manager. Install it via:
  ```bash
  pip install uv
  ```

### 2. Installation & Setup
Clone the repository and install all dependencies in a virtual environment automatically managed by `uv`:

```bash
# Install dependencies
uv sync
```

### 3. Environment Configuration
Create a `.env` file in the root of the project:

```env
# Required API key for Gemini LLM
GOOGLE_API_KEY=your_gemini_api_key_here

# Optional: Higher rate limit for GitHub API requests (recommended)
# Without a token, GitHub API is rate-limited to 60 requests/hour.
GITHUB_TOKEN=your_github_personal_access_token
```

---

## 🚀 Running the Project

To execute the optimizer, use one of the commands below:

| Execution Method | Command | Description |
| :--- | :--- | :--- |
| **Interactive CLI (Recommended)** | `uv run run_crew` | Prompts you to enter a username in the console. |
| **Direct Script Execution** | `uv run run_crew <username>` | Immediately analyzes the specified GitHub username. |
| **CrewAI Tool runner** | `crewai run` | Default entry point runner. |

*The reports will be written dynamically based on the tasks output configuration.*

---

## ⚙️ How it Works & Customization

The system is highly modular:
- **Agents**: Configured in `src/github_profile_hr_optimizer/config/agents.yaml`. Define agent goals and backstories.
- **Tasks**: Configured in `src/github_profile_hr_optimizer/config/tasks.yaml`. Adjust task deliverables or expected outputs.
- **LLM Settings**: Agents default to `gemini-2.5-flash` for rapid and low-latency reasoning. You can change the model in `src/github_profile_hr_optimizer/crew.py`.

---

## 🤝 Contribution & License
Contributions are welcome! Feel free to open issues or submit pull requests. This project is licensed under the [MIT License](LICENSE).
