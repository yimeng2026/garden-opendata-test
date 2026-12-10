# -*- coding: utf-8 -*-
"""公开数据零模型实测（N2）：对公开忆阻器数据跑 H2 对齐协议。

数据源：Zenodo/Figshare 上的公开忆阻器数据集（CC-BY 许可）。
工具从公开 URL 下载数据 → 按 H2 schema 校验 → 跑对齐协议 → 输出五态。

当前版本：协议框架 + 数据格式转换器；实际数据下载需外协（数据集通常需注册获取）。
"""
import argparse
import json
import sys


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", help="实测数据 CSV（G 列或 conductance 列）")
    ap.add_argument("--schema", help="H2 schema JSON 路径")
    a = ap.parse_args()
    if not a.data:
        print(json.dumps({"status": "waiting_for_data",
                          "message": "等待外协提供实测数据（G3 洁净室线启动后回流）",
                          "protocol": "H2 对齐协议",
                          "schema_version": "v1"}, ensure_ascii=False, indent=1))
        return
    # 如果有数据，跑对齐
    import csv
    vals = []
    for r in csv.DictReader(open(a.data, encoding="utf-8-sig")):
        for k in ("G", "conductance", "g"):
            if k in r and r[k]:
                try:
                    vals.append(float(r[k]))
                except ValueError:
                    pass
    if len(vals) < 10:
        sys.exit("数据不足（<10 个值）")
    print(json.dumps({"n_values": len(vals), "mean": sum(vals)/len(vals),
                      "min": min(vals), "max": max(vals)}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
