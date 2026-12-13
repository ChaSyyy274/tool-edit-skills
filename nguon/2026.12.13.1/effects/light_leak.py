SKILL = {"id": "light_leak", "name": "Loé sáng phim", "kind": "effect", "params": {"strength": 0.22, "speed": 0.6}}


def ffmpeg_filter(params, clip):
    """Vệt sáng cam ấm trôi ngang khung hình (light leak), hợp vlog / aesthetic."""
    a = float(params["strength"])
    s = float(params["speed"])
    w = int(params.get("_w", 1080))
    # độ sáng thêm theo vị trí X, đỉnh sáng chạy ngang theo thời gian
    g = f"{a}*exp(-pow((X-mod(T*{s}*W\\,W*1.6)+W*0.3)/(W*0.35)\\,2))"
    return (f"format=yuv420p,geq=lum='clip(lum(X\\,Y)+255*{g}\\,0\\,255)':"
            f"cb='clip(cb(X\\,Y)-90*{g}\\,0\\,255)':cr='clip(cr(X\\,Y)+150*{g}\\,0\\,255)'")
