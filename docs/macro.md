# Auto capturing screenshots (Windows only, optional)

`1080_macro_scrnsht.ahk` is an [AutoHotkey v2](https://www.autohotkey.com/) script that clicks through the game's pages and takes the screenshots for you. It needs Windows' built-in Win + PrtScn shortcut, which saves each screenshot as a PNG in `C:\Users\<you>\Pictures\Screenshots` (named `Screenshot (180).png`, `Screenshot (181).png`, ...). I have run it a few times. I am not responsible if clicking like this ever gets your account banned.

## Before you run it

- Install AutoHotkey v2. The script starts with `#Requires AutoHotkey v2.0`.
- Run the game in 1080p (1920x1080) and fill the screen. Every click position is an absolute screen coordinate recorded at that size, and `CROP_BOX` and the template icons assume 1080p screenshots too.
- The game window must be titled `hololive-Dreams` (a Unity window). If the script cannot find it, it does nothing.
- Start from the screen the first click expects. Take one screenshot on the first holomem in the main menu first, then watch a full cycle to confirm every click lands where it should.

## Controls

| Key | Action |
|---|---|
| `F1` | Start or stop the macro. Stopping takes effect within about 50 ms, between steps. |
| `F6` | Quit the script completely. |

A "Macro Started" tooltip stays on screen while the macro runs. It appears in the screenshots, but in the top-left of the dialog, above the area that `CROP_BOX` keeps.

## What one cycle does

1. Clicks `#next` at (1858, 554).
2. Double-clicks `#holomemboard` at (414, 564).
3. Clicks `#reset` at (534, 988) as a burst of 10 to 21 quick clicks, randomised, mostly 10 to 17.
4. Presses Win + PrtScn to save a screenshot of the "Reset the Holomem Board?" dialog.
5. Clicks `#exit reset` at (1555, 161) to close the dialog, then presses `Esc`.

It never clicks the dialog's own Reset button. It opens the dialog to capture the materials list, then closes it. Delays between steps are randomised at about 0.8 to 2 seconds each and add up to 5 to 10 seconds of waiting per cycle, on top of the click and glide time.

## Settings at the top of the script

| Setting | Meaning |
|---|---|
| `MouseSpeedMultiplier` | How fast the cursor glides. Higher is faster. Default `8`. |
| Click coordinates | The `SmoothClick(x, y)` lines in `PerformMacroTasks()`. Change them if your layout differs. |
| Burst sizes | The `Random(10, 13)`, `Random(14, 17)` and `Random(18, 21)` lines for the `#reset` click. |

## Loop counter

Every cycle adds 1 to a number in the Windows registry at `HKEY_CURRENT_USER\SOFTWARE\1080_macro_scrnsht.ahk`, value `i`. It is never reset automatically, so it counts cycles across all runs. Delete that registry value to start from 0.

## Then count the gems

```bash
python cube_counter.py Screenshots.zip
```

Point it at a zip of `Pictures\Screenshots`, at the folder itself, or at a 7z. Remove unrelated screenshots from that folder first, since every image in it is counted. See the [usage notes](./usage.md) for the flags and the detector settings.