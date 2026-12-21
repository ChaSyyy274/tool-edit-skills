SKILL = {"id": "rise_back", "name": "Bật lên từ dưới + nảy", "kind": "motion", "params": {"in_time": 0.42, "dist": 140}}


def ffmpeg_motion(params, clip):
    """Chữ bật từ dưới lên, vượt nhẹ quá vị trí rồi về đúng chỗ (ease-out-back), hợp chữ nhấn / giá."""
    d = float(params["in_time"])
    k = float(params["dist"])
    p = f"min(T/{d}\\,1)"
    back = f"(1+2.70158*pow({p}-1\\,3)+1.70158*pow({p}-1\\,2))"
    return {
        "pre": f"fade=t=in:st={{start}}:d={d / 2}:alpha=1",
        "x": "{cx}-overlay_w/2",
        "y": f"{{cy}}-overlay_h/2+{k}*(1-{back})",
    }
