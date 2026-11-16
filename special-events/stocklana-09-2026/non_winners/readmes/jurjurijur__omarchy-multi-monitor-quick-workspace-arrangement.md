# Multi-Monitor Quick Workspace Arrangement

An [Omarchy](https://omarchy.org/) shell plugin that gives every workspace a
fixed home screen, plus a small bar popup next to the workspace switcher to
change how they are arranged.

## What it does

**Group lock** (the default) puts workspaces **1-5** on the built-in laptop
display and **6-10** on the external monitor. Send a window to workspace 8 and
it shows up on the external monitor; send the next one to workspace 4 and it
shows up on the laptop panel.

**Parity lock** splits them the other way: **even** workspaces on the built-in
display, **odd** ones on the external. Useful when you want the two screens
alternating rather than blocked.

**Switch lock** pairs one workspace on each screen so switching to one switches
the other too, and leaves focus where you put it.

| | pairs |
|---|---|
| Group lock | 1 ↔ 6 · 2 ↔ 7 · 3 ↔ 8 · 4 ↔ 9 · 5 ↔ 10 |
| Parity lock | 1 ↔ 2 · 3 ↔ 4 · 5 ↔ 6 · 7 ↔ 8 · 9 ↔ 10 |

**Omarchy default** takes every rule back down. Workspaces follow whichever
screen has focus again, exactly as they do without this plugin.

Unplug the external monitor and all ten workspaces collapse onto the built-in
display. Plug it back in and they move straight back out, with focus left where
you had it.

> Workspace 10 is the one on the `0` key — `SUPER+0`.

## The popup

One icon in the bar, immediately right of the workspace switcher. It dims when
the plugin is not arranging anything.

- **left click** — open the popup
- **right click** — flip straight between group and parity
- **Workspace Arrangement** — Group / Parity / Default
- **Switch lock** — the toggle, with the current pairs underneath

Picking Default **suspends** switch lock: the toggle greys out and stops
acting, but keeps the position you left it in, so choosing Group or Parity
again resumes exactly what you had.

Every click writes to `~/.config/omarchy/shell.json` and the service acts on
it, so the arrangement survives a restart and can equally be set by editing
that file.

## Moving a window to the next screen

`SUPER + SHIFT + ALT + arrow` is bound by Omarchy to "move workspace to
monitor". That cannot work once workspaces are pinned — the rule sends the
workspace straight back. The binding is replaced with one that moves the
**focused window** instead:

| | where the window lands |
|---|---|
| Switch lock off | whatever workspace that screen is currently showing |
| Switch lock on | the workspace paired with the one it came from |

So on group lock with switch lock on, a window leaving workspace 3 arrives on
workspace 8 — the same correspondence the screens already move by — rather
than on whichever workspace happened to be up over there.

Add to `~/.config/hypr/bindings.lua`:

```lua
local MOVE_TO_MONITOR = {
  { key = "LEFT",  direction = "l", label = "left" },
  { key = "RIGHT", direction = "r", label = "right" },
  { key = "UP",    direction = "u", label = "up" },
  { key = "DOWN",  direction = "d", label = "down" },
}

for _, move in ipairs(MOVE_TO_MONITOR) do
  local keys = "SUPER + SHIFT + ALT + " .. move.key
  local fallback = "hyprctl eval 'hl.dispatch(hl.dsp.workspace.move({ monitor = \"" .. move.direction .. "\" }))'"

  hl.unbind(keys)
  o.bind(
    keys,
    "Move window to " .. move.label .. " monitor",
    "omarchy-shell workspace-arrangement moveWindow " .. move.direction .. " 2>/dev/null || " .. fallback
  )
end
```

`omarchy-shell` exits nonzero when the target is missing, so with the shell
down or the plugin disabled these keys fall back to Omarchy's stock behaviour
rather than doing nothing.

Direction is judged on monitor **edges**, in the scaled layout space Hyprland
positions monitors in. Centres are not good enough: two stacked screens of
different widths have centres tens of pixels apart on x, which makes the
monitor directly above you answer to "left".

## How it works

Hyprland's workspace rules already do the binding — `workspace 8 → DP-2` sends
workspace 8 to that output every time it opens. What they cannot do is follow
a monitor that comes and goes, because the rule has to name an output that
exists.

So this plugin writes the rules at runtime instead:

- It watches Hyprland's `monitoradded` / `monitorremoved` events and re-reads
  the monitor set on each one.
- It works out which output is the built-in panel (connector names `eDP*`,
  `LVDS*`, `DSI*`) and which is the external one, then writes a workspace rule
  per managed workspace.
- Rules only bind a workspace when it is *next opened*, so it also moves the
  workspaces that already exist onto the right monitor, and hands focus back
  to where it was.
- It re-applies on `configreloaded`. Runtime rules do not survive a config
  reload, so a theme switch or an edit to `~/.config/hypr` would otherwise
  silently drop the arrangement.

Because Omarchy's Hyprland uses the Lua config parser, `hyprctl keyword` is
not available (`keyword can't work with non-legacy parsers. Use eval.`).
Everything goes through one `hyprctl eval` per change, carrying the whole
arrangement so Hyprland applies it in a single pass.

Three things about that turned out to matter, and all three are load-bearing:

- **A rule cannot be deleted, only disabled**, and re-declaring a rule for a
  workspace replaces the old one *only while that one is enabled*. Declaring
  over a disabled rule leaves both behind. A disable-everything-then-rebuild
  pass therefore leaked ten dead rules per run — 131 where there should have
  been 10. Keeping the handles in a Lua global keyed by workspace, and
  re-enabling one immediately before replacing it, holds the list at exactly
  one rule per workspace through any number of mode changes.
- **Switch lock reads the monitors from `hyprctl`**, not from Quickshell's
  monitor model. With the laptop on workspace 3 and the external on 10, that
  model reported `focused: false` for both screens and `activeWorkspace: 4`
  for both, which made the whole feature a silent no-op.
- **Focus returns by naming the monitor**, not by re-focusing the workspace it
  started on. Hyprland sometimes treats focusing an already-active workspace
  as a no-op, which left the pairing correct while focus quietly sat on the
  other screen.

## Install

```bash
omarchy plugin add https://github.com/jurjurijur/omarchy-multi-monitor-quick-workspace-arrangement.git --enable
```

That clones the plugin and adds it to the bar. It defaults to the left
section; put it right of the workspace switcher with:

```bash
omarchy bar move jurjurijur.multi-monitor-quick-workspace-arrangement \
  --after omarchy.workspaces
```

One entry in `~/.config/omarchy/shell.json` turns on both halves — the bar
popup and the service behind it:

```json
"bar": {
  "layout": {
    "left": [
      { "id": "omarchy.menu" },
      { "id": "omarchy.workspaces" },
      { "id": "jurjurijur.multi-monitor-quick-workspace-arrangement" }
    ]
  }
}
```

Keeping a second entry in `plugins[]` is optional: it keeps the arrangement
running even if you drag the widget off the bar.

Removing both turns it off. Rules already written stay until the next
`hyprctl reload`, which clears them.

> Nothing inside a plugin folder truly hot-reloads — Quickshell logs
> `Local plugin changed, reloading` and re-instantiates from a cached
> component, so edits to `.qml` and `.js` alike need `omarchy restart shell`
> before they take effect. A **newly added** QML file additionally fails with
> a misleading `File name case mismatch` until that restart. Only
> `shell.json` reloads for real.

## Settings

Live state (`mode`, `switchLock`) is written by the popup onto the bar entry.
Static configuration goes on the `plugins[]` entry. Both are read merged, with
the bar entry winning, so either place works:

```json
{
  "id": "jurjurijur.multi-monitor-quick-workspace-arrangement",
  "mode": "group",
  "switchLock": true,
  "externalMonitor": "desc:Example Portable 15"
}
```

| Key | Default | What it does |
|-----|---------|--------------|
| `mode` | `"group"` | `group` · `parity` · `off` |
| `switchLock` | `false` | Switching to a workspace switches the other screen to its pair |
| `builtinWorkspaces` | `[1,2,3,4,5]` | Group mode's built-in block. Accepts `"1-5"`, `"1,2,3"`, or an array |
| `externalWorkspaces` | `[6,7,8,9,10]` | Group mode's external block. Parity mode splits the union of both lists by even and odd instead |
| `builtinMonitor` | `""` | Connector name (`"eDP-2"`) or `"desc:"` plus part of the EDID description. Empty auto-detects `eDP*`/`LVDS*`/`DSI*` |
| `externalMonitor` | `""` | Same forms. Empty picks the first output that is not the built-in display — worth naming when more than one external is attached |
| `moveExistingWorkspaces` | `true` | Off means rules only bind workspaces the next time they open, and nothing is relocated under you |
| `pinToBuiltinWhenAlone` | `true` | With no external attached, park the external block on the built-in display too |
| `restoreFocus` | `true` | Return focus to the workspace you were on after a rearrange |

`enabled: false` from before modes existed still means `mode: "off"`.

## Notes and limits

- **Desktops.** With no internal panel, the first real output takes the
  "built-in" role and the second becomes the external. Name both explicitly
  for a predictable split.
- **More than two monitors.** Only two are managed. Set `externalMonitor` to
  say which one gets the external block; the rest are left alone.
- **Headless and virtual outputs are skipped.** `HEADLESS-*`, `VIRTUAL-*`, and
  the `WL-*` of a nested Hyprland are not treated as the external monitor —
  screen sharing and remote sessions create these, and half your workspaces
  would otherwise go somewhere with no screen behind it. Naming one in
  `externalMonitor` still targets it, if that is what you want.
- **Switch lock costs one `hyprctl` call per settled switch**, debounced by
  120ms, because the compositor is the only reliable source for which screen
  has focus.
- **Empty workspaces vanish.** Hyprland destroys an empty workspace when it
  loses focus, so moving one that has no windows is a no-op by the time it
  lands.
- **A second monitor with nothing assigned to it.** Every active monitor needs
  some workspace on it. Point `externalMonitor` at something that does not
  match while a second display is plugged in and that display ends up showing
  an unmanaged workspace such as 11. Unplugging properly does not hit this.
- **This runs inside `omarchy-shell`.** If the shell is not running, the
  arrangement is not applied. It is re-applied at shell startup.
- **Overlap with `monitors.lua`.** Static `hl.workspace_rule` entries in
  `~/.config/hypr/` are replaced by this plugin's rules for any workspace it
  manages, since a later rule for the same workspace wins.

## Development

```bash
node test/model.test.js       # pure logic in Model.js
omarchy plugin validate .     # manifest against the schema the shell enforces
```

`Model.js` holds every decision — which monitor is which, which workspaces
pair, what Lua to emit — and touches neither QML nor a process, so it is
testable under plain `node`. `Service.qml` owns the Hyprland IPC and the
debounces. `Panel.qml` owns the bar icon and the popup, and writes to
`shell.json` rather than talking to Hyprland itself: one writer, one actor.

## License

MIT
