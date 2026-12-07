---
author: プレハブ小屋 <2386769+showa-yojyo@users.noreply.github.com>
modified: 2026-12-07
title: README
---

# README

## What this repository is

This repository backs up the scripts in `~/.local/bin`. It currently contains
Python, Bash, and PowerShell scripts for personal command-line workflows.

## Installation

Clone the repository into `~/.local/bin`:

```console
mkdir -p ~/.local/bin
cd ~/.local/bin
git clone https://github.com/showa-yojyo/bin.git .
```

Ensure `~/.local/bin` is included in `PATH`:

```console
export PATH="$HOME/.local/bin:$PATH"
```

Add that `export` command to your shell's startup file for a persistent change.

## Dependencies

Some scripts require the following tools:

- [GNU Bash]
- [Python]; some scripts use [uv]
- [PowerShell]
- [ImageMagick]
- [FFmpeg]
- [fzf]

## Reporting issues

If you find a problem, open an issue or submit a pull request with a clear
description of the problem and steps to reproduce it.

[GNU Bash]: <https://www.gnu.org/software/bash/> 
[Python]: <https://www.python.org/> 
[uv]: <https://docs.astral.sh/uv/> 
[PowerShell]: <https://learn.microsoft.com/powershell/> 
[FFmpeg]: <https://ffmpeg.org/> 
[fzf]: <https://jungeunn.github.io/fzf/> 
[ImageMagick]: <https://imagemagick.org/> 
