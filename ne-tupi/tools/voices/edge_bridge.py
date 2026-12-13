"""Standard edge-tts CLI plus OpenCreator's file-to-WAV interface."""
import argparse
import os
from pathlib import Path
import subprocess
import sys
import tempfile
from edge_tts.communicate import SSL_CTX
from edge_tts.__main__ import main

SSL_CTX.load_default_certs()
proxy = os.getenv("HTTPS_PROXY")
if proxy and "--proxy" not in sys.argv:
    sys.argv.extend(["--proxy", proxy])
if "--text-file" not in sys.argv:
    sys.exit(main())

parser = argparse.ArgumentParser()
parser.add_argument("--text-file", required=True)
parser.add_argument("--output", required=True)
parser.add_argument("--format", choices=["wav"], required=True)
parser.add_argument("--sample_rate", type=int, default=44100)
args, rest = parser.parse_known_args()
with tempfile.TemporaryDirectory() as work:
    mp3 = str(Path(work) / "speech.mp3")
    sys.argv[1:] = ["--file", args.text_file, "--write-media", mp3, *rest]
    main()
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-ar",
                    str(args.sample_rate), "-f", "wav", args.output], check=True)
