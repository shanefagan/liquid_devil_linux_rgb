# Security Policy

`liquid-devil-rgb` writes to an AMD GPU I2C microcontroller (`/dev/i2c-*`) and includes an optional OpenRGB SDK TCP client/server. Its systemd service runs with root access to reach `i2c-dev`.

## Supported Versions

The latest release tag on `main`. Fixes ship in a new release and are not backported.

## Reporting a Vulnerability

Please **do not** open a public issue with exploit details. Report vulnerabilities privately via GitHub Security Advisories:

- [Report a vulnerability](https://github.com/shanefagan/liquid_devil_linux_rgb/security/advisories/new) (**Security** tab → **Report a vulnerability**)

Include the version (`git describe --tags` or package version), distro/kernel, affected command or unit, and reproduction steps. Expect an initial response within a week.

## Scope

In scope:
- Unsafe I2C writes or bus/address targeting bugs
- Remote or local code execution, injection, or denial of service via the OpenRGB SDK client/server
- Privilege escalation in `systemd/liquid-devil-sync.service` or packaging scripts
