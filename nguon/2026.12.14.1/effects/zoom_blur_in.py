SKILL = {"id": "zoom_blur_in", "name": "Zoom nhoè mở cảnh", "kind": "effect", "params": {"scale": 1.3, "time": 0.35}}


def ffmpeg_filter(params, clip):
    """Mở cảnh bằng cú zoom từ to về vừa khung, nhoè trong lúc zoom (kiểu chuyển cảnh 'zoom blur')."""
    s = float(params["scale"])
    d = max(0.05, float(params["time"]))
    w, h = int(params.get("_w", 1080)), int(params.get("_h", 1920))
    p = f"min(t/{d}\\,1)"
    z = f"(1+({s}-1)*pow(1-{p}\\,3))"
    return (f"scale=w='trunc({w}*{z}/2)*2':h='trunc({h}*{z}/2)*2':eval=frame,crop={w}:{h},"
            f"gblur=sigma=14:steps=1:enable='lt(t\\,{d * 0.6})',"
            f"gblur=sigma=5:enable='between(t\\,{d * 0.6}\\,{d})'")
