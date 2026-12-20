#!/usr/bin/env python3
"""Decode curated streams and maintain independent cloud/home playlists."""
import argparse, concurrent.futures as cf, datetime, json, pathlib, re, shutil, subprocess, time
ROOT = pathlib.Path(__file__).resolve().parent
MAX_FAILURES = 3

def entries_from(text):
    entries, meta, seen = [], None, set()
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("#EXTINF:"):
            meta = line
        elif line.startswith(("https://", "http://")) and meta:
            # Keep only explicitly selected Chinese/English channels.
            if ('group-title="03 地方频道"' not in meta
                    and re.search(r'tvg-language="(?:zh|en)"', meta)
                    and line not in seen):
                entries.append((meta, line))
                seen.add(line)
            meta = None
    return entries

def check(entry):
    meta, url = entry
    start = time.monotonic()
    result = dict(meta=meta, url=url, passed=False, frames=0, decoded_seconds=0)
    try:
        p = subprocess.run(
            ["ffmpeg", "-nostdin", "-hide_banner", "-loglevel", "error", "-xerror",
             "-rw_timeout", "10000000", "-i", url, "-map", "0:v:0", "-map", "0:a:0",
             "-t", "30", "-progress", "pipe:1", "-nostats", "-f", "null", "-"],
            capture_output=True, text=True, timeout=75, errors="replace")
        frames = max((int(x) for x in re.findall(r"(?m)^frame=\s*(\d+)", p.stdout)), default=0)
        duration = max((int(x) for x in re.findall(r"(?m)^out_time_us=(\d+)", p.stdout)), default=0) / 1e6
        result.update(frames=frames, decoded_seconds=duration,
                      passed=p.returncode == 0 and frames > 0 and duration >= 29)
        # Do not persist raw FFmpeg error output, which can contain credentials or transient URLs.
        if not result["passed"]:
            status = re.search(r"(?:HTTP error|Server returned)\s+(\d{3})", p.stderr, re.I)
            result["error"] = ("HTTP " + status.group(1)) if status else "decode_or_network_failure"
    except subprocess.TimeoutExpired:
        result["error"] = "timeout"
    except OSError:
        result["error"] = "process_error"
    result["seconds"] = round(time.monotonic() - start, 2)
    return result

def evolve(results, previous, freeze=False):
    """Track by URL; deleted candidates disappear immediately, never-tested ones cannot enter."""
    state = {}
    for r in results:
        old = previous.get(r["url"], {})
        failures = int(old.get("failures", 0))
        admitted = bool(old.get("admitted", False))
        if not freeze:
            failures = 0 if r["passed"] else failures + 1
            admitted = bool(r["passed"] or (admitted and failures < MAX_FAILURES))
        state[r["url"]] = dict(admitted=admitted, failures=failures, last_passed=r["passed"])
    return state

def write(path, text):
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(text, encoding="utf-8")
    tmp.replace(path)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cloud", action="store_true", help="Use repository cloud state; default is local home-results")
    args = p.parse_args()
    out = ROOT if args.cloud else ROOT / "home-results"
    out.mkdir(exist_ok=True)
    network = "cloud" if args.cloud else "home"
    if not shutil.which("ffmpeg"):
        raise SystemExit("Install FFmpeg first.")
    entries = entries_from((ROOT / "candidates.m3u").read_text(encoding="utf-8"))
    if not entries:
        raise SystemExit("No eligible candidates: refusing to overwrite playlist.")
    state_path = out / "stream_state.json"
    previous = {}
    if state_path.exists():
        saved = json.loads(state_path.read_text(encoding="utf-8"))
        if saved.get("network") != network:
            raise SystemExit("Wrong network state file: refusing to mix cloud and home results.")
        previous = saved["streams"]
    with cf.ThreadPoolExecutor(max_workers=3) as pool:
        results = list(pool.map(check, entries))
    passed = sum(r["passed"] for r in results)
    # Widespread outage guard: no passes in a multi-channel run may indicate runner/network failure.
    freeze = len(results) > 1 and passed == 0
    state = evolve(results, previous, freeze)
    good = [r for r in results if state[r["url"]]["admitted"]]
    for r in results:
        r.update(consecutive_failures=state[r["url"]]["failures"],
                 included=state[r["url"]]["admitted"])
        print("PASS" if r["passed"] else "FAIL", r["meta"].split(",")[-1], flush=True)
    report = dict(tested_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),
                  network=network, tested=len(results), passed=passed,
                  failed=len(results)-passed, included=len(good), outage_guard=freeze,
                  note="Cloud results do not establish home accessibility or licensing.",
                  results=results)
    playlist = "#EXTM3U\n# " + network + " network test; retained entries may be temporarily failing.\n"
    playlist += "".join(r["meta"]+"\n"+r["url"]+"\n" for r in good)
    write(out / "test_report.json", json.dumps(report, ensure_ascii=False, indent=2)+"\n")
    write(state_path, json.dumps(dict(network=network, streams=state), ensure_ascii=False, indent=2)+"\n")
    write(out / "playlist.m3u", playlist)
    print(f"{passed}/{len(results)} passed; {len(good)} included; outage_guard={freeze}")

if __name__ == "__main__":
    main()
