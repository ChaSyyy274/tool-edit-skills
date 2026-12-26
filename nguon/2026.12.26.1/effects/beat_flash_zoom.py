SKILL = {"id": "beat_flash_zoom", "name": "Chớp zoom theo nhịp", "kind": "effect",
         "params": {"beat": 0.5, "zoom": 0.08, "flash": 0.22}}


def ffmpeg_filter(params, clip):
    """Mỗi nhịp (`beat` giây) hình phóng nhẹ rồi về, kèm chớp sáng ngắn. Hợp đoạn ôn kỷ niệm cắt nhanh cuối năm."""
    b = max(0.2, float(params["beat"]))
    z = max(0.0, min(0.5, float(params["zoom"])))
    a = max(0.0, min(0.6, float(params["flash"])))
    w, h = int(params.get("_w", 1080)), int(params.get("_h", 1920))
    e = f"pow(1-mod(t\\,{b})/{b}\\,3)"
    k = f"(1+{z}*{e})"
    return (f"scale=w='trunc({w}*{k}/2)*2':h='trunc({h}*{k}/2)*2':eval=frame,crop={w}:{h},"
            f"eq=brightness='{a}*pow(1-mod(t\\,{b})/{b}\\,6)':eval=frame")
