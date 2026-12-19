#!/usr/bin/env python3
"""Test actual audio and video decoding on the network where this runs."""
import concurrent.futures as cf
import datetime, json, pathlib, re, shutil, subprocess, time
ROOT=pathlib.Path(__file__).resolve().parent
def check(entry):
    meta,url=entry
    start=time.monotonic()
    try:
        p=subprocess.run(["ffmpeg","-nostdin","-hide_banner","-loglevel","info","-xerror","-rw_timeout","10000000","-i",url,"-map","0:v:0","-map","0:a:0","-t","30","-progress","pipe:1","-nostats","-f","null","-"],capture_output=True,text=True,timeout=75)
        frames=[int(x) for x in re.findall(r"(?m)^frame=\s*(\d+)",p.stdout)]
        duration=[int(x) for x in re.findall(r"(?m)^out_time_us=(\d+)",p.stdout)]
        ok=p.returncode==0 and max(frames,default=0)>0 and max(duration,default=0)>=29000000
        return dict(meta=meta,url=url,passed=ok,seconds=round(time.monotonic()-start,2),frames=max(frames,default=0),decoded_seconds=max(duration,default=0)/1e6,error="" if ok else p.stderr[-500:])
    except (subprocess.TimeoutExpired,OSError) as e:
        return dict(meta=meta,url=url,passed=False,error=str(e))
def main():
    if not shutil.which("ffmpeg"):
        raise SystemExit("Install FFmpeg first.")
    lines=(ROOT/"candidates.m3u").read_text(encoding="utf-8").splitlines()
    entries=[]
    meta=None
    for line in lines:
        line=line.strip()
        if line.startswith("#EXTINF:"): meta=line
        elif line.startswith(("https://","http://")) and meta:
            entries.append((meta,line)); meta=None
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        results=list(pool.map(check,entries))
    report=dict(tested_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),network="Network of executing machine; not necessarily China Telecom",results=results)
    (ROOT/"test_report.json").write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding="utf-8")
    good=[r for r in results if r["passed"]]
    (ROOT/"playlist.m3u").write_text("#EXTM3U\n"+"".join(r["meta"]+"\n"+r["url"]+"\n" for r in good),encoding="utf-8")
    for r in results: print("PASS" if r["passed"] else "FAIL",r["meta"].split(",")[-1])
    print(f"{len(good)}/{len(results)} passed")
if __name__=="__main__": main()
