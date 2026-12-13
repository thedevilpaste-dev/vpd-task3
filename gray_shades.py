def _parse_hex_rgb(hex_color: str) -> tuple[int, int, int]:
    """Проверяет формат '#HHHHHH' и возвращает кортеж (R, G, B)."""
    if not isinstance(hex_color, str) or len(hex_color) != 7:
        raise ValueError("Цвет должен быть строкой формата '#HHHHHH'.")
    if not hex_color.startswith("#"):
        raise ValueError("Строка цвета должна начинаться с '#'.")
    try:
        red = int(hex_color[1:3], 16)
        green = int(hex_color[3:5], 16)
        blue = int(hex_color[5:7], 16)
    except ValueError as err:
        raise ValueError("Недопустимые hex-символы в коде цвета.") from err
    return red, green, blue


def is_gray(hex_color: str) -> bool:
    """Определяет, является ли цвет оттенком серого (R == G == B)."""
    red, green, blue = _parse_hex_rgb(hex_color)
    return red == green == blue


def to_gray(hex_color: str) -> tuple[int, int, int]:
    """Возвращает добавки (dR, dG, dB) для приведения цвета к серому."""
    red, green, blue = _parse_hex_rgb(hex_color)
    target = max(red, green, blue)
    return target - red, target - green, target - blue


if __name__ == "__main__":
    gray_sample = "#F0F0F0"
    color_sample = "#666999"
    print(f"is_gray('{gray_sample}') -> {is_gray(gray_sample)}")
    print(f"is_gray('{color_sample}') -> {is_gray(color_sample)}")
    print(f"to_gray('{color_sample}') -> {to_gray(color_sample)}")
