"""练习用的第一个程序：改点东西，然后提交试试。"""


def greet(name: str) -> str:
    """返回一句问候语。"""
    return f"你好，{name}！这是我在 Git 里提交的第一段代码。"


def main() -> None:
    print(greet("GitHub"))
    for i in range(1, 4):
        print(f"第 {i} 次练习")


if __name__ == "__main__":
    main()
