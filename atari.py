"""式が、どの文字に当たるかを見せる: python3 atari.py '式' '文章'

  python3 atari.py '\\d+(?=円)' 'りんご120円、3個で350円'
"""
import re
import sys


def show(pattern, text, flags=0):
    """当たりを 1 行に 1 つずつ。始め・終わりは、文字のすき間の番号（先頭が 0）"""
    n = 0
    for m in re.finditer(pattern, text, flags):
        n += 1
        print(n, m.start(), m.end(), repr(m[0]))
    if not n:
        print("当たりなし")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    show(sys.argv[1], sys.argv[2].replace("\\n", "\n"), re.M)
