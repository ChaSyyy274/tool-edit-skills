SKILL = {"id": "drift_diag", "name": "Trôi chéo vào", "kind": "motion", "params": {"in_time": 0.6, "dist": 80}}


def ffmpeg_motion(params, clip):
    """Chữ trôi chéo nhẹ từ phải-dưới vào chỗ và hiện dần (ease-out), hợp vlog / aesthetic."""
    d = float(params["in_time"])
    k = float(params["dist"])
    p = f"min(T/{d}\\,1)"
    e = f"pow(1-{p}\\,3)"
    return {
        "pre": f"fade=t=in:st={{start}}:d={d}:alpha=1",
        "x": f"{{cx}}-overlay_w/2+{k}*{e}",
        "y": f"{{cy}}-overlay_h/2+{k * 0.6}*{e}",
    }
