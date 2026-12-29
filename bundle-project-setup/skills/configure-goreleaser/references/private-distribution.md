# Private source and public binaries

This opt-in strategy keeps the private source repository authoritative for versions, tags, release notes, tests, builds and private releases. A separate public repository (or a temporarily private destination with explicit pre-release opt-in) receives only explicitly approved binary archives and checksums from the same build. Never publish source commits or private release notes. The public repository's automatically generated source archives contain its own tagged commit, so every commit reachable by a public tag must contain only intentionally public distribution content.

## Inspection and confirmation

Before changing project files, inspect the remote, repository visibility and default branch through authenticated GitHub CLI where available; identify the source owner and name, Go modules and toolchain, installed and CI GoReleaser versions, release workflow, release manager, targets, naming and Vault integration. Report unknowns instead of guessing. Verify the source is private and the proposed destination is different and, by default, public. For an inaccessible or missing destination distinguish lack of access from absence; check whether creation is possible. Never change repository visibility. If missing, offer creation with `gh` only after explicit approval, or give manual instructions. Initialize it with a deliberately public README and default branch. Confirm repository suitability and policy before use.

During pre-release, the user may explicitly opt to use an already initialized private destination temporarily. Confirm this exception before project edits; leave visibility under the maintainer's control. The destination must still be distinct from the source and have its own initial commit containing only intended distribution content. All other publication checks remain mandatory. Without this explicit opt-in, require a public destination and fail closed otherwise.

Suggest `<owner>/<source-name>-releases`. Generate a prefix by uppercasing the source name and replacing every character outside `[A-Z0-9_]` with `_`; prepend `PROJECT_` if the result starts with a digit or is empty or begins with `GITHUB_`. Validate overrides against GitHub Actions naming rules. Suggest `<PREFIX>_PUBLIC_RELEASES_REPO` for the variable and `<PREFIX>_PUBLIC_RELEASES_TOKEN` for the secret. For `getJv/tina`, suggest `getJv/tina-releases`, `TINA_PUBLIC_RELEASES_REPO`, and `TINA_PUBLIC_RELEASES_TOKEN`. Allow both repository components and both names to be overridden.

Present detected values, suggestions, unresolved prerequisites, manual setup and a summary like this before modifying project files:

```yaml
release:
  strategy: private-source-public-binaries
  source_repository: getJv/tina
  distribution:
    repository: getJv/tina-releases
    repository_variable: TINA_PUBLIC_RELEASES_REPO
    authentication_method: fine-grained-pat
    authentication_secret: TINA_PUBLIC_RELEASES_TOKEN
    create_if_missing: ask
  publication:
    private: true
    public: true
    reuse_artifacts: true
  obfuscation:
    enabled: true
    literals: false
    tiny: false
```

This is an illustrative summary, not a GoReleaser schema or a required file. Request explicit confirmation of destination, variable, secret, authentication, both Garble flags, and repository creation if applicable. Wait for approval before any project edits or external creation. Store the destination in the private source repository's **Settings → Secrets and variables → Actions → Variables → New repository variable**. Reference the confirmed variable in the workflow; do not hardcode the destination.

## Credentials

Default to a fine-grained PAT named `<source-name>-public-releases` (GitHub limits names to 40 characters; suggest a shortened name if necessary). Select the destination owner as resource owner, **Only select repositories**, then the confirmed public repository. Grant repository Contents read and write; Metadata read-only is automatically granted. Grant no other permissions. Contents write can modify repository content as well as releases; it is not release-only. Do not grant the token private-source write access. Use existing source credentials for private publication. Expiration defaults to 90 days and is configurable within GitHub and organization policies.

Generate the URL using a URL encoder for all values, with supported parameters `name`, `description`, `target_name`, `expires_in`, and `contents=write`. Example: <https://github.com/settings/personal-access-tokens/new?name=tina-public-releases&description=Publish+Tina+release+binaries&target_name=getJv&expires_in=90&contents=write>. The URL does not select or restrict the repository: manually select the confirmed destination and verify all permissions before creation. Alternatively open GitHub **Settings → Developer settings → Personal access tokens → Fine-grained tokens → Generate new token** and enter the same values. Organization approval may be required.

Save the token in a password manager or Vault and also add it to the private source repository under **Settings → Secrets and variables → Actions → Secrets → New repository secret** using the confirmed name. Vault storage alone does not provide it to Actions. Preserve an existing supported Vault integration; do not introduce a mandatory provider. Never ask for a token in conversation or print it. Scope the credential only to the public publication steps.

Record expiration securely, renew before expiry, update the Actions secret, verify the new token and then revoke the old token. Revoke immediately on suspected exposure and investigate. For failed authentication check expiration, the updated secret, organization approval, selected repository, Contents write, repository rulesets and protected tags. Additional permissions require an explanation and explicit approval.

For an optional GitHub App, install it on the public destination only with Contents read/write and Metadata read-only. Store the app ID as a variable and the private key as an Actions secret, and use `actions/create-github-app-token` pinned to a reviewed version, scoped with destination owner and repository, immediately before publication. Use its short-lived installation token for public steps; do not treat the private key as a PAT. Rotate and revoke keys and installations according to organization policy.

## Garble

Obfuscation is independent of distribution: default off for `standard`, on for this strategy. Explicitly confirm `-literals` and `-tiny` separately, both default false. Literals makes extraction of supported values harder but may increase build time, size and runtime overhead; tiny removes diagnostic information and may reduce binary size, but severely degrades panic output and stack traces. Neither protects secrets; never embed credentials in binaries. Obfuscation is defense in depth, not a guarantee against reverse engineering.

