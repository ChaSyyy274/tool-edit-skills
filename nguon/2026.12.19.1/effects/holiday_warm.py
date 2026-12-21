import itertools

SKILL = {"id": "holiday_warm", "name": "Ấm áp mùa lễ", "kind": "effect", "params": {"warmth": 0.1, "sparkle": 0.35}}
_N = itertools.count()


def ffmpeg_filter(params, clip):
    """Tông mùa lễ cuối năm: ấm vàng, màu đậm hơn, điểm sáng toả nhẹ và lấp lánh theo thời gian."""
    w = float(params["warmth"])
    s = max(0.0, float(params["sparkle"]))
    k = next(_N)
    return (f"colorbalance=rm={w:.3f}:bm={-w:.3f}:rh={w * 0.6:.3f}:bh={-w * 0.8:.3f},"
            f"eq=saturation=1.15:contrast=1.04,format=gbrp,split[hol{k}b][hol{k}g];"
            f"[hol{k}g]curves=all='0/0 0.75/0 1/1',gblur=sigma=6[hol{k}l];"
            f"[hol{k}b][hol{k}l]blend=all_expr='min(255\\,A+B*{s:.3f}*(0.6+0.4*sin(T*6)))'")
