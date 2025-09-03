@echo off
echo Installing PyTorch using pip...
echo.

set TORCH_INSTALLER=pip
python "%~dp0install_torch.py"

echo.
echo Installation completed successfully!
pause
