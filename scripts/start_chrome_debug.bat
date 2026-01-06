@echo off
echo 🚀 Starting Chrome with Debug Mode for LinkedIn Automation
echo ============================================================
echo.

REM Close existing Chrome processes
echo 📝 Closing existing Chrome processes...
taskkill /F /IM chrome.exe 2>nul
timeout /t 2 /nobreak >nul

REM Start Chrome with debug port
echo 🌐 Starting Chrome with remote debugging...
echo 📍 Debug port: 9222
echo 🔗 Opening LinkedIn feed...
echo.

start "" "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="%TEMP%\chrome_debug" "https://www.linkedin.com/feed/"

echo ✅ Chrome started with debug mode!
echo.
echo 📋 Next steps:
echo 1. Log into LinkedIn in the browser that just opened
echo 2. Run: python tests/test_browser_debug.py
echo 3. Follow the on-screen instructions
echo.
echo 💡 Press any key to exit this window...
pause >nul
