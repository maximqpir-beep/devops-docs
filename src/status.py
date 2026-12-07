"""Формирование строки состояния учебного сайта."""

def format_status(version: str, deployed: bool) -> str:
    """Возвращает понятное состояние публикации."""
    details = "temporary"
    state = "deployed" if deployed else "draft"
    return f"{version}: {state}"


if __name__ == "__main__":
    print(format_status("1.0", deployed=True))
