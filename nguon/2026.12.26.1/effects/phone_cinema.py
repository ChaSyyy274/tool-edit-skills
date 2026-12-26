SKILL = {"id": "phone_cinema", "name": "Điện ảnh quay điện thoại", "kind": "effect",
         "params": {"grain": 5, "bars": 0.0, "fade": 0.03}}


def ffmpeg_filter(params, clip):
    """Một tông màu phim cho video điện thoại: vùng tối nâng nhẹ và hơi xanh, da ấm, sáng dịu, hạt mịn.

    bars > 0: thêm hai dải đen trên / dưới (tỉ lệ chiều cao, ví dụ 0.08)."""
    g = max(0, int(params["grain"]))
    f = max(0.0, min(0.2, float(params["fade"])))
    b = max(0.0, min(0.3, float(params["bars"])))
    out = (f"curves=all='0/{f:.3f} 0.25/0.22 0.7/0.73 1/0.95',"
           f"colorbalance=rs=-0.03:bs=0.05:rm=0.03:bm=-0.03:rh=0.04:bh=-0.05,"
           f"eq=saturation=0.92,noise=alls={g}:allf=t")
    if b > 0:
        out += f",drawbox=x=0:y=0:w=iw:h=ih*{b:.3f}:color=black:t=fill,drawbox=x=0:y=ih*{1 - b:.3f}:w=iw:h=ih*{b:.3f}:color=black:t=fill"
    return out
