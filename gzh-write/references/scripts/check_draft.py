#!/usr/bin/env python3
"""初稿正文机械检查入口（gzh-write 第 8 步用）。

截取初稿 md 的正文（第一个 --- 之前，备选标题/发布建议不在检查范围），
调用同目录 check_prose.py，并把「中文冒号」「破折号」两类移入边界豁免区
——这两类是语感清单许可的用户手法（破折号 ≤5 处水位），不计入内容报警。
"""
import pathlib
import subprocess
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent


def main() -> int:
    if len(sys.argv) < 2:
        print("用法：check_draft.py <初稿md路径>")
        return 2
    t = pathlib.Path(sys.argv[1]).read_text(encoding="utf-8")
    body = t.split("\n---\n")[0]
    with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
        f.write(body)
        tmp = f.name
    r = subprocess.run([sys.executable, str(HERE / "check_prose.py"), tmp],
                       capture_output=True, text=True)
    pathlib.Path(tmp).unlink()
    keep, exempt, items = [], [], 0
    for ln in r.stdout.splitlines():
        if ln.startswith("- 中文冒号") or ln.startswith("- 破折号"):
            exempt.append(ln)
        else:
            keep.append(ln)
            if ln.startswith("- "):
                items += 1
    if items == 0:
        keep = [ln for ln in keep if ln.strip() != "需要修改"]
    print("\n".join(keep))
    if exempt:
        print("\n边界豁免（用户手法，不计入；破折号 ≤5 处为语感清单水位）：")
        print("\n".join(exempt))
    return 1 if items else 0


if __name__ == "__main__":
    sys.exit(main())
