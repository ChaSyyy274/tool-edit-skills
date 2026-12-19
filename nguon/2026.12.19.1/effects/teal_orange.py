SKILL = {"id": "teal_orange", "name": "Điện ảnh cam–xanh", "kind": "effect", "params": {"strength": 0.12}}


def ffmpeg_filter(params, clip):
    """Tông điện ảnh cam–xanh (teal & orange): vùng tối ngả xanh ngọc, vùng sáng / da ngả cam."""
    a = float(params["strength"])
    return (f"colorbalance=rs={-a:.3f}:gs={a * 0.3:.3f}:bs={a:.3f}:"
            f"rh={a * 0.8:.3f}:gh={a * 0.2:.3f}:bh={-a * 0.8:.3f},eq=contrast=1.06:saturation=1.1")
