# pi-muse-usage

Shows your remaining **Muse Code subscription quota** live in the [pi](https://pi.dev) footer, e.g.

```text
🌀 High 5h 100% (4h47m) · wk 13% (4d16h)
```

No new login needed — it reuses your existing `meta` login (e.g. via `pi-meta-oauth` / `/login`).

## Install

From a local checkout:

```bash
pi install /home/lam/pi-muse-usage
```

From npm (once published):

```bash
pi install npm:pi-muse-usage
```

Then `/reload` (or restart pi) if already running.

## What you get

- **Footer status** with remaining quota: `<tier> <window-len> <window-%-left> (resets in …) · wk <weekly-%-left> (resets in …)`
- **Self-updating**: refetches on `session_start` / `turn_end` / `agent_settled` / `model_select` (network calls throttled to ≥60s apart, cached for 5 min), plus a 60s countdown repaint and a 5 min background refresh so the reset timers tick without waiting for a turn.
- **`/muse-usage`** command: detailed view (`--refresh` forces a refetch).

## How it works

It calls the same endpoint the `muse` CLI and `pi-meta-oauth` use:

```text
POST https://api.meta.ai/muse-code/key  (body: {})
Authorization: Bearer <meta identity token>
```

and reads `subs_usage.window.used_percent / resets_at` and `subs_usage.weekly.*` from the response. The API key in the response is ignored.

The identity token (`dca:…`) is resolved in order:

1. `~/.pi/agent/auth.json` → `meta.refresh` (your pi-meta-auth login)
2. `~/.config/muse/auth.json` → `providers.meta.access_token` (Muse CLI login; `$MUSE_AUTH_PATH` / `$XDG_CONFIG_HOME` honoured)

## Requirements

- pi ≥ 0.83 (`ctx.ui.setStatus` footer API)
- An active `meta` login in pi (or the Muse CLI), with a Muse Code subscription for quota numbers

## License

MIT
