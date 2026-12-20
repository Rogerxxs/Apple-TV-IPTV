# Apple TV 精品 IPTV
## 当前状态
34 条中英文候选线路（央视、主流省级卫视及国际品牌；不收录地方小台）。候选不是已验证订阅；来源与授权限制见 SOURCES.md。仅使用有权访问的公开或授权直播。
## 一键云端初筛
打开 GitHub Actions → Test IPTV streams → Run workflow。运行完成后下载 cloud-test-results，包含 playlist.m3u 和 test_report.json。工作流支持手动触发，以及显式提交 .github/test-request.txt 来请求检测；不自动提交结果、不设定时任务。云端通过不代表家庭电信网络通过，境外失败也不代表家庭网络不可用。大陆候选不因云端失败而删除。
## 家庭电信网络检测
在家庭电脑安装 Python 3、FFmpeg（macOS 可用 brew install ffmpeg；Windows 可用 winget install Gyan.FFmpeg），通过 GitHub Desktop 克隆私人仓库或下载 ZIP。终端进入目录后运行：
```
python3 check_streams.py
```
Windows 可用 python 替代 python3。脚本并发检测三个频道，实际解码约30秒视频和音频，自动生成 playlist.m3u 和 test_report.json。测试不能保证长时间稳定性、画质、首帧延迟或真实语言。
## APTV 固定订阅
查找电脑的家庭局域网 IP，替换下面的示例地址，启动仅提供播放列表的 HTTP 服务：
```
python3 serve_playlist.py --bind 192.168.1.100
```
APTV 添加订阅 http://192.168.1.100:8765/playlist.m3u（替换成电脑实际 IP）。电脑与 Apple TV 必须在同一可信局域网，电脑保持运行，防火墙允许该端口的局域网访问。禁止公网端口映射。此服务不代理视频，仅提供 M3U。
重新检测后刷新 APTV 即可。可手动将生成的文件提交回私人仓库。私人 GitHub Raw 无法匿名订阅；不要把访问令牌填入公开 URL。

## 频道取舍
不收录地方地面频道、城市台及省级非卫视小台。优先央视和主流卫视，国际频道仅保留中英文优质品牌。旧版检测产物可能包含已排除频道，不能直接作为新版订阅；需按当前候选库重新检测或过滤。
