"""Render the complete scene from local production assets."""

from pathlib import Path

from acting import draw, scene
from art.driver import insert
from preview import expressions, sheet
from sound import sound
from studio import render
from subtitles import write

work = Path("work")
out = Path("out")
work.mkdir(exist_ok=True)
out.mkdir(exist_ok=True)
sound(scene, work)
render(draw, work / "mix.wav", out / "ACTING_18s.mp4", scene["frames"])
sheet(
    [0, 31, 90, 144, 180, 223, 270, 306, 309, 314, 360, 420, 450, 478, 495, 525],
    4,
    360,
    out / "ACTING_contact.jpg",
)
write(scene)
expressions()
for wheel in (False, True):
    insert(wheel)
