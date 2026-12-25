# RewindMax

**Restore old home videos on your own Windows PC.** [中文说明](README.zh-CN.md)

![Left: the original 1999 tape. Right: the same frame after RewindMax.](images/church-en.jpg)

RewindMax cleans up video from VHS tapes, DVDs and early camera phones. It removes interlacing lines and noise, enlarges the picture 2x or 4x, repairs tape dropouts, steadies shaky shots and makes motion smoother. When you open a video it looks for problems and suggests settings, and you can compare a few seconds before you process the whole file.

Everything runs on your computer. Your videos are never uploaded.

![RewindMax checking a 1999 tape](images/app-en.png)

Moving pictures from old camcorders show comb lines on a computer screen. RewindMax removes them:

![Interlacing lines on a moving picture, before and after](images/comb-en.jpg)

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

Online payment is not open outside China yet. To buy a key, write to siweishuzi@163.com.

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
