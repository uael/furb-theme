"""What the kit theme holds, each on the real furb with a planted fault. In the folder of furb: PYTHONPATH=check uv run -q --no-project -p 3.14 --with pyte python -B ../furb-theme/check.py"""
import pathlib
from play import prove

HEAD = r"\x1b\[\d+;\d+H[^H]*38;2;%smfurb"  # the word furb in the accent, over his question or in the first row
FURB, PASTEL, SUNSET, DAWN = (HEAD % one for one in ("191;168;255", "203;166;247", "255;136;0", "17;170;136"))
OPENS = "theme window 9 | He chooses the colors of the window\nmodel say(\"It stands\")\nopen\nsend Go\nsee It stands\ntype /theme\nkey enter\nsee two-hues\n"
prove(str(pathlib.Path(__file__).parent), {
  "the page takes the colors of the row where he stands": (OPENS + f"raw {FURB}\nkey down\nraw {PASTEL}", ('keys.on == "Themes")', "False)")),
  "esc brings back the colors of before": (OPENS + f"key down\nraw {PASTEL}\nkey esc\nraw (?s){PASTEL}.*{FURB}\ngone two-hues", ('("esc", "go back", self.ends)', '("esc", "go back", lambda: keeps(lit()))')),
  "enter keeps them for each window": (OPENS + f"key down enter\ngone two-hues\nholds grep catppuccin $FURB_HOME/furb.toml\nkill window\nopen\nraw {PASTEL}", ("if trying.sent: send", "if None: send")),
  "the theme that is kept stays marked beside the lit one in a narrow window": (OPENS + "size 48x40\nkey down\nsee violet a… now", ('lead="  ", right=[*[("  now", "accent")] * (name == kept()), ', '*[("   now", "accent")] * (name == kept()), lead="  ", right=[')),
  "a press on a row keeps it": (OPENS + f"press soft pastels\nraw {PASTEL}\nholds grep catppuccin $FURB_HOME/furb.toml", ('press("theme"', 'press("none"')),
  "theme": (r"""theme window 9 | He moves through sets of colors with the page as the sample, enter keeps one, esc brings the old one back, and his own and those of kits stand beside them
file ../h/kits/sunset/kit.toml title = "Sunset"\nabout = "One more theme"\n[settings.theme]\ntitle = "Sunset"\ntype = "table"\ndefault = { accent = "#ff8800" }\nabout = "Its colors"\n
do {"do": "set", "name": "kits.theme.themes", "value": {"dawn": {"accent": "#11aa88/#007755"}}, "place": "person"}
model say("It stands")
open
send Go
see It stands
type /theme
key enter
see sunset
key up
raw """ + DAWN + "\nkey up\nraw " + SUNSET + r"""
do {"do": "set", "name": "kits.sunset.on", "value": false, "place": "person"}
window 1
gone sunset
see dawn
key esc
raw (?s)""" + f"{DAWN}.*{FURB}\ntype /theme\nkey enter\nsee two-hues\nkey down enter\ngone two-hues\nraw {PASTEL}\nholds grep catppuccin $FURB_HOME/furb.toml", ('.get("on")]', "]")),
  "what is no color is named, and his others lie over each theme": (r"""theme window 9 | His own colors
do {"do": "set", "name": "kits.theme.own", "value": {"accent": "#ff8800", "link": "red"}, "place": "person"}
open
see your own colors
see link = red. A color is written as
raw """ + SUNSET, ("if one_ not in told.told", "if None")),
  "the edge of his words has the accent that he chose": (r"""theme window 9 | His edge
do {"do": "set", "name": "kits.theme.own", "value": {"accent": "#ff8800"}, "place": "person"}
model say("It stands")
say Paint the edge
open
see It stands
raw 38;2;255;136;0m▕[^H]*Paint""", ('if "accent" in own', "if None")),
})
