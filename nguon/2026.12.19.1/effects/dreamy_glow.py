import itertools

SKILL = {"id": "dreamy_glow", "name": "Mơ màng chậm (bloom)", "kind": "effect", "params": {"glow": 0.35, "radius": 30, "fade": 0.05}}
_N = itertools.count()


def ffmpeg_filter(params, clip):
    """Hình mềm, sáng lan (bloom), đen hơi nâng, màu dịu: hợp cảnh quay chậm, khoảnh khắc nhẹ nhàng."""
    a = max(0.0, min(1.0, float(params["glow"])))
    r = max(2, int(params["radius"]))
    f = float(params["fade"])
    k = next(_N)
    return (f"format=gbrp,split[drm{k}b][drm{k}g];[drm{k}g]gblur=sigma={r}:steps=2[drm{k}l];"
            f"[drm{k}b][drm{k}l]blend=all_mode=screen:all_opacity={a:.3f},"
            f"curves=all='0/{f:.3f} 0.5/0.53 1/0.98',eq=saturation=0.9")
