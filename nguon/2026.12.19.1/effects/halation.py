import itertools

SKILL = {"id": "halation", "name": "Viền sáng phim (halation)", "kind": "effect", "params": {"strength": 0.45, "radius": 22}}
_N = itertools.count()


def ffmpeg_filter(params, clip):
    """Vùng sáng loé viền đỏ cam như phim nhựa (halation): tách vùng sáng, nhoè, nhuộm đỏ rồi cộng nhẹ lên hình."""
    a = max(0.0, min(1.0, float(params["strength"])))
    r = max(2, int(params["radius"]))
    k = next(_N)
    return (f"format=gbrp,split[hal{k}b][hal{k}g];"
            f"[hal{k}g]curves=all='0/0 0.6/0 1/1',gblur=sigma={r}:steps=2,"
            f"colorchannelmixer=rr=1:gg=0.35:bb=0.1[hal{k}l];"
            f"[hal{k}b][hal{k}l]blend=all_mode=screen:all_opacity={a:.3f}")
