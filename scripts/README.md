# Production helpers

Use the bundled Python with Pillow. All validation and sidecar generation run
locally without API keys or network requests. Run commands from the project root.

X counting uses Node.js and the official `twitter-text` parser, pinned at 3.1.0
in x-text/package-lock.json. One-time installation (already performed for this
workspace; not a daily production step):

```text
npm ci --prefix scripts/x-text --ignore-scripts --no-audit --no-fund
```

Node is resolved from PATH; set INFOGRAPHIC_NODE to its absolute executable if
needed. A missing parser is an actionable validation error, never a silent
fallback to raw character counting. Unicode normalization, CJK, emoji sequences
and shortened URLs use the official parser. The project budget is 275 weighted
characters per main/story block; cards-v2 also checks the source reply.

Ordinary production commands:

```text
<bundled-python> scripts/validate_package.py <package> --pre-image
<bundled-python> scripts/validate_direct_poster.py --input <new-direct.png>
<bundled-python> scripts/normalize_poster.py --input <accepted-direct.png> --output <posting.png>
<bundled-python> scripts/sync_posting_sidecars.py <package> --write
<bundled-python> scripts/validate_package.py <package>
<bundled-python> scripts/build_gallery.py --require-package <package>
```

sync_posting_sidecars.py without --write checks only. It refuses missing or
ambiguous posting files and validates both languages before writing. Existing
matching sidecars are untouched. X Markdown files remain the source of truth.

Copy Lock supports historical three-label files and new cards-v2 heading /
explanation pairs. See ../templates/visual-and-copy-brief.md. Machine checks
compare locked text with prompts, not text rendered inside images, and never
certify species identity; visual review remains required.

Regression checks (temporary fixtures only; no accepted artifacts are rewritten):

```text
<bundled-python> -B -m unittest discover -s scripts/tests -v
```

## Evidence and artwork

Required documents must contain text. For packages from 2026-11-01 onwards,
record the official scope, category, assessment date and identifier on the
IUCN check line as described in the production policy. The check validates
field presence only. Inspect official sources independently.
Current direct-poster runs compare fully decoded posting pixels against the
same-language source normalized to RGB with Lanczos at 1024 × 1536.
Fast Run and historical nonstandard formats skip that correspondence check.

## Local gallery

Run `scripts/build_gallery.py --if-stale` during preflight for interrupted updates.
After each completed INDEX entry, use `--require-package` as above. Check the
exit code and the verified package ID. Retain a pending retry in current state
on failure. Running without arguments rebuilds the entire catalog. See the
[gallery instructions](../gallery/README.md) for supported formats and tags.

## Package publication

```text
<bundled-python> scripts/check_publication.py --install-hook
<bundled-python> scripts/check_publication.py <package>
<bundled-python> scripts/check_publication.py --staged <package>
```

Install once per local clone. The installer leaves existing hooks intact.
The preview lists INCLUDE and LOCAL paths. The installed pre-commit hook
checks staged archive paths and file modes, including forced additions and
updates to tracked references. The package-specific staged command also
limits additions and modifications to that one package and INDEX.
Inspect the staged diff and deletions before publishing. The guard cannot
detect private information inside an allowed document or image.
Keep evidence local. Reference it with a public source URL and a local
filename in plain text so published copies remain usable. Only after
explicit approval, add a reviewed repository-relative path to
APPROVED_EXTRAS for a specific exception. The guard never publishes files.

Sources: [X counting rules](https://docs.x.com/fundamentals/counting-characters),
[official parser](https://github.com/twitter/twitter-text/tree/master/js).
