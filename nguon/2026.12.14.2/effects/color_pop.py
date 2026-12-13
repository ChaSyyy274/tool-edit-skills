SKILL = {"id": "color_pop", "name": "Màu rực (color pop)", "kind": "effect", "params": {"saturation": 1.55, "contrast": 1.08}}


def ffmpeg_filter(params, clip):
    """Tăng bão hoà + tương phản nhẹ: món ăn, mỹ phẩm, sản phẩm trông 'ngon' hơn."""
    return f"eq=saturation={float(params['saturation']):.3f}:contrast={float(params['contrast']):.3f}"
