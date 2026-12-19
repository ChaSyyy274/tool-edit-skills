SKILL = {"id": "flip_in", "name": "Lật thẻ hiện ra", "kind": "motion", "params": {"in_time": 0.32}}


def ffmpeg_motion(params, clip):
    """Chữ lật ngang như lật thẻ (rộng từ 0 ra đủ, vượt nhẹ rồi về), hợp kiểu đổi chữ theo nhịp 'A vs B'."""
    d = float(params["in_time"])
    p = f"min(T/{d}\\,1)"
    back = f"(1+2.2*pow({p}-1\\,3)+1.2*pow({p}-1\\,2))"
    return {
        "pre": f"fade=t=in:st={{start}}:d={d * 0.4:.3f}:alpha=1,"
               f"scale=w='max(2\\,iw*max(0.02\\,{back}))':h=ih:eval=frame",
        "x": "{cx}-overlay_w/2",
        "y": "{cy}-overlay_h/2",
    }
