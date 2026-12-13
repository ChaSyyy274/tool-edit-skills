SKILL = {"id": "digicam_y2k", "name": "Máy ảnh số Y2K", "kind": "effect", "params": {"grain": 10, "fade": 0.06, "saturation": 0.88}}


def ffmpeg_filter(params, clip):
    """Kiểu máy ảnh số đời 2000 (digicam): đen nâng nhẹ, màu hơi nhạt, hạt nhiễu, tối viền nhẹ."""
    g = max(0, int(params["grain"]))
    f = float(params["fade"])
    s = float(params["saturation"])
    return (f"eq=saturation={s:.3f}:contrast=1.04,"
            f"curves=all='0/{f:.3f} 0.5/0.52 1/0.97',"
            f"noise=alls={g}:allf=t,vignette=PI/5")
