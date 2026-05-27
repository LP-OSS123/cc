@echo off
echo ================================
echo   家庭菜单 - 启动中...
echo ================================
echo.

:: 启动后端
echo [1/2] 启动后端服务...
start "家庭菜单-后端" cmd /k "cd /d D:\CC\first\family-menu\backend && python -m uvicorn main:app --host 0.0.0.0 --port 8000"

:: 等待后端启动
timeout /t 3 /nobreak >nul

:: 启动穿透隧道（ngrok，域名固定不变）
echo [2/2] 启动穿透隧道（ngrok，域名固定）...
echo 域名: https://recharger-paralyze-posing.ngrok-free.dev
start "家庭菜单-穿透" D:\CC\first\family-menu\auto_tunnel.bat

echo.
echo ================================
echo   启动完成！
echo   后端: http://localhost:8000
echo   稍等几秒后查看 tunnel_output.txt 获取公网地址
echo ================================
pause
