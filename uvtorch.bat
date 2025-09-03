@echo off
echo Installing PyTorch using uv...
echo.

set TORCH_INSTALLER=uv
python "%~dp0install_torch.py"

echo.
echo Installation completed successfully!
pause
