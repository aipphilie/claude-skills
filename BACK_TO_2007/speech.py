"""Generate Russian dialogue and sample-accurate Piper timing tracks."""

import argparse
import hashlib
import json
import urllib.request
import wave
from pathlib import Path

import onnx
from piper import PiperVoice, SynthesisConfig

CACHE = Path(__file__).resolve().parent / ".build"
VOICE = "ru_RU-dmitri-medium.onnx"
URL = "https://huggingface.co/rhasspy/piper-voices/resolve/main/ru/ru_RU/dmitri/medium/"


def load_voice(speaker="dmitri"):
    CACHE.mkdir(exist_ok=True)
    files = [
        (VOICE, "9ed9941bac7373f2ec1be36627e0e71a349a59ca5522d4363fd50701db05193a"),
        (VOICE + ".json", "c3741c9c1558fc38e902fd80d39155c32a7d019d7d17e3a43eac66b7bd3fbe09"),
    ]
    if speaker == "denis":
        files = [
            (
                "ru_RU-denis-medium.onnx",
                "879bc365cb14d1380e3f5ed6044162ccf54c99f6161871569b7f830aec3ce841",
            ),
            (
                "ru_RU-denis-medium.onnx.json",
                "5891b94580ae739a8cdc5d17591db6800333f85164d13599aca893883d99b9eb",
            ),
        ]
    model_name = files[0][0]
    for name, digest in files:
        path = CACHE / name
        if not path.exists():
            urllib.request.urlretrieve(URL.replace("dmitri", speaker) + name, path)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Unexpected voice file: {path}")

    # This VITS export already computes integer durations in mel frames.
    # Expose that intermediate tensor for Piper's alignment API.
    model = onnx.load(CACHE / model_name)
    model.graph.output.append(
        onnx.helper.make_tensor_value_info("/Ceil_output_0", onnx.TensorProto.FLOAT, [1, 1, None])
    )
    timed = CACHE / f"{speaker}-timed.onnx"
    onnx.save(model, timed)
    return PiperVoice.load(timed, config_path=CACHE / (model_name + ".json"))


def viseme(symbol):
    for shape, sounds in {
        "rest": "^$ .,!?…:;—",
        "MBP": "mbp",
        "FV": "fv",
        "A": "aɑɐʌæ",
        "E": "eɛiɪɨɜ",
        "O": "oɔ",
        "U": "uʊw",
        "SH": "ʃʒɕʑtʂʐ",
        "L": "lɫ",
    }.items():
        if symbol in sounds:
            return shape
    return "C"


def record(voice, line, output, length=1.0):
    rate = voice.config.sample_rate
    config = SynthesisConfig(length_scale=length, noise_scale=0.45, noise_w_scale=0.35)
    cues = []
    pos = 0
    with wave.open(str(output.with_suffix(".wav")), "wb") as wav:
        wav.setparams((1, 2, rate, 0, "NONE", "NONE"))
        for chunk in voice.synthesize(line, syn_config=config, include_alignments=True):
            if not chunk.phoneme_alignments:
                raise ValueError("No phoneme durations")
            wav.writeframes(chunk.audio_int16_bytes)
            phones = chunk.phoneme_alignments
            for i, phone in enumerate(phones):
                symbol = phone.phoneme
                # Attach stress to the following vowel and palatalization to the consonant.
                if symbol in ("ˈ", "ˌ") and i + 1 < len(phones):
                    shape = viseme(phones[i + 1].phoneme)
                elif symbol in ("ʲ", "ː") and cues:
                    shape = cues[-1]["mouth"]
                else:
                    shape = viseme(symbol)
                end = pos + int(phone.num_samples)
                cues.append({"start": pos, "end": end, "phone": symbol, "mouth": shape})
                pos = end
            if pos != wav.getnframes():
                raise ValueError("Timing and speech differ")
    if not pos:
        raise ValueError("Empty line")
    track = {"text": line, "rate": rate, "cues": cues}
    output.with_suffix(".json").write_text(json.dumps(track, ensure_ascii=False, indent=2))
    return track


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("output", type=Path)
    parser.add_argument("text")
    parser.add_argument("--length", type=float, default=1.0)
    args = parser.parse_args()
    record(load_voice(), args.text, args.output, args.length)
