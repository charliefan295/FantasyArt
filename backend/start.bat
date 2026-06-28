@echo off
cd /d %~dp0
echo ============================================
echo   PromptCanvas - AI 生图工作室
echo   启动中...
echo ============================================
echo.
echo 浏览器访问: http://localhost:8000
echo API 文档:   http://localhost:8000/docs
echo.
echo 按 Ctrl+C 停止服务
echo ============================================
echo.
C:\Users\Administrator\.workbuddy\binaries\python\versions\3.14.3\python.exe -m uvicorn app.main:app --host 0.0.0.0 --port 8000 --log-level info
pause
