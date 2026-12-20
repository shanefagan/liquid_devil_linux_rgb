# AGENTS.md — Developer & Coding Agent Guide for `liquid-devil-rgb`

CLI tool, Python library, and OpenRGB SDK sync client for controlling the RGB lighting on the PowerColor Radeon RX 7900 XTX Liquid Devil (V2 I2C RGB microcontroller at address `0x22`).

## Directory Layout

- `src/liquid_devil_rgb/cli.py` — `LiquidDevilRGB` hardware driver, `AMDGPU DM i2c OEM bus` auto-detection, OpenRGB SDK client/server sync, and Click CLI (`liquid-devil-rgb`).
- `src/liquid_devil_rgb/__init__.py` / `__main__.py` — package exports and `python -m liquid_devil_rgb` entry point.
- `systemd/liquid-devil-sync.service` — systemd unit for the OpenRGB sync daemon (installed disabled by default).
- `packaging/` — Arch (`arch/PKGBUILD`), Debian (`build_deb.py`, `debian/`), and Fedora (`rpm/liquid-devil-rgb.spec`) packaging files.
- `PROTOCOL.md` — reverse-engineered I2C register and offset specification.

## Commands

```bash
just lint       # ruff check + ruff format --check on src/
just fmt        # ruff check --fix + ruff format on src/
just build      # uv build (wheel + sdist)
just deb        # python3 packaging/build_deb.py
just check      # lint + build
just clean      # remove build artifacts
```

## Invariants

1. **Optional `smbus2`, zero required hardware deps**: `smbus2` is an optional extra (`[project.optional-dependencies] smbus`). Keep the stdlib `ctypes`/`fcntl` `I2C_RDWR` fallback in `src/liquid_devil_rgb/cli.py` working whenever `smbus2` is absent, because distro packages omit it.
2. **Python 3.11+**: `cli.py` uses `typing.Self` and `from __future__ import annotations`; keep `requires-python = ">=3.11"` and CI aligned.
3. **Hardware safety**: Never probe arbitrary I2C addresses or buses outside the auto-detected `AMDGPU DM i2c OEM bus` (or an explicit user-supplied `--bus`), and keep writes strictly scoped to documented registers/offsets in `PROTOCOL.md`.
4. **Loopback defaults**: Keep OpenRGB SDK server bindings restricted to `127.0.0.1` unless explicitly overridden by the user.
5. **Single source of truth for versions**: Versions come solely from git tags (`vX.Y.Z`) via `hatch-vcs` and `GITHUB_REF` / `git describe`. Never hardcode release versions in workflows, `pyproject.toml`, `__init__.py`, `build_deb.py`, `PKGBUILD`, or `README.md` (they keep sentinel fallbacks or globs). Only standalone `packaging/rpm/liquid-devil-rgb.spec` keeps a static `Version:` and `%changelog`.
