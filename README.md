<div align="center">

<!-- Banner coming soon: <img src="assets/banner.svg" alt="AI Release Radar — Every new version of the AI tools developers use" width="100%"> -->

# 📡 AI Release Radar

**Every new release of the AI tools developers actually use: coding agents, SDKs, agent frameworks, MCP and local models.**

Tracked automatically from official GitHub releases. No hype, just versions.

[![Update releases](https://github.com/asvpxvivien/AIReleaseRadar/actions/workflows/update-releases.yml/badge.svg)](https://github.com/asvpxvivien/AIReleaseRadar/actions/workflows/update-releases.yml)
[![Last commit](https://img.shields.io/github/last-commit/asvpxvivien/AIReleaseRadar?label=last%20update)](https://github.com/asvpxvivien/AIReleaseRadar/commits)
[![Stars](https://img.shields.io/github/stars/asvpxvivien/AIReleaseRadar?style=flat&logo=github)](https://github.com/asvpxvivien/AIReleaseRadar/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue)](LICENSE)
[![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](#-contributing)

![Coding Agents](https://img.shields.io/badge/Coding%20Agents-8A2BE2?style=for-the-badge&logo=githubcopilot&logoColor=white)
![SDKs](https://img.shields.io/badge/AI%20SDKs-0A66C2?style=for-the-badge&logo=python&logoColor=white)
![MCP](https://img.shields.io/badge/MCP-111111?style=for-the-badge&logo=anthropic&logoColor=white)
![Local Models](https://img.shields.io/badge/Local%20Models-FF6F00?style=for-the-badge&logo=huggingface&logoColor=white)

</div>

---

## 📖 Table of Contents

- [About](#-about)
- [How It Works](#%EF%B8%8F-how-it-works)
- [Latest Releases](#-latest-releases)
- [Release Archive](#-release-archive)
- [What We Track](#-what-we-track)
- [Official Changelogs](#-official-changelogs)
- [Stay Up to Date](#-stay-up-to-date)
- [Contributing](#-contributing)
- [Related Projects](#-related-projects)
- [License](#-license)

## 💡 About

**AI Release Radar** is a public, automatically updated changelog of the AI tools developers rely on every day.

AI tooling moves fast: a coding agent can ship several versions a week, SDKs change their APIs, and new MCP features land constantly. Keeping up means checking dozens of GitHub pages by hand.

This repository does it for you:

- **One place** to see the latest version of every major AI developer tool
- **Official sources only**: every entry comes from the project's own GitHub releases
- **A full history** of every release, organized by month
- **Free and open**: no API key, no tracking, no newsletter sign-up

The goal is simple: **know what shipped this week in one glance, then jump straight to the release notes.**

## ⚙️ How It Works

1. The projects to follow are listed in [`sources/repos.json`](sources/repos.json).
2. A [GitHub Actions workflow](.github/workflows/update-releases.yml) runs **twice a day** and asks the GitHub API for the recent releases of each project.
3. A small [Python script](scripts/update_releases.py) (standard library only) skips drafts and pre-releases (alpha, beta, rc, nightly…), keeps only the relevant package in monorepos, and removes duplicates.
4. The **Latest Releases** section below and the [release archive](archive/README.md) are regenerated, and a commit is pushed only if something changed.

Want to run it yourself? `python scripts/update_releases.py` (set `GITHUB_TOKEN` for a higher API rate limit).

## 🚀 Latest Releases

The latest version of each tracked project, refreshed automatically.

<!-- RELEASES-START -->
_🆕 = released in the last 7 days. Dates are UTC._

### 🤖 Coding Agents

| Project | Version | Released |
| --- | --- | --- |
| [Cline](https://github.com/cline/cline) | [`v4.1.28`](https://github.com/cline/cline/releases/tag/v4.1.28) 🆕 | 2026-11-26 |
| [Claude Code](https://github.com/anthropics/claude-code) | [`v2.1.332`](https://github.com/anthropics/claude-code/releases/tag/v2.1.332) 🆕 | 2026-11-25 |
| [OpenAI Codex CLI](https://github.com/openai/codex) | [`v0.172.0`](https://github.com/openai/codex/releases/tag/rust-v0.172.0) 🆕 | 2026-11-24 |
| [Gemini CLI](https://github.com/google-gemini/gemini-cli) | [`v0.71.1`](https://github.com/google-gemini/gemini-cli/releases/tag/v0.71.1) 🆕 | 2026-11-24 |
| [Continue (VS Code)](https://github.com/continuedev/continue) | [`v2.0.0-vscode`](https://github.com/continuedev/continue/releases/tag/v2.0.0-vscode) | 2026-06-19 |
| [Aider](https://github.com/Aider-AI/aider) | [`v0.86.0`](https://github.com/Aider-AI/aider/releases/tag/v0.86.0) | 2025-08-09 |

### 🧰 AI SDKs

| Project | Version | Released |
| --- | --- | --- |
| [Vercel AI SDK](https://github.com/vercel/ai) | [`v7.0.184`](https://github.com/vercel/ai/releases/tag/ai%407.0.184) 🆕 | 2026-11-27 |
| [OpenAI Node SDK](https://github.com/openai/openai-node) | [`v7.65.0`](https://github.com/openai/openai-node/releases/tag/v7.65.0) 🆕 | 2026-11-26 |
| [OpenAI Python SDK](https://github.com/openai/openai-python) | [`v3.60.0`](https://github.com/openai/openai-python/releases/tag/v3.60.0) 🆕 | 2026-11-26 |
| [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python) | [`v2.14.0`](https://github.com/anthropics/anthropic-sdk-python/releases/tag/v2.14.0) 🆕 | 2026-11-24 |
| [Anthropic TypeScript SDK](https://github.com/anthropics/anthropic-sdk-typescript) | [`v1.14.0`](https://github.com/anthropics/anthropic-sdk-typescript/releases/tag/sdk-v1.14.0) 🆕 | 2026-11-24 |
| [Google Gen AI Python SDK](https://github.com/googleapis/python-genai) | [`v3.6.1`](https://github.com/googleapis/python-genai/releases/tag/v3.6.1) | 2026-11-18 |

### 🔗 Agents & MCP

| Project | Version | Released |
| --- | --- | --- |
| [Pydantic AI](https://github.com/pydantic/pydantic-ai) | [`v2.77.0`](https://github.com/pydantic/pydantic-ai/releases/tag/v2.77.0) 🆕 | 2026-11-27 |
| [CrewAI](https://github.com/crewAIInc/crewAI) | [`v1.15.45`](https://github.com/crewAIInc/crewAI/releases/tag/1.15.45) 🆕 | 2026-11-24 |
| [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) | [`v0.26.0`](https://github.com/openai/openai-agents-python/releases/tag/v0.26.0) 🆕 | 2026-11-24 |
| [LangGraph](https://github.com/langchain-ai/langgraph) | [`v1.2.24`](https://github.com/langchain-ai/langgraph/releases/tag/1.2.24) | 2026-11-20 |
| [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) | [`v2.4.0`](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) | 2026-10-23 |
| [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) | [`v2.3.0`](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) | 2026-10-02 |

### 🦙 Local & Open Models

| Project | Version | Released |
| --- | --- | --- |
| [llama.cpp](https://github.com/ggml-org/llama.cpp) | [`v1.1.0`](https://github.com/ggml-org/llama.cpp/releases/tag/v1.1.0) 🆕 | 2026-11-26 |
| [Ollama](https://github.com/ollama/ollama) | [`v0.40.19`](https://github.com/ollama/ollama/releases/tag/v0.40.19) 🆕 | 2026-11-26 |
| [MLX](https://github.com/ml-explore/mlx) | [`v0.32.5`](https://github.com/ml-explore/mlx/releases/tag/v0.32.5) 🆕 | 2026-11-25 |
| [Transformers](https://github.com/huggingface/transformers) | [`v5.24.1`](https://github.com/huggingface/transformers/releases/tag/v5.24.1) 🆕 | 2026-11-24 |
| [vLLM](https://github.com/vllm-project/vllm) | [`v0.34.0`](https://github.com/vllm-project/vllm/releases/tag/v0.34.0) | 2026-11-16 |
<!-- RELEASES-END -->

## 📚 Release Archive

Every detected release is kept in the [**release archive**](archive/README.md), organized by month and category. Nothing gets lost when the table above is refreshed.

## 🎯 What We Track

| Category | Examples |
| --- | --- |
| 🤖 **Coding Agents** | Claude Code, OpenAI Codex CLI, Gemini CLI, Cline, Continue, Aider |
| 🧰 **AI SDKs** | Anthropic SDKs (Python, TypeScript), OpenAI SDKs (Python, Node), Google Gen AI SDK, Vercel AI SDK |
| 🔗 **Agents & MCP** | MCP SDKs (Python, TypeScript), LangGraph, OpenAI Agents SDK, CrewAI, Pydantic AI |
| 🦙 **Local & Open Models** | Ollama, llama.cpp, Transformers, vLLM, MLX |

The full, always-current list lives in [`sources/repos.json`](sources/repos.json).

## 📝 Official Changelogs

Some products publish release notes outside GitHub. These are the official pages to bookmark:

- [Claude Code Documentation](https://docs.anthropic.com/en/docs/claude-code/overview): Anthropic's agentic coding tool
- [Claude Code Changelog](https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md): detailed changes for every version
- [OpenAI Changelog](https://platform.openai.com/docs/changelog): OpenAI API updates
- [Gemini API Changelog](https://ai.google.dev/gemini-api/docs/changelog): Google Gemini API updates
- [Model Context Protocol](https://modelcontextprotocol.io/): the MCP specification and docs
- [Hugging Face Blog](https://huggingface.co/blog): open-source model and library announcements

## 🔔 Stay Up to Date

- **Watch this repository** (`Watch → Custom → Releases`) or star it to follow the changes.
- **Subscribe to a single project's releases** with any RSS reader: `https://github.com/<owner>/<repo>/releases.atom`.

## 🤝 Contributing

Contributions are welcome! If an important AI developer tool is missing, open an issue or submit a pull request.

**To add a project**, add an entry to [`sources/repos.json`](sources/repos.json):

```json
{ "name": "Project Name", "repo": "owner/repo", "category": "Coding Agents", "enabled": true }
```

Available categories: `Coding Agents`, `AI SDKs`, `Agents & MCP`, `Local & Open Models`.

Optional fields:

- `"tag_pattern"`: a regular expression the release tag must match, useful for monorepos that release many packages (for example `"^ai@"` for the Vercel AI SDK).
- `"include_prereleases"`: set to `true` to also track alpha, beta and release-candidate versions (default `false`).
- `"latest_only"`: set to `true` to only read the release the maintainers marked as "Latest", for projects whose release list is flooded by automated builds (for example llama.cpp).

Please make sure the project:

- Is useful to developers building with or using AI
- Publishes its versions as **GitHub releases** (not only tags)
- Is open source or officially maintained by its vendor
- Is actively maintained

> Please do not edit the content between the `RELEASES-START` and `RELEASES-END` markers: it is generated automatically.

## 🔗 Related Projects

- [**MobileDevWeekly**](https://github.com/asvpxvivien/MobileDevWeekly-): a curated news hub for mobile developers (Flutter, Dart, Android, iOS, AI).
- **On-Device AI for Mobile** _(coming soon)_: everything you need to run AI directly on Android and iOS.

## 📄 License

This project is licensed under the [MIT License](LICENSE).

<div align="center">

⭐ If this radar saves you time, consider giving it a star!

</div>
