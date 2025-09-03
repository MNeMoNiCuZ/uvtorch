# uvtorch

`uvtorch` is a collection of scripts designed to simplify the installation of PyTorch, torchvision, and torchaudio, with a focus on detecting the appropriate CUDA version and utilizing a local wheel cache for faster, more efficient installations.

## 📄 License

This project is licensed under the Apache-2.0 License - see the [LICENSE](LICENSE) file for details.

## 📂 Core Files

*   `torchinstall.py`: The main Python script responsible for detecting the CUDA version, managing the pip wheel cache, and installing PyTorch and its related libraries.
*   `torch.bat`: A Windows batch file that executes `torchinstall.py` using `pip` for installation.
*   `uvtorch.bat`: A Windows batch file that also executes `torchinstall.py`. **Note**: While this script sets `TORCH_INSTALLER=uv`, the current `torchinstall.py` only utilizes `pip` for installations. Future updates may integrate `uv` as an alternative installer.
*   `LICENSE`: The license file for the project.
*   `.gitignore`: Specifies intentionally untracked files to ignore by Git.

## ✨ Features

*   **Automated CUDA Detection**: Automatically detects the installed CUDA version to ensure compatibility with PyTorch.
*   **Local Wheel Caching**: Utilizes a local cache directory (`~/my-pip-cache`) to store downloaded wheels, significantly speeding up subsequent installations.
*   **Simplified Installation**: Provides easy-to-use batch scripts for one-click installation of PyTorch, torchvision, and torchaudio.
*   **Dependency Management**: Handles the installation of core PyTorch libraries.

## 🚀 How to Use

1.  **Ensure Python is Installed**: Make sure you have Python (3.8+) installed and added to your system's PATH.
2.  **Ensure CUDA is Installed (if applicable)**: If you plan to use GPU acceleration, ensure you have a compatible NVIDIA GPU and the CUDA Toolkit installed.
3.  **Run the Installation Script**:
    *   To install using `pip` (default behavior): Double-click `torch.bat`.
    *   To attempt installation with `uv` (if `uv` is installed and `torchinstall.py` is updated to support it): Double-click `uvtorch.bat`.

The script will automatically detect your Python and CUDA versions, then proceed with the installation.

### Running from Anywhere (Adding to PATH on Windows)

To run `torch` or `uvtorch` from any directory or within any virtual environment, you can add the directory containing `torch.bat` and `uvtorch.bat` to your system's PATH environment variable.

**Steps to add to PATH:**

1.  **Copy the path**: Navigate to the directory where `torch.bat` and `uvtorch.bat` are located (e.g., `C:\Users\MNeMiC\Desktop\New Folder\uvt\uvtorch`). Copy this full path.
2.  **Open System Properties**:
    *   Right-click on "This PC" or "My Computer" and select "Properties".
    *   Click on "Advanced system settings".
3.  **Environment Variables**:
    *   In the "System Properties" window, click the "Environment Variables..." button.
4.  **Edit PATH**:
    *   Under "System variables" (or "User variables" if you only want it for your user account), find the variable named `Path` and select it.
    *   Click "Edit...".
5.  **Add New Path**:
    *   In the "Edit environment variable" window, click "New" and paste the directory path you copied in step 1.
    *   Click "OK" on all open windows to save the changes.
6.  **Verify**: Open a **new** Command Prompt or PowerShell window and type `torch` or `uvtorch`. If the installation script starts, you've successfully added it to your PATH.

After adding to PATH, you can simply type `torch` or `uvtorch` in any command prompt or PowerShell window (including those activated for virtual environments) to run the respective installation script.

## ⚙️ Configuration

The `torchinstall.py` script can be modified to adjust certain behaviors:

*   `BASE_URL`: Change the base URL for PyTorch wheel downloads if needed.
*   `CACHE_DIR`: Modify the path for the local pip cache directory.

For advanced users, you can inspect `torchinstall.py` to understand the installation logic and customize it further.
