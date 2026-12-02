# PiKVM 视频采集中断与恢复诊断系统

读取远程控制台采集服务的快照响应，还原视频源离线、恢复和分辨率变化的时间线。将 HTTP 请求错误单独列出，帮助排查问题发生在视频输入还是服务访问环节。

## 区分视频掉线与 HTTP 请求失败

运行环境为 Python 3.11 或更高版本。

```sh
cd project-extensions/remote-kvm-console
python stream_recovery.py demo.jsonl
python -B -m unittest discover -s . -v
```

合成记录中，720p 画面在 100 ms 首次被标为离线，250 ms 的在线样本为 1080p。另一组回放中，HTTP 503 只增加请求失败计数。

## 实现与文档

- [查看核心源码 · stream_recovery.py](project-extensions/remote-kvm-console/stream_recovery.py)
- [KVM后台服务](kvmd) · [控制台](web) · [设备固件](firmware)
- [接口、输入格式与示例](project-extensions/remote-kvm-console/IMPLEMENTATION.md)

## 开源组件与许可

PiKVM KVMD 提供视频采集服务和远程控制台。 [PiKVM KVMD 固定版本](https://github.com/pikvm/kvmd/tree/8d8ef217d83e9bb16df1f771e9b79d418796914c) · [构建文档](README.upstream.md) · [许可说明](LICENSE)
