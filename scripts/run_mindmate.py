"""One run command for the existing app; Video replies use saved Luna OAuth.

No downloads or provider login are attempted. Use setup_video_chat.py explicitly
for model installation. Ctrl+C stops Streamlit, not an unrelated local service.
"""
from __future__ import annotations
import argparse
import os
from pathlib import Path
import subprocess
import sys
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--no-browser',action='store_true')
    args=parser.parse_args()
    print('Video: Groq speech recognition + GPT-6 Luna / reasoning none; enable the separate call consents. Local speech playback remains available. Ollama is not started.',flush=True)
    command=[sys.executable,'-m','streamlit','run','ai_engine/app.py','--server.address','127.0.0.1','--server.port','8501','--server.fileWatcherType','poll','--server.headless',str(args.no_browser).lower()]
    child=subprocess.Popen(command,cwd=ROOT)
    try:return child.wait()
    except KeyboardInterrupt:
        child.terminate()
        try:return child.wait(10)
        except subprocess.TimeoutExpired:
            child.kill();return child.wait()


if __name__=='__main__':raise SystemExit(main())
