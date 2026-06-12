# PyCharm External Tools Configuration

## Setup Steps:
# 1. File → Settings → Tools → External Tools → Add (+)
# 2. Create a "Tool Group" named "Manim"
# 3. Add the following tools:

# --- Manim (480p Quick Preview) ---
# Name:         Manim (480p)
# Program:      E:\Code\animation\venv\Scripts\python.exe
# Arguments:    -m manim -ql $FileName$ $Prompt$
# Working dir:  $FileDir$

# --- Manim (720p) ---
# Name:         Manim (720p)
# Program:      E:\Code\animation\venv\Scripts\python.exe
# Arguments:    -m manim -qm $FileName$ $Prompt$
# Working dir:  $FileDir$

# --- Manim (1080p) ---
# Name:         Manim (1080p)
# Program:      E:\Code\animation\venv\Scripts\python.exe
# Arguments:    -m manim -qh $FileName$ $Prompt$
# Working dir:  $FileDir$

# --- Manim (4K) ---
# Name:         Manim (4K)
# Program:      E:\Code\animation\venv\Scripts\python.exe
# Arguments:    -m manim -qk $FileName$ $Prompt$
# Working dir:  $FileDir$
