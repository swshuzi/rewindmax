# RewindMax

**Restore old home videos on your own Windows PC.** Free to try. [中文说明](README.zh-CN.md)

**[Download](../../releases/latest)** | [Can my computer run it?](#can-my-computer-run-it) | [What it does](#what-it-does) | [How to use it](#how-to-use-it) | [Price](#free-trial-and-licence) | [Website](https://www.swshuzi.com/en/software/rewindmax/)

![A VHS tape from 1999. Left of the yellow line is the original, right of it is the restored picture.](images/demo-church-en.webp)

Family tapes, DVDs and early phone videos look blurry on today's screens, and anything that moves breaks up into lines. RewindMax cleans them up, brings back detail with AI and enlarges the picture.

You do not need to know which setting does what. Open a video and RewindMax looks for problems and suggests the fixes. Compare a few seconds side by side, and process the whole video when you like the result.

Everything runs on your computer. Your videos are never uploaded.

Watch it in 22 seconds (no sound):

https://github.com/user-attachments/assets/2d051b8b-673a-4958-90e0-d175fd4c9ab0

## Interlacing lines, gone

Old camcorders record the odd lines first, then the even ones. On a computer screen, everything that moves gets comb-like edges. Look at the number and the sleeve:

![Interlacing lines on a moving shirt, before and after](images/demo-comb-en.webp)

## What it does

| | |
|---|---|
| **Enlarge** | Makes the picture 2x or 4x larger. You can also keep the size and only remove noise and compression marks |
| **Remove interlacing** | Detects interlaced tapes and DVDs. Films that were transferred to video go back to their original 24 frames per second |
| **Repair tapes** | Removes the short white streaks left by worn tape, and straightens lines that have slipped sideways |
| **Stabilize** | Steadies handheld footage and keeps intended pans |
| **Smoother motion** | Adds new frames in between, for 2x or 4x the frame rate |
| **Slow motion** | Makes the video 2x or 4x as long without stutter. The sound keeps its pitch |
| **Remove motion blur** | Sharpens areas smeared by fast movement. This step is slow |
| **Sharpness and film grain** | Adjust both by hand |
| **Convert to HDR** | Makes lights and skies brighter on an HDR screen. We have not checked it on a real HDR TV yet |
| **Process a part** | Pick a start and an end on the timeline. Picture and sound are cut together |
| **Batches** | Queue up many videos. If one fails, the rest carry on |

There are two quality modes:

- **Fast** stays true to the original. Best for video that is already fairly clear.
- **High quality** is for old, blurry tapes. AI redraws details such as hair, fabric and leaves, so they may differ from the original. It is much slower and needs a stronger computer.

It opens MP4, MKV, MOV, AVI, DV, WMV, FLV, WebM, MPG, VOB, TS, M2TS and other common formats, and saves H.264, H.265 or ProRes. The program is in English and Chinese.

## How to use it

![RewindMax checking a 1999 tape](images/app-en.png)

1. **Drop a video into the window.** After a few seconds, "What we found" on the right lists the problems.
2. **Click a typical moment on the timeline, then "Fix these and preview".** You get about 2 seconds of the result on top of the original. Drag the yellow line to compare.
3. **Click "Start"** when you like it. The preview also tells you roughly how long the whole video will take.

Your original video is never changed. The result is a new file next to it.

## How long it takes

Measured on our laptop with an RTX 5070 (12 GB):

| Job | Time |
|---|---|
| 5-minute video tape, Fast mode, with stabilizing, sharpening and grain | 11 min |
| 10 minutes of 1080p to 4K, Fast mode, with stabilizing | 34 min |
| 5 minutes of 360p to 720p, High quality mode, while the graphics card was also running other tests | 37 min |

Entry-level cards are much slower. Use a preview to get an estimate for your own computer.

## Can my computer run it?

Please check this before you download. The installer is 10.2 GB.

| | Minimum | For High quality mode |
|---|---|---|
| System | Windows 11, 64-bit | same |
| Graphics card | NVIDIA **GTX 16 series, RTX 20 series or newer** | same |
| Video memory | 4 GB | 8 GB, 12 GB recommended |
| RAM | 16 GB | 24 GB, 32 GB recommended |
| Free disk space | 30 GB | same |
| Graphics driver | up to date | same |

**Not supported**

- GTX 10 series and older, even with enough video memory
- AMD and Intel graphics: there is no acceleration, so processing is too slow to be practical
- macOS and Linux
- Windows 10 has not been tested

To check, press Ctrl+Shift+Esc, open **Performance** and look at **GPU** and **Memory**.

High quality mode has only been tested on a computer with 12 GB of video memory and 32 GB of RAM.

## Download and install

1. Open the [latest release](../../releases/latest) and download **all 7 files** into the same folder.
2. Run `RewindMax-Setup.exe`. It reads the other six files, so do not unzip them.
3. Windows may show "Unknown publisher", because the installer is not code-signed yet. Compare the file with [SHA256SUMS.txt](SHA256SUMS.txt) first if you want to be sure it is ours:

   ```powershell
   Get-FileHash .\RewindMax-Setup.exe
   ```

The installer includes everything the program needs. It does not download anything.

## Free trial and licence

The trial and the full version are the same program.

| | Trial | Full version |
|---|---|---|
| Features | all | all |
| Watermark on the result | yes | no |
| Length per video | first 2 minutes, or 2 minutes you select | no limit |
| Sign-up | not needed | not needed |

To unlock the full version, click **Activate** and enter a licence key. This needs an internet connection once. After that it also works offline. It is a one-time purchase, not a subscription.

The Personal version is CN¥99 for 1 computer, the Studio version is CN¥198 for 3 computers. Both come with 1 year of free updates, and the version you have keeps working after that.

You cannot pay online from outside China yet. To buy a key, write to siweishuzi@163.com.

## What it cannot do

- It cannot bring back a face or text that the camera never recorded. Part of the added detail is estimated by AI, so do not use the result as evidence or to identify anyone. Keep your original files.
- It does not change or clean the sound.
- In Fast mode, fine texture such as grass can still look rough after deinterlacing. Try High quality mode and check the preview.

## What is open source here

RewindMax itself is **not** open source. This repository holds the installer releases, the documentation and the one part that is under the GPL:

| | |
|---|---|
| [`deinterlace/`](deinterlace) | The deinterlacing program, **GPL-2.0-or-later**, with the source code of the GPL libraries it uses. RewindMax runs it as a separate process |
| RewindMax application, engine and models | Proprietary. The trial is free to use. See [LICENSE.txt](LICENSE.txt) |

Notices for all third-party components are in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) and in the `licenses` folder of the installed program.

## Problems and questions

Open an [issue](../../issues) or write to siweishuzi@163.com. Please include your Windows version, graphics card and the "Details" text from the error message. **Do not post your licence key or private videos in an issue.**

## Footage

Church: [Тверь 1999. Видеоблог девяностых (VHS)](https://commons.wikimedia.org/wiki/File:%D0%A2%D0%B2%D0%B5%D1%80%D1%8C_1999._%D0%92%D0%B8%D0%B4%D0%B5%D0%BE%D0%B1%D0%BB%D0%BE%D0%B3_%D0%B4%D0%B5%D0%B2%D1%8F%D0%BD%D0%BE%D1%81%D1%82%D1%8B%D1%85_%28VHS%29_%28%D0%B1%D0%B5%D0%B7_%D0%B7%D0%B2%D1%83%D0%BA%D0%B0%29.webm) by Sokolov Video Shack, [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/), cropped and restored. Rugby: purdue-rugby, archive.org, public domain.

---

Xi'an Siwei Digital Technology Co., Ltd. · [swshuzi.com](https://www.swshuzi.com/en/)
