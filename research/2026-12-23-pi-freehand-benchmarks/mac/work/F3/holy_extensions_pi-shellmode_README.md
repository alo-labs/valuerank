<h1 align="center">pi-shellmode</h1>

<p align="center">Call Pi tools from the shell. Pipe them, loop them, run them in parallel.</p>

<p align="center">
  <a href="https://www.npmjs.com/package/@holybaechu/pi-shellmode"><img alt="npm version" src="https://img.shields.io/npm/v/@holybaechu/pi-shellmode"></a>
  <a href="https://github.com/holybaechu/pi-extensions/blob/main/extensions/pi-shellmode/LICENSE"><img alt="License: GPL-3.0-only" src="https://img.shields.io/badge/license-GPL--3.0--only-blue"></a>
  <a href="https://pi.dev"><img alt="Pi 1.7.0 or later" src="https://img.shields.io/badge/pi-1.7.0%2B-6f42c1"></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/holybaechu/pi-extensions/main/extensions/pi-shellmode/docs/assets/hero-dark.svg">
  <img src="https://raw.githubusercontent.com/holybaechu/pi-extensions/main/extensions/pi-shellmode/docs/assets/hero-light.svg" alt="A bash loop that calls an MCP fetch tool">
</picture>

The model gets one tool, its shell, and edits files with it. Your extensions' tools and MCP servers become `shellmode` commands inside it. Above, one bash call loops over three homepages, fetches each with the `fetch` server, and greps out the install lines. Each call still goes through Pi's hooks and permission checks.

## Try it

```bash
pi -e npm:@holybaechu/pi-shellmode        # this session only
pi install npm:@holybaechu/pi-shellmode   # every session
```

You need Pi 1.7.0 or later. On Windows, Pi's `bash` is Git Bash. To use PowerShell instead, run `pi --tools +powershell,-bash`.

## Documentation

- [The `shellmode` command](https://github.com/holybaechu/pi-extensions/blob/main/extensions/pi-shellmode/docs/command.md)
- [Configuration](https://github.com/holybaechu/pi-extensions/blob/main/extensions/pi-shellmode/docs/configuration.md)
- [How it works](https://github.com/holybaechu/pi-extensions/blob/main/extensions/pi-shellmode/docs/how-it-works.md)
- [Windows](https://github.com/holybaechu/pi-extensions/blob/main/extensions/pi-shellmode/docs/windows.md)
- [Benchmark](https://github.com/holybaechu/pi-extensions/blob/main/extensions/pi-shellmode/bench/README.md)
- [Contributing](https://github.com/holybaechu/pi-extensions/blob/main/CONTRIBUTING.md)

## License

[GPL-3.0-only](https://github.com/holybaechu/pi-extensions/blob/main/extensions/pi-shellmode/LICENSE)
