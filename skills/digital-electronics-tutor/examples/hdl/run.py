#!/usr/bin/env python3
"""Run the Verilog examples with an existing Icarus Verilog installation."""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile


def main():
    tools = {}
    for name in ("iverilog", "vvp"):
        location = shutil.which(name)
        if location is None:
            print(f"缺少 {name}。请先让当前环境能找到 Icarus Verilog。", file=sys.stderr)
            return 127
        tools[name] = str(Path(location).resolve())

    source = Path(__file__).resolve().parent
    sources = [source / name for name in ("full_adder.v", "dff.v", "tb_digital.sv")]
    for path in sources:
        if not path.is_file():
            print(f"找不到源文件 {path.name}。若从 Gemini 导入包取出源码，请先恢复原后缀。", file=sys.stderr)
            return 2

    run_dir = Path(tempfile.mkdtemp(prefix="digital-rtl-"))
    print(f"仿真输出目录 {run_dir}", flush=True)
    compiled = run_dir / "digital.vvp"
    try:
        subprocess.run([tools["iverilog"], "-g2012", "-Wall", "-s", "tb_digital",
                        "-o", str(compiled), *map(str, sources)], cwd=run_dir, check=True)
        subprocess.run([tools["vvp"], str(compiled)], cwd=run_dir, check=True)
    except subprocess.CalledProcessError as exc:
        return exc.returncode if exc.returncode >= 0 else 128 - exc.returncode
    except OSError as exc:
        print(f"启动仿真工具失败。{exc}", file=sys.stderr)
        return 126

    print(f"波形 {run_dir / 'digital.vcd'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
