# Branching Model

How work reaches FormPublisher's main branch and becomes a release. One maintainer, with agents doing much of the work on branches: the process is light, and every change still lands through a pull request.

## The branches

```
main ────●──────────●──────────●────────── always releasable; releases are cut from here
          \        / \        /
           feat/... fix/... docs/...        work branches, short-lived, merged with a merge commit
```

| Branch | Role | Rules |
|---|---|---|
| `main` | The release branch | Always releasable. CI (`.github/workflows/ci.yml`) must pass. No force-push |
| `feat/<topic>` | New capability | Branch from main, pull request back to main |
| `fix/<topic>` | Bug fix | Branch from main, pull request back to main |
| `docs/<topic>` | README, manual, wiki, logs only | Branch from main, pull request back to main |
| `chore/<topic>` | Tooling, scripts, dependencies, CI | Branch from main, pull request back to main |
| `compile_vX.Y.Z` | Release trigger for FormCompiler | Created or moved only by the maintainer's `formai-build`; never pushed by hand |

There is no `dev` branch.

## Workflow

1. `git switch main && git pull`, then `git switch -c fix/<topic>`.
2. Commit in small steps with Conventional Commits and the version in the summary, for example `fix(android): ... (0.14.1)`. nodemode-ai's own work is committed as `nodemode-ai <mackin@nodemode.ai>`; a contributor, and any chat or agent working for one, commits under the contributor's own name and GitHub email, and nobody else's commits are re-authored, re-signed, squashed or rebased. No trailers. No emoji in commit messages.
3. Push and open a pull request into main. The maintainer's `fpush` signs the commits and opens and merges the pull request.
4. Merge with a merge commit. Never squash and never rebase-merge.
5. Releasing: the last commit of a release series is `chore(release): X.Y.Z`, raising the 18 version sites ([wiki: Releasing](wiki/Releasing.md)). After it lands on main, the maintainer runs `formai-build`, and FormCompiler builds and drafts the release.

## Versioning

Semver, with the family's rule that FormCompiler enforces: `Z` runs 0 to 9 and `Y` 0 to 99, no zero padding, so the fix after 0.15.9 is 0.16.0. Versions and tags read `v` then three dot-separated integers (`v0.14.1`). Tags belong to main only; FormCompiler sets them at the gated commit.

## GitHub protection settings

Set once under Settings, Branches for `main`: require a pull request before merging, require the `ci` checks to pass, allow merge commits, block force pushes and deletions.

## Keeping branches healthy

- Rebase or merge main into your branch when it drifts; resolve conflicts on the branch.
- Branches live days, not weeks.
- The wiki is edited in `.docs/wiki/` on a `docs/*` branch, never in the GitHub wiki UI.
