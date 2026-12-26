SKILL = {"id": "dolly_in", "name": "Đẩy máy chậm (dolly)", "kind": "effect", "params": {"scale": 1.12, "time": 3.0}}


def ffmpeg_filter(params, clip):
    """Phóng rất chậm và đều suốt `time` giây, cảm giác máy quay tiến vào (cinematic)."""
    s = float(params["scale"])
    d = max(0.2, float(params["time"]))
    w, h = int(params.get("_w", 1080)), int(params.get("_h", 1920))
    z = f"(1+({s}-1)*min(t/{d}\\,1))"
    return f"scale=w='trunc({w}*{z}/2)*2':h='trunc({h}*{z}/2)*2':eval=frame,crop={w}:{h}"
