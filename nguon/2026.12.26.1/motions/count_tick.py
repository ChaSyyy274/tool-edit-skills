SKILL = {"id": "count_tick", "name": "Đếm ngược từng giây", "kind": "motion", "params": {"beat": 1.0, "zoom": 0.5, "in_time": 10.0}}


def ffmpeg_motion(params, clip):
    """Mỗi giây chữ dập từ to về vừa một lần, hợp số đếm ngược 3-2-1 hoặc chờ giao thừa.

    in_time = số giây còn dập (app chỉ sinh khung chuyển động trong khoảng này)."""
    b = max(0.2, float(params["beat"]))
    z = max(0.0, float(params["zoom"]))
    k = f"(1+{z}*pow(max(0\\,1-mod(T\\,{b})/{b * 0.35:.3f})\\,3))"
    return {
        "pre": f"fade=t=in:st={{start}}:d=0.08:alpha=1,scale=w='iw*{k}':h='ih*{k}':eval=frame",
        "x": "{cx}-overlay_w/2",
        "y": "{cy}-overlay_h/2",
    }
