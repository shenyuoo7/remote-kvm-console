# PiKVM 视频采集中断与恢复诊断系统

读取远程控制台采集服务的快照响应，还原视频源离线、恢复和分辨率变化的时间线。将 HTTP 请求错误单独列出，帮助排查问题发生在视频输入还是服务访问环节。

**[查看核心源码 · `stream_recovery.py`](stream_recovery.py)**

[test_portfolio.py](test_portfolio.py) · [demo.jsonl](demo.jsonl)

## 快速运行

在本仓库根目录运行。环境要求：Python 3.11 或更高版本。

```sh
python stream_recovery.py demo.jsonl
python -B -m unittest discover -s . -v
```

## 验证范围

合成记录中，720p 画面在 100 ms 首次被标为离线，250 ms 的在线样本为 1080p。另一组回放中，HTTP 503 只增加请求失败计数。

[输入格式、接口说明与更多用法](IMPLEMENTATION.md)

## 接口与来源

接口或数据格式参考 kvmd。[来源与对应版本](UPSTREAM.md)
