# Maintaining the catalog

Run from a trusted repository root with Python 3 and PyYAML available to
the isolated interpreter. No network, Git client or shell subprocess is
required by the validator. It reads local files and prints counts or a
diagnostic with nonzero exit status. With --generate it writes only the four
generated catalog files (including ATTRIBUTIONS.md). Validate again after generation.

```sh
python3 -I scripts/validate-catalog.py --generate
python3 -I scripts/validate-catalog.py
python3 -I scripts/test-catalog.py
```

If PyYAML is missing, use an approved environment or compare manifests
manually and report the incomplete validation. The inventory tool uses only
the standard library. See [examples and permissions](../docs/script-registry.md).

## Register or change a script

1. Inspect the diff against the trusted revision, including runtime, inputs,
   reads, writes, subprocesses, network, credentials and execution triggers.
   Include test files, hook templates, vendored scripts and quarantine.
2. Update [registry.yaml](registry.yaml) and the matrix together. Use a
   repository-relative path, owning skill or repository, purpose, arguments,
   runtime, fallback and policy. Network and credentials use none, possible
   or required. Keep quarantine blocked.
3. After review compute SHA-256 over exact file bytes, for example
   `sha256sum scripts/validate-catalog.py`. Copy the digest to its record.
   The validator itself is registered. Never bulk-accept changed hashes.
4. Run validation again. Remove stale records only after confirming deletion.
   For moves verify the new owner and links. Review permissions separately.

Discovery checks common script suffixes listed in SCRIPT_TYPES, executable
bits, shebangs and .husky files. It excludes .git, .venv, __pycache__ and
node_modules directories. Use a clean checkout with LF line endings and
Git file modes. Symlinks and special files in scanned paths fail validation.
Embedded commands, workflow templates and unfamiliar file types still need
manual review. Keep local environments and generated artifacts outside the
checkout when they interfere with discovery.

For installation, use the standard-library installer in preview mode and apply
only to an explicit destination. See [installation](../docs/installation.md).
