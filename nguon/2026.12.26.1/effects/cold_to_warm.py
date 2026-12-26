SKILL = {"id": "cold_to_warm", "name": "Lạnh sang ấm", "kind": "effect", "params": {"at": 1.0}}


def ffmpeg_filter(params, clip):
    """Mở đầu lạnh, nhạt màu; tới giây `at` bật sang ấm, tươi. Dùng cho trước / sau hoặc lộ diện mùa lễ."""
    a = max(0.0, float(params["at"]))
    c, w = f"enable='lt(t\\,{a})'", f"enable='gte(t\\,{a})'"
    return (f"colorbalance=rm=-0.08:bm=0.1:bh=0.06:{c},eq=saturation=0.5:brightness=-0.03:{c},"
            f"colorbalance=rm=0.08:bm=-0.08:rh=0.05:bh=-0.05:{w},eq=saturation=1.2:contrast=1.05:{w}")
