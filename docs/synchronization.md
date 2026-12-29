# Keeping site configuration separate

The public repository owns shared roles, external variable contracts, synthetic examples and tests. A private deployment workspace owns inventory, credentials, placement decisions and the exact adopted revision. Keep the two Git histories independent.

## Move a reusable improvement upstream

1. Describe the failure with fictional hosts and a minimal input. Reproduce it with a new local test in a clean public branch.
2. Implement the smallest general change here. Convert site constants into documented inputs. Do not merge private remotes, cherry-pick private commits, import patches with private context or copy a working directory.
3. Run the offline suite. Review every changed path, both sides of the diff and the staged file list. Confirm no nested repository or symlink is included.
4. Export the index to a clean temporary directory. Scan the export, then sign the reviewed commit and scan all reachable history before publishing. Stop if scans fail. Review commit messages and author metadata too.

```bash
set -e
umask 077
review=$(mktemp -d)
git checkout-index --all --prefix="$review/"
gitleaks dir "$review" --redact=100 --ignore-gitleaks-allow
git diff --cached --check
git commit -S
git verify-commit HEAD
gitleaks git --log-opts=--all --redact=100 --ignore-gitleaks-allow .
```

Keep review exports outside the repository and dispose of them locally after review. Do not configure automatic pushes from an operational workspace.

## Adopt a public revision privately

Check out the reviewed public commit by full object ID in a separate dependency directory. Verify its signature against a trusted signing identity. Record the repository, object ID, compatibility notes and prior working revision in the private dependency manifest. Test the private overlay with that exact revision in isolation. Compare rendered behavior privately and promote only after verification. Retain the previous pin for rollback. This is a manual review workflow, not a running synchronization job.
