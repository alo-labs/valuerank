# pi-freehand

**English** · [简体中文](README.zh-CN.md)

[Freehand](https://github.com/microsoft/FreeHand) ([paper](https://arxiv.org/abs/2612.02442)) mode for [Pi](https://github.com/earendil-works/pi).

Gives the model a compact (~120-word) general-purpose prompt, Pi's built-in `bash` tool, an append-only editable `transcript.jsonl`, and a terse per-turn `[m]` meter with cache read/write split attached directly onto tool results. Auto-compaction is off by default.

> Works best with frontier models. For smaller models, switch back to normal Pi anytime with `/freehand off` or `Ctrl+Alt+F`.

## Install

```bash
pi install npm:pi-freehand
```

Or try it for one session:

```bash
pi -e ./pi-freehand
```

## Usage

### Flags & Shortcut

```bash
pi --freehand      # start in Freehand mode
pi --no-freehand   # start in normal Pi mode
```

- `Ctrl+Alt+F` — toggle Freehand mode on/off

### Commands

| Command | Action |
|---|---|
| `/freehand` | Toggle Freehand mode on/off |
| `/freehand on` / `off` | Enable or disable Freehand mode |
| `/freehand status` | Show mode, tools, transcript path, current `[m]` meter, cache hit rate, and cost |
| `/freehand inspect` | Browse active entries in `transcript.jsonl` |
| `/freehand edit` | Edit `transcript.jsonl` in Pi's editor |
| `/freehand revert` | Restore the last API-accepted transcript |
| `/freehand reset` | Resync `transcript.jsonl` to Pi's current branch |
| `/freehand compact [off\|overflow\|on]` | Set auto-compaction mode |
| `/freehand bar [on\|off]` | Toggle the Freehand footer bar |
| `/freehand prompt` | Print the active system prompt |

### Local images

When Freehand accepts an image by path, it saves a copy in the session’s `.state/images/` directory. The image block in `transcript.jsonl` includes a `snapshot` reference, not the image bytes. Keep this reference when editing other text. To show an updated image, append a new entry with the same path.

Pruning an image removes it from model context, not from disk. Copies stay with the session so resume and revert can restore them. Delete the Freehand session directory to remove its copies. Freehand never opens a pruned image. If a legacy image was already hidden before Freehand could save a copy, undoing the patch shows a placeholder. It does not attach a newer file from the same path.

## Config

Add a `"pi-freehand"` block to `~/.pi/agent/settings.json` (or `.pi/settings.json` in trusted projects):

```json
{
  "pi-freehand": {
    "enabledByDefault": true,
    "bashTimeoutSeconds": 120,
    "statusLine": true,
    "autoCompaction": "off",
    "showBar": true,
    "includeProjectContext": false,
    "extraTools": []
  }
}
```

- `enabledByDefault`: enable Freehand on new sessions (`true`)
- `bashTimeoutSeconds`: default timeout passed to Pi's `bash` when omitted (`120`, `0` uses Pi default)
- `statusLine`: append the compact `[m]` meter each turn (`true`)
- `autoCompaction`: `"off"` | `"overflow"` | `"on"` (`"off"`)
- `showBar`: replace the TUI footer with the Freehand bar (`true`; legacy `showWidget` is also accepted)
- `includeProjectContext`: append `AGENTS.md` / project context files to the prompt (`false`)
- `extraTools`: extra tool names to keep active alongside `bash` (`[]`)

## Dev

```bash
npm install
npm run check
```

## License

[MIT](LICENSE)
