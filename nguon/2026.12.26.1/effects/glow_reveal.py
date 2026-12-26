import itertools

SKILL = {"id": "glow_reveal", "name": "Loé sáng lộ diện", "kind": "effect", "params": {"time": 0.9, "strength": 1.0}}
_N = itertools.count()


def ffmpeg_filter(params, clip):
    """Cảnh hiện ra từ quầng sáng vàng rực rồi trong dần (khoảnh khắc 'Chào 2027', lộ kết quả)."""
    d = max(0.1, float(params["time"]))
    a = max(0.0, min(1.5, float(params["strength"])))
    k = next(_N)
    e = f"pow(max(0\\,1-T/{d})\\,2)"
    return (f"format=gbrp,split[glr{k}b][glr{k}g];"
            f"[glr{k}g]gblur=sigma=26:steps=2,colorchannelmixer=rr=1.15:gg=0.98:bb=0.7[glr{k}l];"
            f"[glr{k}b][glr{k}l]blend=all_expr='min(255\\,A+(B*0.9+70)*{a:.3f}*{e})'")
