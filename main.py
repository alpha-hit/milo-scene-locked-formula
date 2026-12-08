#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

A studio-ready formula for producing "Milo the Orange Cat and the Rain
Lantern" as a short AI animation: one locked character, one locked sound
world, one locked look, applied scene by scene from the first rainy
street to the lantern's glow.

Run: python3 main.py
Output: the full formula, printed to stdout. Deterministic, offline,
standard library only.
"""

# ---------------------------------------------------------------- locks
# These three blocks are pasted VERBATIM into every scene prompt.
# Nothing in them ever changes between scenes. That is the lock.

CHARACTER_LOCK = (
    "Milo: a small orange tabby cat, warm ginger coat with darker tabby "
    "stripes, three dark stripes on each cheek, cream chest and muzzle, "
    "large round green eyes, pink nose, red knitted scarf with one "
    "frayed end, damp fur tips in the rain"
)

SOUND_LOCK = (
    "Sound: soft rain falling on cobblestones, distant low thunder, "
    "Milo's paws padding on wet stone, solo music-box piano in C major "
    "at 72 BPM, no spoken dialogue, title cards only"
)

LOOK_LOCK = (
    "Look: soft 3D storybook render, warm amber key light against cool "
    "blue rain, palette amber #F5A623, slate blue #2E4A6B, lantern gold "
    "#FFF3D6, 16:9, 24 fps, shallow depth of field, gentle film grain 8%"
)

NEGATIVE = (
    "no extra cats, no second scarf, no blue eyes, no daylight, "
    "no modern cars, no text in frame, no watermark, no jump cuts, "
    "no changing scarf colour, no rain that stops mid-scene"
)

# Every scene is exactly 4 seconds; scenes join with a 12-frame
# cross-dissolve. Nothing else changes the cut.

# ---------------------------------------------------------------- template

TEMPLATE = """SCENE PROMPT TEMPLATE (copy, fill only the [bracketed] slots):
{character}
[SHOT: {shot}] [ACTION: {action}] [SETTING: {setting}]
[LIGHT: {light}] [MOOD: {mood}]
{sound}
{look}
Negative: {negative}"""

WORKFLOW = [
    "1. LOCK SHEET FIRST: render one Milo reference still (front, side, "
    "close-up of the scarf) and pin it. Every later prompt reuses the "
    "reference image and the CHARACTER_LOCK above, word for word.",
    "2. STORYBOARD: sketch the 7 scenes below as stills before any video "
    "is generated, so the arc (rain -> lantern glow) reads on paper.",
    "3. STILL PASS: generate one key still per scene with seed 4242, "
    "then check Milo's eyes, scarf and stripe pattern against the lock "
    "sheet. Regenerate any still that drifts; never patch the lock.",
    "4. MOTION PASS: animate each approved still (image-to-video, 4 s "
    "per scene) with camera motion only from the scene's shot line.",
    "5. SOUND PASS: lay the rain bed first, then the music-box piano, "
    "then foley. Keep the rain at -18 dB and the piano at -12 dB in "
    "every scene so the mix never jumps.",
    "6. CONTINUITY CHECK: play scenes back to back and tick the "
    "checklist -- same eyes, same scarf, same palette, same rain, "
    "same piano tempo. Fix the scene, never the lock.",
    "7. FINISH: title card, 1.5 s fade from black at the start, 2 s "
    "hold on the lantern glow at the end, export 1080p, 24 fps.",
]

TOOLCHAIN = [
    "Image / reference stills: image model with reference-image input, "
    "seed 4242, CFG 7.0, aspect 16:9, style preset 'soft 3D storybook'.",
    "Video: image-to-video generator, 4 s per scene, motion strength "
    "0.35 (gentle; Milo must never run faster than a trot), camera "
    "moves only as the shot line directs, fixed seed 4242.",
    "Sound: rain bed loop (10 min, -18 dB), music-box piano rendered "
    "at 72 BPM in C major, foley recorded or library-sourced, mixed "
    "in a DAW at -14 LUFS integrated.",
    "Edit: NLE timeline, one 4 s clip per scene, 12-frame cross-dissolve "
    "between scenes, no speed ramps, no filters after the grade.",
    "Grade: single LUT for the whole film -- warm amber lifted, blue "
    "shadows, 8% grain added last, identical on every clip.",
]

# ---------------------------------------------------------------- scenes
# (shot, action, setting, light, mood)

SCENES = [
    ("1. The First Rainy Street",
     "wide tracking shot at cat height, slow push-in",
     "Milo trots down a narrow cobbled street, pausing under a dripping awning",
     "old town street at dusk, closed shutters, puddles mirroring warm windows",
     "cool blue street light, one warm window glow ahead",
     "lonely but curious"),
    ("2. The Shuttered Lantern Shop",
     "medium shot, static, slight low angle",
     "Milo sits before a dark lantern shop and paws at the shutter",
     "a tiny shopfront with a painted lantern sign, rain beading on the glass",
     "faint gold light leaking under the door",
     "hopeful, hushed"),
    ("3. The Lantern-Maker's Window",
     "close-up through glass, slow rack focus",
     "an old lantern-maker lights a paper lantern inside; Milo watches, nose to glass",
     "workshop shelves of unlit lanterns, tools, warm lamplight",
     "warm interior glow against the blue street",
     "wonder"),
    ("4. Milo Carries the Lantern",
     "low tracking shot behind Milo, steady",
     "Milo carries a small paper lantern by its handle, trotting through the rain",
     "wet alley, lantern swinging, light pooling on the cobbles",
     "the lantern is now the key light, gold on wet stone",
     "brave, determined"),
    ("5. The Old Stone Bridge",
     "wide shot, slow crane up",
     "Milo crosses the arched bridge, lantern held high, rain easing",
     "river below, mist rising, town lights behind",
     "lantern gold widening, blue rain thinning",
     "quiet triumph"),
    ("6. The Hilltop",
     "medium-wide shot, slow push-in",
     "Milo climbs the last steps and sets the lantern on the hilltop post",
     "hilltop overlooking the town, rain stopped, clouds parting",
     "first starlight, lantern flame catching",
     "tender, held breath"),
    ("7. The Lantern's Glow",
     "wide shot, slow pull-back, hold 2 s",
     "Milo curls beside the glowing lantern as its light spreads over the town",
     "the whole town lit window by window in warm gold",
     "lantern gold floods the frame, blue night turns warm",
     "warm, home at last"),
]


def render_scene(title, shot, action, setting, light, mood):
    return (
        f"{title}  (4 s, 12-frame dissolve in)\n"
        f"  {CHARACTER_LOCK}\n"
        f"  SHOT: {shot}\n"
        f"  ACTION: {action}\n"
        f"  SETTING: {setting}\n"
        f"  LIGHT: {light}\n"
        f"  MOOD: {mood}\n"
        f"  {SOUND_LOCK}\n"
        f"  {LOOK_LOCK}\n"
        f"  Negative: {NEGATIVE}\n"
    )


WHY_IT_HOLDS = [
    "One sentence carries the character, so no scene can invent a new cat.",
    "One fixed seed (4242) and one reference still carry the face and scarf.",
    "One rain bed and one piano tempo carry the sound, so the mix cannot jump.",
    "One palette and one LUT carry the look, so dusk never turns to daylight.",
    "The lantern is the only light that changes -- it grows scene by scene, "
    "so the story's arc is visible as a lighting arc.",
]


def main():
    parts = []
    parts.append("SCENE-LOCKED: THE MILO ANIMATION FORMULA")
    parts.append("Film: Milo the Orange Cat and the Rain Lantern")
    parts.append("")
    parts.append("== 1. PROMPT TEMPLATE ==")
    parts.append(TEMPLATE.format(
        character=CHARACTER_LOCK, shot="[camera move]",
        action="[what Milo does]", setting="[where]",
        light="[lighting]", mood="[feeling]",
        sound=SOUND_LOCK, look=LOOK_LOCK, negative=NEGATIVE))
    parts.append("")
    parts.append("== 2. WORKFLOW ==")
    parts.append("\n".join(WORKFLOW))
    parts.append("")
    parts.append("== 3. TOOLCHAIN AND SETTINGS ==")
    parts.append("\n".join(TOOLCHAIN))
    parts.append("")
    parts.append("== 4. SCENE BY SCENE (7 scenes, 4 s each, 28 s total) ==")
    for scene in SCENES:
        parts.append(render_scene(*scene))
    parts.append("== 5. WHY THE LOCK HOLDS ==")
    parts.append("\n".join(WHY_IT_HOLDS))
    parts.append("")
    parts.append("== 6. LOCK CHECKLIST (check every scene before export) ==")
    parts.append("- Milo: orange tabby, green eyes, red scarf, frayed end")
    parts.append("- Sound: rain -18 dB, piano 72 BPM C major, no dialogue")
    parts.append("- Look: amber/blue/gold palette, 16:9, 24 fps, grain 8%")
    parts.append("- Story: rain street -> shop -> maker -> carry -> bridge "
                 "-> hilltop -> lantern glow")
    print("\n".join(parts))


if __name__ == "__main__":
    main()
