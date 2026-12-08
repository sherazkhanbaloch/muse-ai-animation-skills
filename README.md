# Muse & Dot AI Skills and Agents

**33 reusable AI agent skills for animated films, video production, complete SEO, backlink campaigns, and customer support.** Build Muse workflows for screenwriting, animation, editing, on-page and technical SEO, AEO/GEO, programmatic SEO, and link building. Configure Dot for website-grounded support across WhatsApp, Tawk.to, and Outlook, with mobile, desktop, and browser handoffs.

This repository began as the Muse animation pack and now hosts the combined Muse and Dot collection. Muse and Dot are agent roles that use the tools available in your chosen environment.

**Explore:** [Skill catalog](CATALOG.md) · [Agent entry points](agents/README.md) · [Install](#installation) · [Combined workflows](docs/workflows.md) · [Contribute](CONTRIBUTING.md)

## What is included

| Suite | Skills | Coverage | Start here |
| --- | ---: | --- | --- |
| Muse animation | 7 | Story, screenplay, character design, visual development, storyboards, animation, voices, sound, editing, and film delivery | [Animation Agent](agents/muse-animation-agent.md) |
| Muse SEO | 19 | Keyword research, content, on-page, technical, performance, structured data, AEO/GEO, programmatic, off-page, local, ecommerce, international, media, analytics, migrations, recovery, audits, and orchestration | [SEO Agent](agents/muse-seo-agent.md) |
| Muse Link Builder | Included in SEO | Backlink-file import, prospect qualification, authorized submissions, outreach preparation, resumable action queues, and public-placement evidence | [Link Builder Agent](agents/muse-link-builder-agent.md) |
| Dot customer support | 7 | Shared product knowledge, owner approval, regular and business WhatsApp, Tawk.to live support, Outlook drafts, and cross-device operations | [Support Agent](agents/dot-support-agent.md) |

The distribution contains **33 complete skill folders** and **four agent configuration guides**. Agent guides provide starting prompts, routing, inputs, outputs, and completion criteria. Your runtime supplies tools, accounts, authentication, persistence, and any background worker.

## Installation

### Skills CLI

The [Skills CLI](https://github.com/vercel-labs/skills#install-a-skill) currently requires **Node.js 22.20 or newer** with npm. From your project directory, inspect or install the collection:

```bash
npx skills add sherazkhanbaloch/muse-ai-animation-skills --list
npx skills add sherazkhanbaloch/muse-ai-animation-skills
```

Choose the skills and supported target agent in the interactive prompts. To select Muse Link Builder explicitly:

```bash
npx skills add sherazkhanbaloch/muse-ai-animation-skills --skill muse-link-builder
```

See the [official CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for current options and supported agents. Installing instructions does not provision the services used by those instructions.

### Included Python installer

Clone the repository and inspect the catalog. The packaging tools require **Python 3.10+** and use the standard library:

```bash
git clone https://github.com/sherazkhanbaloch/muse-ai-animation-skills.git
cd muse-ai-animation-skills
python scripts/validate_catalog.py
python scripts/install.py --list
```

Choose a skill directory documented by your self-managed agent runtime. Replace the destination below with an actual absolute path outside this repository:

```bash
python scripts/install.py --group all --destination /path/to/my-agent/skills --dry-run
python scripts/install.py --group all --destination /path/to/my-agent/skills
```

Select `animation`, `seo`, or `support` instead of `all`, or use repeatable `--skill` options. The installer copies complete folders, verifies catalog checksums, preserves identical installations, and refuses conflicting files. It performs no external service actions.

For ChatGPT's managed personal skills, use the host's supported skill-management workflow with the complete folders. The copy installer is for self-managed directories and does not register skills in ChatGPT's Skills UI. See [installation and compatibility](docs/installation.md) and [installer reference](docs/installer-reference.md).

## Start an agent

Load an [agent guide](agents/README.md), make its corresponding skill suite available, and supply your real task and available tools. Preserve every skill's referenced templates, scripts, and references.

### Animated films and videos

> Use muse-animation-director to create a three-minute animated short about a small robot repairing a kite. Use a warm family tone, English dialogue, 1920×1080 framing, and 24 fps. Develop the screenplay, consistent characters, storyboards, animation, soundtrack, captions, and final edit. Save progress and identify any missing production capability precisely.

### Complete SEO program

> Use muse-seo-director to assess https://example.com for technical, content, on-page, off-page, AEO/GEO, and programmatic SEO opportunities. Start from the exports and access I provide. Produce evidence, priorities, reviewable changes, acceptance checks, and a practical implementation plan.

### Backlink-file campaign

> Use muse-link-builder to process my attached backlink opportunity file for https://example.com. Check relevance and existing placements, prepare accurate content, execute actions within my campaign scope, and save a resumable queue. Keep outreach as drafts unless sending is explicitly authorized. Report public links separately from submissions and moderation.

### Customer support

> Use dot-support-director to build support knowledge from my approved website and review the connected customer channels. Prepare grounded replies, apply the existing WhatsApp and Tawk.to authority, and save Outlook replies as unsent drafts. Keep case state consistent across the supported mobile, desktop, and browser paths.

Replace example domains and supply the business facts, production brief, campaign scope, or channel configuration needed for the task.

## Persistent projects and verification

The collection includes production manifests, SEO project records, backlink campaign queues, review templates, and deterministic helpers. Keep projects and customer data outside the skill folders and this public repository.

- **Animation:** retain stable shot/asset IDs, exact frame timing, selected takes, audio, exports, and actual media-review evidence.
- **SEO:** retain source dates, scope, observed findings, implementation decisions, acceptance checks, and measured outcomes.
- **Link building:** preserve imported rows, duplicates, exact action payloads, receipts, uncertain attempts, moderation, and dated public-link evidence.
- **Support:** preserve account/channel identity, grounded facts, exact reply approvals, draft IDs, delivery receipts, and human handoffs.

A prepared draft, attempted action, provider receipt, and verified outcome remain distinct. Live rendering, publishing, messages, and monitoring use real authorized tools. Continuous work requires a configured scheduler or running worker. Outlook remains a draft workflow in this collection; the channel-specific skills define WhatsApp and Tawk.to authorization.

## Repository layout

| Path | Contents |
| --- | --- |
| [skills/](skills/) | All 33 complete, portable skill folders |
| [agents/](agents/) | Four agent entry points and shared setup guidance |
| [CATALOG.md](CATALOG.md) | Browseable skill descriptions and direct links |
| [catalog.json](catalog.json) | Machine-readable groups, inventory, and SHA-256 checksums |
| [docs/](docs/) | Installation, compatibility, and cross-agent workflows |
| [scripts/](scripts/) | Offline distribution validator and selective installer |
| [tests/](tests/) | Packaging tests for selection, integrity, conflicts, and recovery |

## Validation and maintenance

The initial combined release preserves all **271 source skill files**. All 33 source packages passed structural validation. The packaging validator checks catalog membership, file hashes, relative resources, icon paths, and Python syntax. The installer has offline tests for selective installation, no-op reinstall, conflicts, unsafe paths, tampering, and rollback.

Run the checks before contributing:

```bash
python scripts/validate_catalog.py
python -B -m unittest discover -s tests -p 'test_packaging.py' -v
```

Packaging validation establishes distribution integrity. Service access and task outcomes require the checks in each skill. Provider features and policies can change; consult the primary sources linked in the relevant skill before acting.

## License

The repository's authored code, instructions, and templates are available under the [MIT License](LICENSE). External services, linked documentation, models, media, and third-party assets retain their own terms. No credentials, customer records, or generated client projects belong in this distribution.
