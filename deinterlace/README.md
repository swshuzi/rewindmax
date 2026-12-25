# Deinterlacing program / 去横条纹程序

RewindMax starts this program in its own process and only exchanges raw video frames with it through standard input and output. It is not part of the RewindMax engine.

重映 Max 把它当作单独的程序启动，两边只通过标准输入输出传原始画面，它不是处理引擎的一部分。

`qtgmc_pipe.py` is licensed under GPL-2.0-or-later. It reads interlaced yuv420p frames and writes progressive yuv420p frames, twice as many.

## Run it

Python 3.12, 64-bit Windows:

```
pip install -r requirements.txt
ffmpeg -i in.dv -vf scale=interl=1,format=yuv420p -f rawvideo - | python qtgmc_pipe.py 720 480 bff | ffmpeg -f rawvideo -pix_fmt yuv420p -s 720x480 -r 60000/1001 -i - out.mp4
```

The arguments are width, height and field order (`tff` for top field first, `bff` for bottom field first).

## Source code of the GPL libraries

These archives match the binaries that ship with RewindMax.

| Archive in `source/` | What it is | Licence |
|---|---|---|
| `vapoursynth_mvutensils-9.tar.gz` | mvutensils | GPL-2.0 (most files say "or later") |
| `fftw-3.3.11.tar.gz` | FFTW, built into mvutensils | GPL-2.0-or-later |
| `msys2-fftw/` | Build script and patches used for FFTW | see the files |
| `zimg-67e0603.tar.gz` | zimg, built into mvutensils | WTFPL |
| `graphengine-cb5b2ce.tar.gz` | Part of zimg, goes into its `graphengine` folder | WTFPL |
| `vapoursynth_znedi3-3.3.tar.gz` | znedi3 | GPL-2.0 |
