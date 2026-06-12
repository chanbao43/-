@echo off
chcp 65001 >nul
REM ============================================
REM  Manim Animation Launcher
REM  Usage: animate [quality] script.py [scene]
REM  quality: -ql (480p), -qm (720p), -qh (1080p), -qk (4K)
REM ============================================

REM Add ffmpeg to PATH
set "PATH=%LOCALAPPDATA%\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin;%PATH%"

REM Add MiKTeX to PATH (for LaTeX math rendering)
set "PATH=%LOCALAPPDATA%\Programs\MiKTeX\miktex\bin\x64;%PATH%"

REM Activate virtual environment
call "E:\Code\animation\venv\Scripts\activate.bat"

REM Run manim
manim %*
