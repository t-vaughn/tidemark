# Tidemark

A dark color scheme for reading math and writing code.

I wanted to be able to read the subscript under a sum about as easily as I could read the rest of the sentence. I also wanted to be able to select a block of code and still read the comments. Those turned out to be useful tests for a color scheme.

![The same blue-gray background behind a typeset Fourier series and a Rust function that computes the gap on a cycle](examples/tidemark.png)

## Try it for a minute

From a checkout, run `./preview` in a true-color terminal with Python 3.10 or newer. It opens Mist and Tidemark side by side. Press **Tab** to pick a pane, **2** for Mist, **5** for Tide, or **7** for Tidemark. **Space** changes the sample, **s** switches to a single pane and **q** quits.

For a better test, try a file you know well in Helix.

```sh
./preview --helix path/to/file
```

Switch between **F2**, **F5** and **F7** without moving the text. Select a few lines with a comment in them. The preview uses a temporary theme configuration. Your file is open in a real editor, so ordinary edits still work. You can also run `./preview --terminal` to open a new Alacritty window with the colors applied for that session.

## How I picked the colors

1. **Hold the text still.** I compared the same paragraphs, shell output and Rust code across several palettes. For one pass I kept the foreground and syntax fixed and varied only the background, from charcoal to the deep teal of [Solarized](https://ethanschoonover.com/solarized/).
2. **Read the small print.** I set the same [heat equation example](examples/math.png) in Latin Modern at 11 pt. I liked Mist best, followed by Tide, Soft and Solarized Dark. Mist and Soft have almost identical text contrast. I liked the extra blue in Mist.
3. **Select some code.** I preferred Tide in the [editor comparison](examples/code.png). Its warmer, lighter comments held up when selected. A selected comment in Mist had a contrast ratio of 3.08 to 1. I kept Tide's syntax colors and adjusted the selection background to go with Mist.
4. **Put the two together.** In the [final comparison](examples/compare.pdf), look across the top row. The equations in Mist and Tidemark should look identical. The difference shows up in the italic note, the selected passage and the code on page two.

These were personal comparisons on my own screens. If you try it, I'd be interested in which sample you prefer, what font size you use and which part gets hard to read first.

## What changed

| Text | Background | Contrast |
|---|---|---:|
| Body `#d9d9d6` | Page `#1e2b31` | 10.27∶1 |
| Comment `#d0b28b` | Page `#1e2b31` | 7.21∶1 |
| Comment `#d0b28b` | Selection `#36454f` | 4.91∶1 |
| Keyword `#fa9575` | Selection `#36454f` | 4.54∶1 |

These are [relative luminance ratios](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) calculated from the sRGB values. They give you a way to check a specific color pair. They can't predict which theme you'll prefer.

## Install one theme at a time

The paths below assume the default Linux config directory. Keep your existing settings and merge only the relevant theme lines.

- **Helix** · Copy [helix.toml](themes/helix.toml) to `~/.config/helix/themes/tidemark.toml`. Try `:theme tidemark`, then set `theme = "tidemark"` at the top of your Helix config. It inherits the bundled Gruvbox theme.
- **Alacritty** · Copy [alacritty.toml](themes/alacritty.toml) to `~/.config/alacritty/tidemark.toml` and add that path to `general.import`, replacing any previous color theme import.
- **Zathura** · Merge [zathurarc](themes/zathurarc) into `~/.config/zathura/zathurarc`. Press **Ctrl+R** to toggle recoloring. Keep it off when viewing the comparison PDF, or run `./examples/view` to open it with a temporary config.
- **Zellij** · Merge the [theme block](themes/zellij.kdl) into your existing `themes` section and set `theme "tidemark"` at the top level.
- **btop** · Copy [btop.theme](themes/btop.theme) to `~/.config/btop/themes/tidemark.theme` and choose it under Options.
- **tofi** · Merge the [four color settings](themes/tofi.conf) into `~/.config/tofi/config`.

The full [palette](palette.json) includes editor roles and ANSI colors. Run `python3 check.py` to verify the colors and ratios. To rebuild the samples, run `python3 examples/build.py` with PyMuPDF, pdfLaTeX, Latin Modern, JetBrains Mono, Fontconfig and Poppler installed. The Solarized comparison uses Ethan Schoonover's original colors with sample-specific syntax assignments.
