SKILL = {"id": "soft_focus", "name": "Mờ mịn vào nét", "kind": "effect", "params": {"time": 0.5, "radius": 18}}


def ffmpeg_filter(params, clip):
    """Mở cảnh bằng hình nhoè rồi nét dần trong `time` giây (kiểu lấy nét máy ảnh)."""
    d = max(0.05, float(params["time"]))
    r = int(params["radius"])
    return f"gblur=sigma={r}:steps=2:enable='lt(t\\,{d})'" + \
        f",gblur=sigma={max(1, r // 3)}:enable='between(t\\,{d * 0.5}\\,{d})'"
