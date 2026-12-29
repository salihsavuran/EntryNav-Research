# Contributing to EntryNav Research

## Who decides when to merge?

Each collaborator with write access may merge their own research pull
requests into main. The author decides when the evidence and wording are
ready. A second review is optional. Ask for one by tagging a colleague on
the pull request. Leave another author's pull request for them to merge
unless they explicitly ask you to merge it.

Contributors using forks can open a pull request and ask a collaborator to
merge the agreed version. For joint work, agree on the final wording and
who will merge it in the pull request discussion.

## When observations differ

Ask the original author before changing the substance of their published
work. Propose the change in an issue or pull request and wait for their
agreement. If you have different results, you can publish your own linked
note immediately. Cite the original observation, describe your sample and
method, and identify what would resolve the difference. Keep both accounts
available. AI reviews are advisory. A human contributor takes responsibility
for the claims and decides what to publish.

## Before merging

- Credit the source and identify the unit or package version. Distinguish
  physical observations, static analysis, simulations and hypotheses.
- Describe the evidence, what you reproduced and what remains open.
- Include only material cleared for public sharing. Exclude VINs, serials,
  credentials, private logs, firmware, binaries and identifying screenshots.
- For a hardware entry, follow the [record instructions](README.md#contribute-a-unit).
  For an article, add a Markdown file in firmware-research or knowledge-base
  and link it from website/index.html.
- For data or website changes, run `python3 build.py` and `node test_site.js`.
  Inspect the generated table and docs/index.html. Include both when changed.
  Check the diff and links. GitHub Pages publishes from main under docs.

## Licensing new contributions

By submitting new work for inclusion after this policy takes effect, you agree
to license your original software under [MIT](LICENSE) and your original
research, documentation and data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
You retain ownership. Identify third-party material and its terms before
submission. If you cannot grant the applicable rights, discuss the source
in an issue before submitting it. This policy does not relicense previous
contributions. See [scope and exceptions](README.md#licensing).
