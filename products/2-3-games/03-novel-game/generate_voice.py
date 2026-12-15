#!/usr/bin/env python3
"""『ひだまり郵便局』VOICEVOX全件生成。zip内 voice/<node-id>.mp3 外部ファイル方式。
キャスト確定 2026-12-16 オーナー承認。表示テキスト不変、読み上げ用整形のみ。"""
import json, os, re, hashlib, subprocess, sys, urllib.request, urllib.parse
from concurrent.futures import ThreadPoolExecutor, as_completed

ENGINE = "http://127.0.0.1:50021"
OUT = os.path.expanduser("~/workspace/itch-hidamari/voice")
CACHE = os.path.expanduser("~/workspace/itch-hidamari/voice-cache")
os.makedirs(OUT, exist_ok=True); os.makedirs(CACHE, exist_ok=True)

# speaker -> (style_id, speed, pitch, intonation, volume, phone)
CAST = {
 "ユキ":       (10, 0.97,  0.03, 1.15, 1.0, False),  # 雨晴はう
 "ユキ（独白）": (10, 0.92,  0.03, 0.90, 0.85, False),
 "ソラ":       (12, 0.98, -0.04, 1.10, 1.0, False),  # 白上虎太郎
 "ミオ":       (3,  1.04,  0.02, 1.30, 1.0, False),  # ずんだもん
 "":           (14, 0.94,  0.0,  0.95, 1.0, False),  # 冥鳴ひまり
 "フミ（声）":   (2,  0.88, -0.12, 1.00, 1.0, False),  # 四国めたん
 "フミ（電話）": (2,  0.88, -0.12, 1.00, 1.0, True),
 "ユリ":       (16, 0.95, -0.02, 1.05, 1.0, False),  # 九州そら
 "ユリ（電話）": (16, 0.95, -0.02, 1.05, 1.0, True),
 "ゲン":       (42, 0.95,  0.0,  1.05, 1.0, False),  # ちび式じい
}
READINGS = {"汐見町": "しおみまち"}

def clean(t):
    for k, v in READINGS.items(): t = t.replace(k, v)
    t = t.replace("『", "").replace("』", "").replace("「", "").replace("」", "")
    t = re.sub(r"…+", "、", t)
    t = re.sub(r"―+|—+", "、", t)
    t = re.sub(r"、{2,}", "、", t)
    t = t.strip(" 、")
    return t

def synth(text, style, speed, pitch, intonation, volume):
    q = urllib.parse.urlencode({"text": text, "speaker": style})
    req = urllib.request.Request(f"{ENGINE}/audio_query?{q}", method="POST")
    with urllib.request.urlopen(req, timeout=120) as r:
        query = json.load(r)
    query["speedScale"] = speed; query["pitchScale"] = pitch
    query["intonationScale"] = intonation; query["volumeScale"] = volume
    query["prePhonemeLength"] = 0.08; query["postPhonemeLength"] = 0.12
    req = urllib.request.Request(
        f"{ENGINE}/synthesis?speaker={style}",
        data=json.dumps(query).encode(),
        headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()

def job(node):
    sp = node.get("speaker", ""); text = clean(node["text"])
    if not text or not re.search(r"[ぁ-んァ-ヶ一-龠a-zA-Z0-9]", text):
        return node["id"], "skip-empty"
    style, speed, pitch, inton, vol, phone = CAST[sp]
    key = hashlib.sha256(f"{sp}|{text}".encode()).hexdigest()[:16]
    mp3 = os.path.join(CACHE, key + ".mp3")
    if not (os.path.exists(mp3) and os.path.getsize(mp3) > 1000):
        wav = synth(text, style, speed, pitch, inton, vol)
        wp = os.path.join(CACHE, key + ".wav")
        open(wp, "wb").write(wav)
        af = "highpass=f=300,lowpass=f=3400,volume=0.9" if phone else "loudnorm=I=-16:TP=-1.5:LRA=11"
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wp, "-af", af,
                        "-ac", "1", "-ar", "24000", "-b:a", "48k", mp3], check=True)
        os.remove(wp)
    dst = os.path.join(OUT, node["id"] + ".mp3")
    subprocess.run(["cp", mp3, dst], check=True)
    return node["id"], f"ok {os.path.getsize(dst)}"

def main():
    nodes = json.load(open("/tmp/nodes.json"))
    targets = [n for n in nodes if n.get("text")]
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else len(targets)
    targets = targets[:limit]
    done = fail = skip = 0
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = {ex.submit(job, n): n["id"] for n in targets}
        for f in as_completed(futs):
            try:
                nid, msg = f.result()
                if msg.startswith("skip"): skip += 1
                else: done += 1
                if (done + skip) % 25 == 0: print(done, "skip", skip, "fail", fail, flush=True)
            except Exception as e:
                fail += 1; print("FAIL", futs[f], e, flush=True)
    print(f"done={done} skip={skip} fail={fail} total={len(targets)}")
    # manifest
    man = {}
    for n in targets:
        p = os.path.join(OUT, n["id"] + ".mp3")
        if os.path.exists(p): man[n["id"]] = {"speaker": n.get("speaker", ""), "bytes": os.path.getsize(p)}
    json.dump(man, open(os.path.join(OUT, "manifest.json"), "w"), ensure_ascii=False, indent=1)
    print("manifest", len(man))

if __name__ == "__main__":
    main()