Inspect Go and GoReleaser versions. Select and pin a Garble release documented to support the actual Go toolchain; verify its release notes and CI installation with that toolchain. Do not use `@latest`. GoReleaser v2.5 and newer documents `builds[].tool`; verify the installed version's schema before using it. For plain Garble, `tool: garble` invokes `garble build`. For flags, use a small executable wrapper as `tool` which runs `exec garble -literals -tiny "$@"` with only the confirmed flags; GoReleaser supplies `build` as the first argument. Ensure the wrapper is available at the checked-out tag and resolve its path from the build working directory. Check how the selected GoReleaser version invokes the tool, including non-build invocations, and adapt the wrapper if needed. Never put Garble options in Go compiler flags. Test all selected targets; preserve ldflags, version injection, tags, environment, CGO, target matrix and reflection behavior. Fail closed if Garble is missing or fails. Provide an explicit, reviewed configuration change to disable it for troubleshooting; never silently fall back in production.

Check actual Go compatibility in the pinned Garble version's release notes: for example, [v0.18.0](https://github.com/burrowers/garble/releases/tag/v0.18.0) dropped Go 1.26 support, while [v0.17.0](https://github.com/burrowers/garble/releases/tag/v0.17.0) supports Go 1.26.x.

For local `-tiny` validation, use a Go installation whose `GOROOT` is outside `GOMODCACHE`. When `GOTOOLCHAIN=auto` downloads the selected Go toolchain into `GOMODCACHE`, building Garble's modified linker can fail with `Files beneath GOMODCACHE must not be replaced`. On GitHub Actions, `actions/setup-go` installs Go outside `GOMODCACHE`.

## Publication contract

Adapt the existing release workflow and retain Release Please and private GitHub Releases. After a successful source release, check out its exact tag, test, build and package once with GoReleaser OSS, validate approved assets and checksums, and upload those bytes to the private release. Preserve notes and immutable-release draft handling. Before any public upload inspect archive contents and binaries for private sources, credentials, configuration and unintended metadata; an archive listing is necessary but does not prove binary contents safe. Require a project-specific explicit allowlist of asset names and approved public notes; do not rely solely on artifact type, filename extensions or globbing. Do not upload GitHub-generated source archives. Verify the checksums against the files.

Publish only after private publication and inspection succeed. Resolve the destination repository exclusively from the Actions variable, validate it is distinct and public unless the explicit pre-release exception below applies, and use the cross-repository credential only for the public step. Create the tag against a verified public distribution-repository commit, never the source SHA. If an existing tag targets a different commit, fail and investigate. Create a draft release with only approved public metadata and the same tag, preserving prerelease status where applicable. Compare existing asset names and downloaded bytes to the original files; skip matching assets, fail on conflicts or extra unapproved assets, never clobber. Upload only missing files, download from both releases and compare SHA-256 per filename, including the checksum file itself; publish the draft only after verification. An existing public release is successful only when tag and complete asset sets match. Handle API failures separately from absence. Serialize runs per repository and tag to avoid concurrent races. Existing immutable releases require verification-only recovery or an explicit policy-compatible procedure; never overwrite them.

The public visibility check fails closed by default. Only for the user's explicit temporary pre-release opt-in above, downgrade a confirmed private destination's visibility failure to a warning on `stderr`; unknown or inaccessible visibility still fails closed. Keep the distinct repository and its own initialized commit requirements, asset and notes allowlist, no-clobber behavior, cross-release SHA-256 comparisons, and verification-only recovery for immutable releases active. The maintainer controls any later visibility change.

Keep `.sh` files for short wrappers (roughly 50 lines or fewer), such as the Garble `builds[].tool` wrapper, or tasks that only make sense in shell. In a Go repository, when inspection, private upload, destination publication and recovery logic grows beyond roughly 50 lines, prefer a separate Go tool using only the standard library, without adding dependencies to `go.mod`, for example under `<module>/tools/release/` outside product binary directories. Cover it with unit tests using `httptest.Server` and run `go test -race`. This avoids subtle HTTP, JSON and shell parsing errors, such as `\r` in headers from `gh api --include`, and discrepancies between `gh` or `curl` mocks and the real API.

Add a separate manual public-recovery mode: take an existing source tag, download only the approved original private release assets, verify their checksums and compare against any existing public assets, and resume the same publication algorithm without building or repackaging. Fail if originals are missing or cannot be verified; do not rebuild as a substitute. Keep existing private artifact recovery separately available. Snapshot builds never invoke public publication. No public test release without explicit approval.

## Validation and sources

Before production, run `goreleaser check` for the pinned version, the existing tests and race tests where supported. Compare a local unpublished unobfuscated baseline to the selected Garble build for duration and size; check version injection, help, representative commands and structured output, reflection, cross-builds, archives and checksums. Runtime-test only on available architectures and label cross-compiled-only targets. Exercise conflict, partial upload, retry, immutable release and authentication failures against mocks or an approved disposable private environment. Confirm publication uses the exact private bytes and does not rebuild. Check destination permissions and rules without creating a public release.

References: [GoReleaser Go builder](https://goreleaser.com/customization/builds/builders/go/), [Garble](https://github.com/burrowers/garble), [Release Please](https://github.com/googleapis/release-please), [fine-grained PATs](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/managing-your-personal-access-tokens), [releases API](https://docs.github.com/en/rest/releases/releases), [Actions secrets](https://docs.github.com/en/actions/security-for-github-actions/security-guides/using-secrets-in-github-actions), and [GitHub App tokens](https://github.com/actions/create-github-app-token).
