SKILL = {"id": "handheld", "name": "Cầm tay tự nhiên", "kind": "effect", "params": {"amount": 0.012, "speed": 1.0}}


def ffmpeg_filter(params, clip):
    """Khung trôi rất nhẹ như cầm máy bằng tay (kiểu UGC / phim tài liệu), khác 'Rung' là chậm và mềm."""
    a = max(0.0, min(0.05, float(params["amount"])))
    s = max(0.1, float(params["speed"]))
    w, h = int(params.get("_w", 1080)), int(params.get("_h", 1920))
    z = 1 + 2.4 * a
    return (f"scale=w=trunc({w}*{z:.4f}/2)*2:h=trunc({h}*{z:.4f}/2)*2,"
            f"crop={w}:{h}:"
            f"x='(iw-ow)/2*(1+0.6*sin(t*{1.7 * s:.3f})+0.35*sin(t*{3.9 * s:.3f}+1))':"
            f"y='(ih-oh)/2*(1+0.6*sin(t*{1.3 * s:.3f}+2)+0.35*sin(t*{4.7 * s:.3f}))'")
