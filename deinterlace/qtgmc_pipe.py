# SPDX-License-Identifier: GPL-2.0-or-later
"""QTGMC 去横条纹：标准输入读 yuv420p 隔行原始帧，标准输出写 yuv420p 逐行原始帧（帧数翻倍）。

    python qtgmc_pipe.py 宽 高 tff|bff < in.yuv > out.yuv

随软件一起安装，由 reader.py 启动。要放在单独的进程里，不能 import 进引擎：它加载的 znedi3、mvutensils 是 GPL，
而引擎进程里有 NVIDIA 的专有库（CUDA、TensorRT），GPL 不允许和它们合成一个程序，我们自己开源也一样。
"""

import os
import sys
import threading

_LIBS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "site")  # 安装后要用的库在旁边的 site 文件夹里
if os.path.isdir(_LIBS):
    sys.path.insert(0, _LIBS)

import numpy as np
import vapoursynth as vs
from vsdeinterlace import QTempGaussMC as Q

W, H, TFF = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == "tff"
LIMIT = 10_000_000  # 总帧数事先不知道，读到结尾就停
SIZE = W * H * 3 // 2
KEEP = 256  # 运动补偿会回头取前面的帧；VapourSynth 自己也有缓存，这里只是保险


class Source:
    """按顺序读标准输入，供 VapourSynth 乱序、多线程取帧。"""

    def __init__(self):
        self.frames: dict[int, np.ndarray] = {}
        self.count, self.ended = 0, False
        self.lock = threading.Lock()

    def get(self, n: int) -> np.ndarray:
        with self.lock:
            while n >= self.count and not self.ended:
                buf = sys.stdin.buffer.read(SIZE)
                if len(buf) < SIZE:
                    self.ended = True
                    break
                self.frames[self.count] = np.frombuffer(buf, np.uint8)
                self.frames.pop(self.count - KEEP, None)
                self.count += 1
            if not self.count:
                raise RuntimeError("no input")
            n = min(n, self.count - 1)  # 片尾之后重复最后一帧，写出时会截掉
            if n not in self.frames:
                raise RuntimeError(f"frame {n} is no longer buffered")
            return self.frames[n]


source = Source()


def fill(n: int, f: vs.VideoFrame) -> vs.VideoFrame:
    f, data, at = f.copy(), source.get(n), 0
    for p in range(3):
        plane = np.asarray(f[p])
        plane[:] = data[at:at + plane.size].reshape(plane.shape)
        at += plane.size
    return f


core = vs.core
core.max_cache_size = 3000
blank = core.std.BlankClip(width=W, height=H, format=vs.YUV420P8, length=LIMIT, fpsnum=25, fpsden=1, keep=True)
clip = blank.std.ModifyFrame(blank, fill)
clip = clip.std.SetFrameProps(_FieldBased=2 if TFF else 1, _Matrix=1, _Range=0).std.RemoveFrameProps(["_ColorRange"])
clip = core.resize.Point(clip, format=vs.YUV420P16)
clip = Q(source_match_mode=Q.SourceMatchMode.TWICE_REFINED, source_match_tr=2).bob(clip, tff=TFF)
clip = core.resize.Point(clip, format=vs.YUV420P8, dither_type="error_diffusion")

out = sys.stdout.buffer
for i, frame in enumerate(clip.frames(close=True)):
    if source.ended and i >= source.count * 2:
        break
    for p in range(3):
        out.write(np.ascontiguousarray(np.asarray(frame[p])).data)
out.flush()
os._exit(0)  # 不等 VapourSynth 把片尾多取的帧算完
