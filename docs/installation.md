# Installation and compatibility

Choose the installation route that matches your agent host. Each skill is a complete folder containing SKILL.md, optional agents/openai.yaml metadata, and the referenced assets, scripts, and instructions.

## Skills CLI

The [official Skills CLI](https://github.com/vercel-labs/skills) supports interactive selection of skills and compatible agent hosts. Its documented minimum is Node.js 22.20, checked on 2026-12-09. Consult the current upstream requirements when installing.

```bash
npx skills add sherazkhanbaloch/muse-ai-animation-skills --list
npx skills add sherazkhanbaloch/muse-ai-animation-skills
npx skills add sherazkhanbaloch/muse-ai-animation-skills --skill muse-link-builder
```

Run these in the intended project and inspect the selected target before accepting installation. The CLI's host support determines how it installs files. The collection's agent guides remain useful task/role context; selecting a skill does not launch an unattended agent.

## Self-managed copy installation

Clone or download this repository, then use the [included installer](installer-reference.md). Python 3.10+ is required; the installer and validator need no third-party packages or network access. Use python3 in place of python if your environment requires it.

```bash
python scripts/install.py --group seo --list
python scripts/install.py --group seo --destination /path/to/my-agent/skills --dry-run
python scripts/install.py --group seo --destination /path/to/my-agent/skills
```

Replace the destination with a real path outside the repository, without parent-directory traversal components. Use the path documented by your runtime. The installer verifies the complete catalog and refuses modified destination folders. Back up local customizations before updating; it has no force-overwrite switch.

Manual copying is also possible: copy each complete selected skills/<name> folder to your host's documented location. Preserve relative resources. Load companions by their frontmatter names so an installation-specific directory layout does not break routing.

## Managed ChatGPT skills

Use the supported skill-management/import flow in your ChatGPT environment for managed personal skills. Make the complete chosen skill folder available to that flow and let it install/register the skill. The repository's copy helper does not write to managed personal-skill checkouts or update the Skills UI. Availability of import interfaces and connector capabilities depends on the host environment.

## Configure an agent

Open [agent entry points](../agents/README.md). Start with the corresponding director or Link Builder skill, then expose the relevant suite to the agent. Each guide supplies a reusable starting prompt, expected inputs, routing, outputs, and verification criteria. An entry-point Markdown file is configuration context; your agent application decides how to load it.

| Workload | Runtime capabilities to supply |
| --- | --- |
| Animation and film | Image/video generation or rendering, audio tools, editing, file persistence, and audiovisual inspection |
| SEO | Web research, authorized search/analytics data or exports, optional crawlers, and authorized implementation tools |
| Link building | Opportunity files, public business facts, supported browser/connectors, scoped account access, and public-page inspection |
| Customer support | Verified knowledge, appropriate channel read/draft/send tools, owner approval where required, shared case state, and handoff |
| Continuous work | An actual deployed scheduler/worker, persistent state, observable health, and authorized scope |

The operational helpers under individual skills have their own documented requirements. Most use the Python standard library. Muse Link Builder supports XLSX through openpyxl, or a faithful CSV export if that dependency is absent. Media tools and provider connectors are separate dependencies and are never installed by the copy helper.

## First-run checks

Confirm that the host discovers the chosen skills; open a referenced template; inspect the available tools/accounts; choose a private project destination; and state the actual action scope. Start with a bounded task and inspect its concrete output before expanding to a large production or campaign.

Keep credentials, customer messages, campaign files, generated media, and private evidence out of the public repository. The .gitignore rules help avoid common accidents but do not detect every sensitive file.
