"""Привязывает монтажные реплики к словам ElevenLabs."""
from dataclasses import dataclass
from pathlib import Path
import json
import os
import re
import subprocess

HERE = Path(__file__).resolve().parent
WORK = Path(os.environ['NETUPI_WORK'])
AUDIO = WORK / 'zvuk'
FPS = 24
GAP = .34


@dataclass(frozen=True)
class Cue:
    time: float
    mode: str
    title: str
    chapter: int


def normal(char):
    return char.lower().replace('ё','е')


def compact(text):
    return ''.join(normal(c) for c in text if c.isalnum())


def audio_length(path):
    return float(subprocess.check_output([
        'ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',str(path)
    ], text=True))


def timeline():
    titles, cues, words, chapters, durations = [], [], [], [], []
    offset=0
    for record in (HERE/'cues.txt').read_text().splitlines():
        if not record or record.startswith('#'):
            continue
        if record.startswith('['):
            chapter=len(titles)
            titles.append(record[1:-1])
            chapters.append(offset)
            file=AUDIO/f'ch{chapter:02}.json'
            data=json.loads(file.read_text())
            chars=''.join(data['characters'])
            times=data['character_start_times_seconds']
            ends=data['character_end_times_seconds']
            idx=[k for k,c in enumerate(chars) if c.isalnum()]
            charbuf=compact(chars)
            cursor=0
            for word in re.finditer(r'\S+',chars):
                if any(c.isalnum() for c in word.group()):
                    words.append((word.group(),offset+times[word.start()],offset+ends[word.end()-1],chapter))
            duration=max(ends[-1],audio_length(file.with_suffix('.mp3')))
            durations.append(duration)
            offset+=duration+GAP
            continue
        prefix, mode, title = record.split('|',2)
        query=compact(prefix)
        pos=charbuf.find(query,cursor)
        if pos < 0:
            raise ValueError(f'Глава {chapter+1}. Не найдена реплика: {prefix}')
        start=chapters[-1]+times[idx[pos]]
        if cursor==0:
            start=chapters[-1]
        cues.append(Cue(start,mode,title,chapter))
        cursor=pos+len(query)
    return titles, cues, words, chapters, durations, offset
