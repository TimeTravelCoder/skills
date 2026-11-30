#!/usr/bin/env python3
"""Check setup and hold for one single-cycle synchronous path, in ns."""

import argparse
from decimal import Decimal, InvalidOperation


def margins(period, cq_max, logic_max, setup, cq_min, logic_min, hold,
            skew=Decimal(0), setup_u=Decimal(0), hold_u=Decimal(0)):
    """Positive skew means the capture clock arrives later than launch."""
    fields = (period, cq_max, logic_max, setup, cq_min, logic_min, hold,
              skew, setup_u, hold_u)
    if not all(value.is_finite() for value in fields):
        raise ValueError("时序输入必须为有限数")
    if period <= 0 or min(cq_min, logic_min, setup_u, hold_u) < 0:
        raise ValueError("周期须大于零，最小延迟和不确定性须非负")
    if cq_max < cq_min or logic_max < logic_min:
        raise ValueError("最大延迟不能小于对应的最小延迟")
    minimum_period = cq_max + logic_max + setup + setup_u - skew
    setup_slack = period - minimum_period
    hold_slack = cq_min + logic_min - (skew + hold + hold_u)
    return setup_slack, hold_slack, minimum_period


def time_value(value):
    try:
        number = Decimal(value)
    except InvalidOperation as exc:
        raise argparse.ArgumentTypeError("请输入以 ns 为单位的数值") from exc
    if not number.is_finite():
        raise argparse.ArgumentTypeError("数值必须有限")
    return number


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for field in ("period", "cq-max", "logic-max", "setup", "cq-min", "logic-min", "hold"):
        parser.add_argument(f"--{field}", required=True, type=time_value)
    for field in ("skew", "setup-u", "hold-u"):
        parser.add_argument(f"--{field}", default=Decimal(0), type=time_value)
    try:
        setup, hold, minimum = margins(**vars(parser.parse_args()))
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))
    for label, slack in (("建立", setup), ("保持", hold)):
        result = "满足" if slack >= 0 else "违例"
        print(f"{label}裕量 {slack:+.4f} ns（{result}）")
    if minimum > 0:
        print(f"该路径建立约束的最小周期 {minimum:.4f} ns，频率上限 {1000 / minimum:.4f} MHz")
    else:
        print("该路径的建立约束未给出正的周期下界")
    return int(setup < 0 or hold < 0)


if __name__ == "__main__":
    raise SystemExit(main())
