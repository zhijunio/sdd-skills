# 查询与抽取技法

`brain.py` 是可选工具。普通发想可直接使用离线选择器或按目标推荐技法。需要精确筛选或随机抽取时，用 Python 3.11 或更高版本运行以下命令。

```sh
python3 "{skill-root}/scripts/brain.py" categories
python3 "{skill-root}/scripts/brain.py" list --category deep
python3 "{skill-root}/scripts/brain.py" random --category deep -n 4
python3 "{skill-root}/scripts/brain.py" show "Five Whys"
```

`list` 可重复传入 `--category`，也可传 `--all`。`show` 支持技法的英文键和中文显示名。默认技法库位于 `assets/brain-methods.csv`。

默认库提供中文名称和说明；要查询英文版，可在子命令前指定 `--file`：

```sh
python3 "{skill-root}/scripts/brain.py" --file "{skill-root}/assets/brain-methods.en.csv" list --category deep
```

两份 CSV 保持相同的类别、英文技法键和条目顺序。`display_name` 是面向读者的名称；`technique_name` 是稳定的英文查询键。
