# Apple TV 精品 IPTV
当前候选来自此前对话，未验证授权与有效性；只使用电视台官方公开或授权的流，无法确认授权时应移除。BBC、CNN、CNBC、NatureTime 等暂未收录可靠来源。仅保留中英文。
## 家庭网络检测
安装 Python 3 和 FFmpeg，克隆私人仓库，在家庭电信网络下运行 python check_streams.py。脚本并发检测三个频道，要求实际解码音视频并达到约30秒媒体时长，输出 playlist.m3u 和 test_report.json。该测试不是长期稳定性或画质、首帧延迟的完整验证。不要把云端检测视为家庭网络结果。
## APTV
在项目目录执行 python -m http.server 8765 --bind 0.0.0.0，在同一可信家庭局域网中使用 http://电脑局域网IP:8765/playlist.m3u 订阅。建议只在单独存放播放列表的目录启动 HTTP 服务，避免暴露其他文件；不要向公网开放端口。私人 GitHub Raw 地址不适合直接匿名订阅。保持电脑开机。未检测前 playlist.m3u 为空。
