SKILL = {"id": "rise_fade", "name": "Nổi lên mờ dần", "kind": "motion", "params": {"in_time": 0.45, "dist": 60}}


def ffmpeg_motion(params, clip):
    """Chữ trồi lên một đoạn ngắn và hiện dần (ease-out), nhẹ nhàng cho phụ đề."""
    d = float(params["in_time"])
    k = float(params["dist"])
    p = f"min(T/{d}\\,1)"
    return {
        "pre": f"fade=t=in:st={{start}}:d={d}:alpha=1",
        "x": "{cx}-overlay_w/2",
        "y": f"{{cy}}-overlay_h/2+{k}*pow(1-{p}\\,3)",
    }
