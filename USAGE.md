# Apple TV 精品 IPTV

## 当前配置
- 当前候选：46 条中英文线路，央视、主流卫视与国际知名频道；不收录地方小台。
- 自动检测：每天北京时间/台北时间 06:17、18:17（UTC 22:17、10:17）。GitHub Actions 可能延迟执行。
- 云端检测要求 FFmpeg 解码视频和音频并取得约 30 秒媒体内容。检测通过不代表家庭网络一定可播放，也不证明直播授权、长期稳定性、画质或语言。
- 通过检测的线路加入 playlist.m3u；已入选线路连续三次有效检测失败后移出；恢复通过后重新加入。全量失败时暂停累计失败，防止整体网络故障清空频道。被明确删除的候选立即排除。
- 每次运行自动提交 playlist.m3u、test_report.json、stream_state.json；候选库不会因云端失败被删除。手动触发也支持。
- 报告中的 included 可能包含暂时检测失败、但尚未达到三次失败阈值的已入选线路。

## APTV 固定订阅
仓库公开且确认允许公开分享仓库及其历史中的直播链接之后，才可以匿名访问：
https://raw.githubusercontent.com/Rogerxxs/Apple-TV-IPTV/main/playlist.m3u

在 APTV 添加网络订阅，填写此地址并刷新。用户已确认 jsDelivr CDN 在家庭网络可导入：https://cdn.jsdelivr.net/gh/Rogerxxs/Apple-TV-IPTV@main/playlist.m3u （可能有缓存延迟；CDN 仅分发列表，不加速实际视频）。私人仓库无法匿名订阅；不要把访问令牌放入 URL。中国电信网络也可能无法访问 GitHub Raw 或部分直播服务器。
只使用有权访问的公开或授权直播；公开分享前审查候选源和 Git 历史，移除不宜公开的链接（若需清理历史，应另行审查并征得同意）。

## 家庭电信网络检测（可选）
安装 Python 3、FFmpeg，克隆或下载仓库。进入项目目录：
```
python3 check_streams.py
```
Windows 可用 python 替代 python3。家庭检测结果保存在 home-results/，与云端结果分开，不提交至仓库。
局域网订阅可在电脑上启动：
```
python3 serve_playlist.py --bind 192.168.1.100
```
将示例 IP 换成电脑实际局域网 IP，在 APTV 添加 http://192.168.1.100:8765/playlist.m3u 。电脑和 Apple TV 必须在同一可信局域网；电脑保持运行，允许局域网端口访问，不做公网端口映射。此服务只提供列表，不代理视频。

## 检测记录
GitHub Actions → Test IPTV streams。每次运行可下载 cloud-test-results，也可在仓库查看最新报告。自动提交如遇并发修改将失败，不强制覆盖。
