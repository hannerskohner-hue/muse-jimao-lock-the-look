import os

TEXT = (
    "LOCK-THE-LOOK (original character: Pip, teal-hooded fox cub). "
    "1) REFERENCE SHEET: front/side/back, 6 expressions, 4 poses, palette hexes, "
    "proportions (head:body 1:2), outfit + prop; freeze as ref.png. "
    "2) IDENTITY BLOCK in every prompt, verbatim: 'Pip, teal hood, cream muzzle, "
    "amber eyes, brass bell, flat 2D storybook, thick outline' + seed 4242. "
    "3) SHOT: '[identity], [action], [place], [camera: wide/medium/close], "
    "[lighting], [mood] --ref ref.png --seed 4242'; negative: 'extra limbs, outfit change, "
    "style drift, text'. "
    "4) CONTINUITY: same ref/seed/LoRA (0.7); wardrobe, props, background reused; "
    "shot N+1 first frame = shot N last frame. "
    "5) SOUND: one cloned voice, dialogue timed to mouth shapes, music -18 LUFS, SFX on beats. "
    "6) QC: face/hood/bell each frame, deflicker, 24fps, upscale 1080x1920, H.264. "
    "FIX: drift -> raise ref weight; flicker -> lower motion; lip-sync -> retime audio."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
