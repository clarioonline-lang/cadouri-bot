"""Pune o voce in romana (TTS gratuit, edge-tts) peste primele secunde ale Reel-ului zilei.

Datele arata ca Reel-urile cu voce in primele 3 secunde sunt urmarite mai mult decat cele doar cu muzica.
Textul vine din idei/reel.json (campul "voce", scris de reel_props.py). Muzica e coborata cat timp vorbeste vocea.
Daca ceva nu merge (retea, ffmpeg), Reel-ul ramane exact cum era.
"""
import asyncio
import json
import shutil
import subprocess
from pathlib import Path

INFO = Path("idei/reel.json")
VIDEO = Path("imagini/reel.mp4")
VOCE = Path("/tmp/voce.mp3")
IESIRE = Path("/tmp/reel_voce.mp4")
VOCEA = "ro-RO-AlinaNeural"


def are_sunet(fisier):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                        "-of", "csv=p=0", str(fisier)], capture_output=True, text=True)
    return bool(r.stdout.strip())


def main():
    if not INFO.exists() or not VIDEO.exists():
        print("Nu exista Reel azi - fara voce.")
        return
    text = (json.loads(INFO.read_text(encoding="utf-8")).get("voce") or "").strip()
    if not text:
        print("Fara text pentru voce.")
        return
    import edge_tts
    asyncio.run(edge_tts.Communicate(text, VOCEA, rate="+5%").save(str(VOCE)))
    if not VOCE.exists() or VOCE.stat().st_size < 2000:
        print("Vocea nu s-a generat - Reel-ul ramane fara voce.")
        return
    if are_sunet(VIDEO):
        filtru = ("[0:a]volume='if(lt(t,5),0.3,1)':eval=frame[m];"
                  "[1:a]adelay=300|300,volume=1.6[v];"
                  "[m][v]amix=inputs=2:duration=first:normalize=0[a]")
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(VIDEO), "-i", str(VOCE),
               "-filter_complex", filtru, "-map", "0:v", "-map", "[a]", "-c:v", "copy",
               "-c:a", "aac", "-b:a", "160k", str(IESIRE)]
    else:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(VIDEO), "-i", str(VOCE),
               "-filter_complex", "[1:a]adelay=300|300,volume=1.6,apad[a]", "-map", "0:v", "-map", "[a]",
               "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", str(IESIRE)]
    subprocess.run(cmd, check=True)
    if IESIRE.exists() and IESIRE.stat().st_size > 100_000:
        shutil.move(str(IESIRE), str(VIDEO))
        print(f"Voce adaugata: {text}")
    else:
        print("Mixajul nu a iesit - Reel-ul ramane fara voce.")


if __name__ == "__main__":
    main()
