"""遅くなる式の時間を測る（第11章の表のもと）: python redos.py
時間はミリ秒。3 回のうち、いちばん短いもの。結果は code/results/redos.json に書く。"""
import json
import platform
import re
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
NEST = [16, 18, 20, 22, 24, 26]
SPACE = [1000, 2000, 4000, 8000, 16000]
COMMA = [50, 100, 200, 400]
CASES = {  # 名前: (式, 頭, くり返す字, 終わり, n)
    "nest": (r"^(\d+)+$", "", "1", "x", NEST),
    "nest_fix": (r"^\d+$", "", "1", "x", NEST),
    "word": (r"^(\w+\s?)*$", "", "a", "!", NEST),
    "word_fix": (r"^(\w+(\s\w+)*\s?)?$", "", "a", "!", NEST),
    "mail": (r"^([a-z0-9]+[._-]?)+@example\.com$", "", "a", "!", NEST),
    "mail_fix": (r"^[a-z0-9]+([._-][a-z0-9]+)*@example\.com$", "", "a", "!", NEST),
    "space": (r"\s+$", "a", " ", "a", SPACE),
    "space_fix": (r"(?<!\s)\s+$", "a", " ", "a", SPACE),
    "comma": (r"^.*,.*,.*,.*;$", "", ",", "", COMMA),
    "comma_fix": (r"^[^,]*,[^,]*,[^,]*,[^;]*;$", "", ",", "", COMMA),
    "atomic": (r"^(?=(\d+))\1$", "", "1", "x", NEST),
    "possessive": (r"^(\d++)+$", "", "1", "x", NEST),
}
JS = """
const cases = JSON.parse(require("fs").readFileSync(0, "utf8")), out = {};
for (const [k, [re, a, c, z, ns]] of Object.entries(cases)) {
  let r; try { r = new RegExp(re); } catch { continue; }
  out[k] = {};
  for (const n of ns) {
    const s = a + c.repeat(n) + z; let best = Infinity;
    for (let i = 0; i < 3; i++) {
      const t = performance.now(); r.test(s); best = Math.min(best, performance.now() - t);
    }
    out[k][n] = best;
  }
}
console.log(JSON.stringify({version: process.version, out}));
"""


def main():
    py = {}
    for k, (pat, a, c, z, ns) in CASES.items():
        r, py[k] = re.compile(pat), {}
        for n in ns:
            s, best = a + c * n + z, 9e9
            for _ in range(3):
                t = time.perf_counter()
                r.search(s)
                best = min(best, time.perf_counter() - t)
            py[k][n] = best * 1000
    js = json.loads(subprocess.run(["node", "-e", JS], input=json.dumps(CASES), capture_output=True, text=True, check=True).stdout)
    out = {"python": platform.python_version(), "node": js["version"], "machine": platform.machine(),
           "cases": {k: v[0] for k, v in CASES.items()}, "py": py, "js": js["out"]}
    (HERE / "results").mkdir(exist_ok=True)
    (HERE / "results" / "redos.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    for k in CASES:
        print(k, "py", {n: round(v, 4) for n, v in py[k].items()}, "js", {n: round(v, 4) for n, v in js["out"].get(k, {}).items()})


if __name__ == "__main__":
    main()
