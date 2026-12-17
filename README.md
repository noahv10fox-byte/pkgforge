# pkgforge

A small package manager with real dependency resolution (backtracking),
lockfiles, a local registry and install/remove transactions.

## Quick start

```sh
export PKGFORGE_REGISTRY=./examples/registry
pkgforge init
pkgforge add foo ">=1.0"
pkgforge install
```

## Limits

- Local registry only, no network.
- Simple version constraints.
- No cryptographic verification.