# Contributing to `liquid-devil-rgb`

Thanks for contributing! This project controls hardware RGB lighting over Linux I2C (`i2c-dev`), so small, well-tested changes are best.

## Development Setup

```bash
uv sync --group dev
just check          # runs ruff check, ruff format --check, and uv build
```

You can install the optional `smbus2` backend locally with `uv sync --extra smbus --group dev`, though both the `smbus2` and stdlib `ctypes`/`fcntl` paths should continue to work.

## Guidelines

1. Run `just fmt && just check` before opening a PR.
2. If changing I2C commands, offsets, or timings, document them in `PROTOCOL.md` and note what hardware revision you tested on (if any).
3. Keep packaging files under `packaging/` consistent when changing dependencies, entry points, or systemd units.
4. Keep changes focused and note anything you could not test on real hardware.

## License

By contributing, you agree that your contributions are licensed under the **MIT License**.
