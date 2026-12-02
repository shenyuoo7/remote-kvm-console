# PiKVM 视频采集中断与恢复诊断系统

读取远程控制台采集服务的快照响应，还原视频源离线、恢复和分辨率变化的时间线。将 HTTP 请求错误单独列出，帮助排查问题发生在视频输入还是服务访问环节。

## 系统源码

系统采用 [kvmd](https://github.com/pikvm/kvmd/tree/8d8ef217d83e9bb16df1f771e9b79d418796914c) 的源码快照，点击下列目录或文件即可查看实现。

- [KVM后台服务](kvmd)
- [控制台](web)
- [设备固件](firmware)

[原工程构建与运行说明](README.upstream.md)

## 本仓库扩展

**[查看核心源码 · `stream_recovery.py`](project-extensions/remote-kvm-console/stream_recovery.py)**

[扩展说明、输入样例及运行步骤](project-extensions/remote-kvm-console/README.md)。运行其中命令前，将当前目录切换到 `project-extensions/remote-kvm-console`。

原工程的 GitHub Actions 配置保存在 `.github/upstream-workflows/`，可在本地查阅。

