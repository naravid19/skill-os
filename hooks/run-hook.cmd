: << 'CMDBLOCK'
@echo off
REM Cross-platform polyglot wrapper for hook scripts.
REM On Windows: cmd.exe runs the batch portion.
REM On Unix: the shell interprets this as a script (: is a no-op in bash).

if "%~1"=="" (
    echo run-hook.cmd: missing script name >&2
    exit /b 1
)

set "HOOK_DIR=%~dp0"

REM Try running python
where python >nul 2>nul
if %ERRORLEVEL% equ 0 (
    python "%HOOK_DIR%%~1.py" %2 %3 %4 %5 %6 %7 %8 %9
    exit /b %ERRORLEVEL%
)

REM Try running py (Windows python launcher)
where py >nul 2>nul
if %ERRORLEVEL% equ 0 (
    py "%HOOK_DIR%%~1.py" %2 %3 %4 %5 %6 %7 %8 %9
    exit /b %ERRORLEVEL%
)

REM No python found - exit silently
exit /b 0
CMDBLOCK

# Unix: run the named script directly
SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
SCRIPT_NAME="$1"
shift

if command -v python3 &> /dev/null; then
    exec python3 "${SCRIPT_DIR}/${SCRIPT_NAME}.py" "$@"
elif command -v python &> /dev/null; then
    exec python "${SCRIPT_DIR}/${SCRIPT_NAME}.py" "$@"
else
    exit 0
fi