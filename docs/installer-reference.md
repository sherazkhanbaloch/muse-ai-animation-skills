# Installer reference

The installer copies complete, checksum-verified skill folders into a directory that you explicitly choose for a self-managed AI agent. It requires Python 3.10 or newer and uses only the standard library. It does not download dependencies, contact services, execute skill scripts, provision accounts, or start background agents.

## Inspect the distribution

From the repository root:

```bash
python scripts/validate_catalog.py
python scripts/install.py --list
python scripts/install.py --group seo --list
```

Validation checks catalog membership, file inventory and SHA-256 hashes, skill names and descriptions, local resource links, icon paths, symlinks, and Python syntax. Python files are compiled in memory, never executed. This is a packaging check; it does not certify runtime integrations or external task outcomes.

## Install a bundle

Use the destination your agent runtime documents for locally managed skills. Supply a direct path outside the source checkout, without `..` components. Replace `/path/to/my-agent/skills` with your intended directory.

```bash
python scripts/install.py --group all --destination /path/to/my-agent/skills --dry-run
python scripts/install.py --group all --destination /path/to/my-agent/skills
```

To install one specialist group:

```bash
python scripts/install.py --group animation --destination /path/to/my-agent/skills --dry-run
python scripts/install.py --group animation --destination /path/to/my-agent/skills
python scripts/install.py --group seo --destination /path/to/my-agent/skills
python scripts/install.py --group support --destination /path/to/my-agent/skills
```

Available groups are `all`, `animation`, `seo`, and `support`. The default is `all`. Director workflows work best when their whole group is available.

## Select individual skills

```bash
python scripts/install.py --skill muse-link-builder --destination /path/to/my-agent/skills
python scripts/install.py --skill muse-seo-director --skill muse-seo-auditor --destination /path/to/my-agent/skills
```

`--skill` can be repeated. It cannot be combined with `--group`. Individual selection copies only the named skills; it does not automatically install companion skills mentioned in their instructions. Use the full relevant group if you want those specialists available.

## Existing installations and updates

The installer validates the whole distribution before changing the destination, then checks all selected destination folders. Identical installed folders are reported as `unchanged`. A differing folder, extra local file, or symlink causes a clear conflict before copying. There is no overwrite or force switch.

To update a modified installation, first back up or move its existing skill folders using your normal workflow, then install the selected bundle again. Keep user projects, customer data, campaigns, and credentials outside skill folders.

New folders are staged and checksum-checked before publication. An exclusive local lock prevents cooperating installer processes from writing simultaneously. If publication fails, the installer removes only its own newly created folders that still match the copied content; existing folders are preserved. Other software should not modify the destination during installation. If a process terminates abruptly, inspect any remaining `.muse-dot-install.lock` and `.muse-dot-stage-*` folder before removing them; confirm no installer is running first.

## Managed ChatGPT skills and other hosts

This copy installer does **not** install a skill into ChatGPT's managed personal-skill directory or update the Skills UI. It rejects any destination containing a `remote-skills` path component. Use your host's documented managed skill import/installation workflow for that environment, with the complete skill folder and its resources.

For other agents, consult that runtime's documented skill location and format support. Copying files makes them available on disk; loading them and providing browser, messaging, rendering, analytics, authentication, and scheduling tools remain the runtime's responsibilities. Do not assume installation grants action authority or activates a continuous worker.

## Command options

| Option | Purpose |
| --- | --- |
| `--destination PATH` | Explicit copy target; required except with `--list` |
| `--group all\|animation\|seo\|support` | Select one bundle; defaults to all |
| `--skill NAME` | Select one skill; repeat to select several |
| `--list` | Validate and list the selected skills without copying |
| `--dry-run` | Validate source and destination and report planned changes without writing |
| `--root PATH` | Select another extracted distribution root; defaults to the current script's repository |

Both tools return structured JSON on success and a readable error with exit code 2 on failure. Installation reports show selected, installed, unchanged, and would-install names. The installer refuses source-tree destinations, managed directories, traversal paths, and symlink destinations.

Run the offline packaging tests with:

```bash
python -B -m unittest discover -s tests -p 'test_packaging.py' -v
```
