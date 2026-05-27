@echo off
echo ============================
echo  家庭菜单 - ngrok 隧道（自动重连）
echo  域名: recharger-paralyze-posing.ngrok-free.dev
echo ============================
echo.
echo 断开会自动重连，关闭此窗口即停止。
echo.

set NGROK="C:\Users\qq\AppData\Local\Microsoft\WinGet\Packages\Ngrok.Ngrok_Microsoft.Winget.Source_8wekyb3d8bbwe\ngrok.exe"

:loop
echo [%time:~0,8%] 正在连接隧道...
%NGROK% http 8000
echo [%time:~0,8%] 隧道断开，5秒后重连...
timeout /t 5 /nobreak >nul
goto loop
