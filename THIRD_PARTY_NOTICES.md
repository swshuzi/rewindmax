# Third-party notices

RewindMax uses the components below. This file must ship with the installer, together with the full license texts.
登记和核实情况见 `docs/licenses.md`。

| Component | Used for | License |
|---|---|---|
| FFmpeg n9.1-56-ge31618adba, unmodified shared build from github.com/BtbN/FFmpeg-Builds | Video decoding and encoding, as a separate program | LGPL-3.0-or-later |
| PyTorch | Running the models | BSD-3-Clause |
| NVIDIA CUDA, cuDNN and TensorRT runtime files | GPU acceleration | NVIDIA software licenses. For use by RewindMax only, on systems with NVIDIA GPUs |
| RelayVSR | High quality upscaling | Apache-2.0 |
| SPAN | Network design of the fast upscaler | Apache-2.0 |
| 4xNomos8k SPAN by Philip Hofmann (modified) | Starting point of the fast upscaler weights | CC BY 4.0 |
| REDS dataset | Training data | CC BY 4.0 |
| Open Images photos | Training data; authors listed in `docs/attribution_openimages_*.csv` | CC BY 2.0 |
| RIFE | Frame interpolation | MIT |
| NAFNet, Copyright (c) 2022 megvii-model | Network design of motion blur removal | MIT |
| UniMotionDeblur NAFNet-64 weights | Motion blur removal | Apache-2.0 |
| Tauri | Desktop framework | MIT / Apache-2.0 |
| ureq, native-tls, winreg | License activation | MIT / Apache-2.0 |
| ed25519-dalek, curve25519-dalek, subtle | License activation | BSD-3-Clause |
| webpki-root-certs | License activation | CDLA-Permissive-2.0 |
| React | User interface | MIT |
| VapourSynth and plugins (akarin, bwdif, edgemasks, fmtconv, resize2, vszip, zsmooth), vsjetpack | Deinterlacing | LGPL-2.1+ / LGPL-3.0 / Apache-2.0 / WTFPL / MIT |
| mvutensils (GPL-2.0-or-later), with FFTW 3.3.11 (GPL-2.0-or-later), zimg and graphengine (WTFPL) built in; znedi3 (GPL-2.0) | Deinterlacing, in a separate process | GPL-2.0. Source code is in the `deint/source` folder |
| 7-Zip 26.04 (`7zr.exe`) by Igor Pavlov, www.7-zip.org | Used by the installer only, as a separate program, to extract files | LGPL-2.1-or-later / public domain |

## MIT License

Applies to the parts of RewindMax rewritten from these projects:

- Practical-RIFE, Copyright (c) 2021 hzwer
- NAFNet, Copyright (c) 2022 megvii-model
- VHS Revive Studio, Copyright (c) 2026 VHS Revive Studio contributors

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
