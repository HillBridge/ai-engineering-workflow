# Maintaining the workflow

Keep changes small and reproducible. Use fictional data in tests and examples. For issues, include the platform, package version, minimal reproduction, expected behavior, observed result and a redacted error. Keep private repositories, absolute machine paths, account numbers, access tokens, model conversations and user profiles out of all contributions.

## Validate a change

From the checkout root, use Python 3.11+ and Node.js 22.

```bash
python3 -B scripts/check_project.py
python3 -B scripts/test.py
python3 -B scripts/demo.py
python3 -B scripts/probe_codex.py
```

The first three commands run without a configured Codex account. The final optional probe requires a local Codex CLI, uses an isolated profile, and checks discovery in two directories. Report an unavailable CLI as unverified. For behavior claims, retain the relevant real session results separately.

When changing a skill, update its description, interface metadata, installation manifest, both READMEs, dependency map, examples and regression tests as needed. Only allow migrations from known historical packages. Do not bless arbitrary local content as an official predecessor. Keep prior regression assertions intact.

## Review and publish

1. Use semantic versions. Patch fixes preserve behavior and formats. Minor changes add compatible capabilities. Major changes may break existing workflows and need migration guidance. Align `VERSION`, the standalone installer, changelog and both READMEs.
2. Inspect the exact candidate diff and file list. Review ownership, privacy, author address, distribution rights and license choice. Publication and license selection are separate decisions.
3. Run offline checks, verify real CLI discovery and review macOS and Linux CI results for the candidate. Ask two independent reviewers to examine the same change, exchange counterexamples, resolve findings, and rerun affected tests. Track any missing evidence.
4. Verify the effective fetch and push URL, owner `HillBridge`, repository `ai-engineering-workflow`, visibility and publishing identity. Recheck remote history and tags. Preserve existing work. Obtain explicit authorization for public uploads before the first push.
5. With permission, push the reviewed commit to the intended branch without force. Verify the remote commit, check hosted CI and smoke-test installation in a clean clone and a disposable profile. Never pass a failed or missing check off as a release.
6. After release approval, create a new annotated `vX.Y.Z` tag on that verified commit and a matching GitHub Release. Repeat the smoke check from the remote tag and record the exact revision, platform results, known limits and rollback procedure.

If validation fails, stop distribution and preserve the evidence. Keep published tags immutable. Fix forward in a new version, or restore the previously verified installation from the matching archive after checking the user’s backups and local edits. An Actions workflow in this repository only runs checks. It never publishes.
