SKILL = {"id": "swing_left", "name": "Lao từ trái + nảy", "kind": "motion", "params": {"in_time": 0.4}}


def ffmpeg_motion(params, clip):
    """Chữ lao vào từ mép trái, vượt nhẹ qua tâm rồi về đúng chỗ (ease-out-back)."""
    d = float(params["in_time"])
    p = f"min(T/{d}\\,1)"
    back = f"(1+2.70158*pow({p}-1\\,3)+1.70158*pow({p}-1\\,2))"
    return {
        "pre": f"fade=t=in:st={{start}}:d={d / 2}:alpha=1",
        "x": f"-overlay_w+({{cx}}-overlay_w/2+overlay_w)*{back}",
        "y": "{cy}-overlay_h/2",
    }
