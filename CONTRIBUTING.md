# Contributing

Contribute a focused improvement to a skill, agent guide, template, or packaging tool. Describe the concrete problem, the changed behavior, and the evidence used to verify it.

## Keep skills portable

- Preserve each skill's frontmatter name and complete referenced resources.
- Use relative paths inside the distribution and resolve companion skills by name at runtime.
- Keep provider-specific behavior linked to current primary documentation.
- State tool requirements and distinguish preparation from actual external action and verification.
- Preserve established account, channel, approval, evidence, and recovery behavior.
- Keep real credentials, customer records, private campaign data, and internal installation IDs out of contributions.

## Update the catalog

When changing a file under skills/, update its corresponding SHA-256 entry and file inventory in catalog.json. Maintain exactly one group membership for each skill. Keep groups, names, and paths consistent with CATALOG.md and the agent guides. Changes to root documentation and packaging tools do not require skill-file hash changes.

## Verify a contribution

```bash
python scripts/validate_catalog.py
python -B -m unittest discover -s tests -p 'test_packaging.py' -v
```

Run affected operational helpers on realistic local fixtures when their behavior changes. Keep network calls, publication, paid operations, and customer messages out of packaging tests. Record untested integrations accurately. A passed local test is not evidence of a live placement, indexed page, sent reply, or rendered film.

For pull requests, include the affected files, why the change is needed, how behavior changes, relevant primary sources, and meaningful verification. The project uses the MIT License; contribute only material you have permission to share under the repository's terms.
