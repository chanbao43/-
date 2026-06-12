# ============================================
#  Manim Animation Launcher (PowerShell)
#  Usage: .\animate.ps1 [-q quality] script.py [scene]
#  quality: -ql (480p), -qm (720p), -qh (1080p), -qk (4K)
# ============================================

# Add ffmpeg to PATH
$ffmpegPath = "$env:LOCALAPPDATA\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-8.1.1-full_build\bin"
if (Test-Path $ffmpegPath) {
    $env:PATH = "$ffmpegPath;$env:PATH"
}

# Add MiKTeX to PATH
$miktexPath = "$env:LOCALAPPDATA\Programs\MiKTeX\miktex\bin\x64"
if (Test-Path $miktexPath) {
    $env:PATH = "$miktexPath;$env:PATH"
}

# Activate virtual environment
$venvActivate = "E:\Code\animation\venv\Scripts\Activate.ps1"
if (Test-Path $venvActivate) {
    . $venvActivate
} else {
    Write-Error "Virtual environment not found at E:\Code\animation\venv"
    exit 1
}

# Run manim
manim $args
