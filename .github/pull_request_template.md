## Summary

<!-- Briefly describe what this PR changes and why. -->

## Verification Checklist

- [ ] `just fmt && just check` passes (`ruff check`, `ruff format --check`, `uv build`)
- [ ] Stdlib `ctypes`/`fcntl` fallback still works without `smbus2` installed
- [ ] If changing I2C protocol commands or offsets: `PROTOCOL.md` updated and tested on hardware (or noted why not)
- [ ] If changing entry points, dependencies, or `systemd/liquid-devil-sync.service`: packaging files updated
