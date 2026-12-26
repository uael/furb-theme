# Themes, a kit of [furb](https://github.com/uael/furb2)

`/theme` shows the themes, and the page takes the colors of the row where you stand. enter keeps them for each of your windows, and esc brings back those of before.

To begin, type `/install uael/furb-theme`.

Your own colors lie over each theme, and a theme of your own stands beside the others, in `furb.toml`. A color is `"#dark/#light"`, or one for both:

```toml
[kits.theme]
own = { accent = "#ff8800" }
themes = { dawn = { accent = "#11aa88/#007755", link = "#66aaff/#0055cc" } }
```

Another kit brings a theme by a setting `theme` of the type `table` in its `kit.toml`, whose `default` holds the colors.

`check.py` holds what a person sees of it, each with a planted fault. In the folder of furb: `PYTHONPATH=check uv run -q --no-project -p 3.14 --with pyte python -B ~/.furb/home/kits/theme/check.py`
