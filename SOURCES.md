# Candidate sources — 2026-12-20
All URLs are unverified candidates, not confirmed working streams. Public listings are discovery evidence, not proof of access rights. Check provider terms and geographic availability; no DRM bypass or geo-restriction circumvention.
- Initial eight: prior conversation; see candidates.m3u.
- NBC News NOW, Sky News: https://gist.github.com/greenfields-63/47648eee6d12acaa2ae5146a10d02b33 (third-party discovery; provider-looking hostnames unverified).
- Reuters: https://github.com/Free-TV/IPTV/blob/master/lists/usa.md (Rakuten distribution).
- CGTN Documentary: https://github.com/freetoutv/ (see exact discovery https://gist.github.com/freetoutv/486816b383e88f3ebd23dfd0e48e05de).
- NatureTime, WildEarth: https://github.com/THEROCKSSS/sorted-iptv/blob/main/playlists/categories/documentary.m3u
- Documentary+: https://github.com/akiralereal/iptv/blob/main/IPTV-overseas.m3u
- Arirang: https://github.com/teleonline/listas/blob/main/tv.m3u8
- CCTV-13: https://github.com/hujingguang/ChinaIPTV/blob/main/cnTV2_GuoNei.m3u8
- Outstanding: BBC News, CNN, CNBC, CNA, History Hit, Smithsonian, Autentic History, Love Nature, Phoenix and further CCTV/satellite channels. Prefer official free or licensed offerings; do not add unverified pay-TV retransmissions.
- Chinese candidate discovery: https://github.com/realzza/aptv (review official CDN list manually before adding).
- Current environment: FFmpeg installed but DNS resolution for bloomberg.com failed; no video decoding results obtained. This is not a channel failure finding.

## Mainland expansion — 2026-12-20
- CCTV-1/3/5/6/7/9/10/11/12: public HLS URLs on media.hndyjyfw.gov.cn listed in https://github.com/AudiHub/WanXiang-Release/blob/main/live-2026-03-19.jsonc ; source list describes low resolution. Government host does not by itself establish viewing rights; use only if permitted. Live identity, quality, accessibility and rights not independently verified.
- 浙江、湖南、东方、河北、内蒙古卫视及三个浙江地方台: broadcaster CDN candidates from https://raw.githubusercontent.com/realzza/aptv/main/dist/aptv-official.m3u . No independent playback test yet.
- Remaining CCTV channels and major satellite stations: official live web entry https://tv.cctv.com/live/ and https://www.yangshipin.cn/tv/home . Prefer China Telecom authorized IPTV for household-specific sources; do not include credentials, access tokens or unauthorized relays.

## Additional curated candidates — 2026-12-20
- Shenzhen Satellite TV 4K, Shandong Qilu: https://www.iptv-free.com/language/chinese ; Shandong News: https://m3u.ibert.me/list/o_s_cn.list.html . Broadcaster CDN links, not independently tested; respect regional restrictions.
- Zhejiang Qianjiang City, Zhejiang Education/Film, Zhejiang Life/Leisure, Love Nature 4K and Bloomberg TV+ UHD: https://raw.githubusercontent.com/realzza/aptv/main/dist/aptv-official.m3u . Public listing identifies broadcaster or FAST distribution; no independent authorization/availability confirmation.
- CNA official live page: https://www.channelnewsasia.com/watch/cna-livestream-1590771 ; no verified direct HLS included. Prior Mediacorp HLS reported broken at https://github.com/iptv-org/iptv/issues/38549 .
- APTV operator guidance: https://profile.aptv.app/ ; for China Telecom, ask the local operator for authorized IPTV setup. No guessed multicast addresses or credentials.

## Major broadcaster priority — 2026-12-20
User confirmed jsDelivr CDN can import APTV playlist; current content is insufficient. Prioritize major national broadcasters; retain no local small stations.
- ABC News Live (Tubi), CBS News 24/7 (CBS CDN), NBC News NOW (Tubi), Sky News (Sky CDN), NHK World (NHK CDN), Al Jazeera English, Reuters (Xumo), CBC News (Tubi): alternative URLs discovered via https://gist.github.com/siumiu1968/b6f1358a2504d228636149de4ca8d5e0 . Public discovery only; verify access rights and geographic eligibility.
- CGTN English: https://github.com/winds91/iptv-org/blob/master/streams/cn.m3u ; CCTV-13: https://raw.githubusercontent.com/realzza/aptv/main/dist/aptv-official.m3u .
- History Hit (Rakuten/Amagi): https://iptvplayerhq.com/ ; CNA (VIDAA/Amagi): https://gist.github.com/rvibek/888d3a4cb7c7ef934f26f1f2037cab4a .
- BBC official live access: https://help.bbc.com/hc/en-us/articles/42343579768851-Can-I-watch-the-BBC-News-channel-online-via-BBC-com-and-or-BBC-app ; BBC iPlayer and BBC subscription have different regional conditions. Do not add an unverified pay-TV or restricted relay as a substitute.
- CNN Headlines is a free, distinct service, not the full CNN cable channel: https://cnnpressroom.blogs.cnn.com/2025/08/18/cnns-domestic-fast-channel-cnn-headlines-debuts-new-programming-schedule/amp/ . No verified direct HLS yet. CNA, History Hit and CBC candidates are not proven playable.
- China mainland coverage remains a priority; no unknown operator gateways, credentials or unauthorized relays added.
