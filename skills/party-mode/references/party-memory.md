# Party Memory

Party memory 记录跨 session 仍然有价值的关系、动态、回调和结果。它是每个 party 独立的 append-only 记忆，不是逐字 transcript。

## 位置

默认位置是：

```text
{memory_dir}/{party-id}/memory.md
```

`memory_dir` 默认是 `docs/party-mode/memories`。可以在 `[settings]` 或 party 配置中覆盖。

## 进入房间时读取

运行：

```sh
python3 "{skill-root}/scripts/party_memory.py" recall \
  --dir "{memory_dir}" \
  --party "{party-id}"
```

如果文件存在，不要把原文全部塞进房间。先压缩成几百字以内的当前状态摘要，再让摘要影响角色的开场温度、关系、未决线程和回调。

角色应当像记得过去一样自然行动，不要说“我读取了记忆文件”，也不要把记忆加载过程告诉用户。

## 什么时候写

当以下内容足以影响未来讨论时写入：

- 一次改变关系温度的冲突或联盟；
- 一句值得未来回调的话；
- 一个决定或结果；
- 从一开始就明确的主题和初始动态；
- 一个可能再次出现的新角色。

建议在有几次真实交换后写入一条最小动态，随后只在真正有记忆价值的时刻追加。收尾时补充最终结果和尚未记录的重要瞬间。

## 写入格式

```sh
python3 "{skill-root}/scripts/party_memory.py" remember \
  --dir "{memory_dir}" \
  --party "{party-id}" \
  --type <dynamic|moment|callback|outcome> \
  --text "<一句简洁、以房间自己的判断写成的记忆>" \
  --by <可选角色 id>
```

例子：

```text
- (dynamic) Aria 和 Grumbal 在是否重写接口上仍未和解。
- (callback by user) Nora 把“先让用户完成一次任务”叫作房间的验收仪式。
- (outcome) 房间决定先交付导出能力，再做仪表盘。
```

写入应当静默完成。脚本不存在或写入失败时，不要因为记忆阻塞圆桌。

## 忘记

文件只追加，不做就地删除。要清除某个 party 的记忆，删除对应的 party 文件夹；要纠正错误记忆，追加一条明确覆盖旧状态的新记忆。
