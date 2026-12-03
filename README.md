# PiKVM 视频采集中断与恢复诊断系统

PiKVM 远程控制台失去视频输入时，快照服务仍可能返回 HTTP 200 和一张占位图。只统计请求成功率，会把这段时间算作视频正常。诊断程序读取一组按时间保存的快照响应，根据 uStreamer 的在线标志重建掉线区间，并记录信号恢复后的分辨率。

## 三次快照，一次信号中断

[demo.jsonl](project-extensions/remote-kvm-console/demo.jsonl) 每行对应一次采样，包含毫秒时间戳、HTTP 状态和响应头。

| 时间 | 快照响应 | 诊断动作 |
| --- | --- | --- |
| 0 ms | 200，在线，1280×720 | 记住最后一次在线分辨率 |
| 100 ms | 200，离线，占位图 640×480 | 打开掉线区间，保留此前的 1280×720 |
| 250 ms | 200，在线，1920×1080 | 关闭区间，记录恢复后的画面尺寸 |

输出中 `offline_ms=100`、`online_ms=250`、`elapsed_ms=150`。这 150 ms 是两次采样之间观测到的间隔，采样频率决定能定位到的时间精度。占位图的尺寸不会覆盖最后一次在线分辨率。

## 请求失败如何记录

对于 HTTP 200，程序读取 `X-UStreamer-Online`；在线时再解析宽高。连续离线样本共用一个区间。遇到 HTTP 503 等请求错误时，只递增 `http_error_count`；若此时已有掉线区间，同时增加该区间的 `transport_errors`。最后一次采样仍处于掉线状态时，记录保持开放，`unresolved` 为真。

## 本地重放

从仓库根目录执行，需要 Python 3.10 或更新版本，无需接入采集卡。样例以状态码 0 结束。回归测试还会在信号中断前后插入 HTTP 503，检查它们只计作请求错误，并验证未恢复区间的结束时间为空。

```sh
cd project-extensions/remote-kvm-console
python3 stream_recovery.py demo.jsonl
python3 -m unittest discover -v
```
