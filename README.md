# Muse AI Animation Skills — Animated Film and Video Production

**AI animation skills for creating animated films and videos with AI agents.** This public skill pack gives Muse AI seven coordinated workflows for screenwriting, character design, storyboarding, 2D/3D animation, voiceovers, sound design, video editing, and final delivery. It includes reusable production templates and a Python project helper for consistent characters, exact shot timing, and resumable film projects.

Muse is the agent's name. These workflows do not depend on a public service named Muse or a proprietary Muse API. Rendering uses the image, video, speech, music, animation, and editing tools available to the agent.

**Explore:** [Included skills](#skills) · [Install](#install-the-skills) · [Example prompt](#start-an-animation-project) · [Project helper](#production-records-and-helper) · [Production rules](#shared-production-rules)

## Install the skills

### Install with the Skills CLI

Use Node.js **22.20 or newer** with npm, then run this command from your project directory. See the [current CLI requirements](https://github.com/vercel-labs/skills#install-a-skill):

```bash
npx skills add sherazkhanbaloch/muse-ai-animation-skills
```

Choose the skills and target agent in the installer's interactive prompts. To inspect the available skills first:

```bash
npx skills add sherazkhanbaloch/muse-ai-animation-skills --list
```

To select all seven skills while choosing the target agent interactively:

```bash
npx skills add sherazkhanbaloch/muse-ai-animation-skills --skill '*'
```

These commands follow the [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md). The pack uses the supported `skills/<name>/SKILL.md` layout. Installer support and media-generation capabilities depend on the chosen agent environment.

### Download or use a custom agent

You can also clone the repository or use GitHub's **Code → Download ZIP** option:

```bash
git clone https://github.com/sherazkhanbaloch/muse-ai-animation-skills.git
cd muse-ai-animation-skills
```

For a custom Muse agent, load the director's `SKILL.md` as production instructions and make the specialist instructions and referenced resources available by skill name. Preserve each complete skill folder so its templates, references, icons, and helper scripts remain accessible. The `agents/openai.yaml` files provide optional host metadata; other agents can use the Markdown instructions and bundled resources directly.

## Skills

| Skill | Responsibilities |
| --- | --- |
| [Muse Animation Director](skills/muse-animation-director/SKILL.md) | Coordinate the complete project, select a production route, manage dependencies, track state, and verify completion. Start here for a complete film. |
| [Muse Screenwriter](skills/muse-screenwriter/SKILL.md) | Develop stories, treatments, complete screenplays, dialogue, character arcs, scene timing, and story continuity. |
| [Muse Visual Development](skills/muse-visual-development/SKILL.md) | Define consistent characters, locations, props, style bibles, reference assets, and design versions. |
| [Muse Storyboard Artist](skills/muse-storyboard-artist/SKILL.md) | Plan shots, camera work, staging, continuity, panels, timing, and animatics. |
| [Muse Animator](skills/muse-animator/SKILL.md) | Produce and repair shots using available generative video, 2D, 3D, or compositing tools; review actual takes. |
| [Muse Sound Director](skills/muse-sound-director/SKILL.md) | Direct dialogue, character voices, pronunciation, music, effects, ambience, localization, and mixes. |
| [Muse Film Editor](skills/muse-film-editor/SKILL.md) | Conform media, assemble edits, create captions and variants, export films, and check actual outputs. |

Each skill contains a `SKILL.md`, agent metadata, and the references or reusable templates needed for that role. The director also includes a Python helper for project records and timing validation.

## Start an animation project

Use **Muse Animation Director** for a full production, or choose a specialist for a focused task. Discover specialists by the `name` in their frontmatter; avoid depending on installation-specific directory names.

Start a project with a brief such as:

> Muse AI, create a three-minute 2D animated short about a small robot repairing a child's kite. Use English dialogue, a warm family tone, 1920×1080 landscape framing, and 24 fps. Develop the complete story, consistent characters, storyboards, animation, soundtrack, captions, and final edit. Use the connected tools and authorized resources, preserve progress, and identify any missing production capability precisely.

For a feature or episode, specify the intended runtime, audience, premise, style, language, delivery format, and available resources. The director preserves that scope and organizes the work into sequences, scenes, and shots.

## Production records and helper

The helper requires **Python 3** and uses only the standard library. It manages production metadata, exact frame arithmetic, and file checks. Rendering and audiovisual review run through the agent's connected tools.

Initialize a project outside the installed skill folders:

```bash
python3 skills/muse-animation-director/scripts/film_manifest.py init projects/my-film \
  --title "My Animated Film" \
  --seconds 180 \
  --fps 24 \
  --language en
```

The command creates `production.json` and working folders for story, visuals, boards, shots, audio, editing, exports, and production records. It refuses to overwrite an existing manifest. Runtime and frame rate accept rational values, for example `--fps 24000/1001`; the target is aligned once to a whole number of frames.

Check a project record:

```bash
python3 skills/muse-animation-director/scripts/film_manifest.py validate projects/my-film/production.json
```

After defining the shot list, check its exact runtime:

```bash
python3 skills/muse-animation-director/scripts/film_manifest.py validate projects/my-film/production.json --timing
```

Export a shot sheet and inspect progress:

```bash
python3 skills/muse-animation-director/scripts/film_manifest.py shot-sheet projects/my-film/production.json \
  --output projects/my-film/production/shot-sheet.csv

python3 skills/muse-animation-director/scripts/film_manifest.py status projects/my-film/production.json
```

The shot-sheet command refuses to overwrite an existing CSV unless `--overwrite` is supplied.

Before delivering real finished media, run the stronger declared-state and file check:

```bash
python3 skills/muse-animation-director/scripts/film_manifest.py validate projects/my-film/production.json --delivery
```

Delivery validation checks locked shot selections, source coverage, actual nonempty paths, reviewed active audio, declared export specifications, and recorded QA. It does not decode, watch, or hear the film. Perform the media probe and audiovisual review described by the editor and sound skills before recording those checks as complete.

## Shared production rules

- Keep one authoritative `production.json`; let the director merge specialist sidecars sequentially.
- Preserve stable sequence, scene, shot, character, location, prop, asset, take, and audio IDs.
- Use integer frame positions and a rational frame rate. A shot's visible duration includes its transition participation; source handles are additional reserve footage.
- Calculate timeline length as the sum of shot durations minus incoming overlaps.
- Version designs, dialogue, selected takes, and edits. Rebuild only the outputs affected by an upstream change.
- Distinguish planned work, actual generated media, agent review, explicit user approval, and final delivery.
- Preserve job IDs and completed outputs so interrupted work can resume without duplicate submissions.

Read the complete [production contract](skills/muse-animation-director/references/production-contract.md) before adding fields or updating shared state. The [rendering adapters](skills/muse-animation-director/references/rendering-adapters.md) and [production scale guide](skills/muse-animation-director/references/production-scale.md) explain tool selection, long films, resource limits, and revisions.

## Templates and supported workflows

The pack includes creative briefs, screenplay and story-state templates, visual bibles, asset records, storyboard panels, shot recipes, capability records, dialogue and sound cue sheets, mix profiles, edit decision sheets, delivery profiles, and QA reports.

Workflows cover narrative shorts, feature films, episodes, explainers, advertisements, trailers, music videos, and social videos. Visual approaches include drawn or rigged 2D, 3D, anime, stop-motion-inspired work, motion graphics, and hybrids, subject to the tools and assets available for production.

When a required generator, renderer, audio tool, or editor is unavailable, Muse can complete the executable production package and record the exact missing dependency. Media outputs are reported as rendered only after real files exist and have received the relevant checks.

## Validation

The seven original skill packages were structurally validated. Development checks exercised a complete 60-second production handoff, an edit revision with overlapping transitions and insufficient source handles, and helper cases covering rational frame rates, exact timing, invalid records, unsafe paths, missing media, source coverage, and delivery declarations.

Keep production media, credentials, and local working projects outside the versioned skill pack. The repository's ignore rules exclude the example `projects/` directory and common Python/cache files.
