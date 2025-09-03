import os
import sys
import subprocess

BASE_URL = "https://download.pytorch.org/whl"
CACHE_DIR = os.path.expanduser("~/my-pip-cache").replace("/", "\\")

if not os.path.exists(CACHE_DIR):
    os.makedirs(CACHE_DIR)

python_version = f"cp{sys.version_info.major}{sys.version_info.minor}"

def detect_cuda_version():
    try:
        result = subprocess.run(["nvcc", "--version"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        if result.returncode == 0:
            for line in result.stdout.splitlines():
                if "release" in line:
                    version_str = line.split("release")[-1].split(",")[0].strip()
                    return f"cu{version_str.replace('.', '')}"
        else:
            result = subprocess.run(["nvidia-smi"], stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            if result.returncode == 0:
                for line in result.stdout.splitlines():
                    if "Driver Version" in line:
                        version_str = line.split("Driver Version:")[-1].split("(")[0].strip()
                        major, minor = version_str.split('.')[:2]
                        return f"cu{major}{minor}"
    except Exception as e:
        print(f"Failed to detect CUDA version: {e}")
    return None

cuda_version = detect_cuda_version()

if not cuda_version:
    print("CUDA version detection failed. Ensure 'nvcc' or 'nvidia-smi' is in your PATH.")
    sys.exit(1)

print(f"Detected Python version: {python_version}")
print(f"Detected CUDA version: {cuda_version}")

def is_wheel_cached(package_name):
    for wheel_file in os.listdir(CACHE_DIR):
        if package_name in wheel_file:
            parts = wheel_file.split('-')
            if len(parts) >= 3 and parts[2] == python_version:
                print(f"Found cached version of {package_name} at {os.path.join(CACHE_DIR, wheel_file)}.")
                return os.path.join(CACHE_DIR, wheel_file)
    print(f"No cached version of {package_name} found.")
    return None

def get_installed_version(pkg):
    try:
        import importlib.metadata as importlib_metadata
    except ImportError:
        import importlib_metadata
    try:
        return importlib_metadata.version(pkg)
    except Exception:
        return None

def install_package(package_name):
    cached_wheel = is_wheel_cached(package_name)
    if cached_wheel:
        print(f"Installing {package_name} from cache...")
        cmd = [sys.executable, "-m", "pip", "install", cached_wheel]
        version_str = None
    else:
        print(f"No cached wheel for {package_name}. Downloading and installing the latest version...")
        # This installs latest version available on CUDA index and PyPI
        cmd = [
            sys.executable, "-m", "pip", "install", package_name,
            f"--index-url={BASE_URL}/{cuda_version}",
            "--extra-index-url", "https://pypi.org/simple"
        ]
        version_str = package_name  # version unknown here; pip will pick latest compatible

    result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    if result.returncode == 0:
        installed_ver = get_installed_version(package_name)
        if installed_ver:
            print(f"Successfully installed {package_name} version {installed_ver}.")
        else:
            print(f"Successfully installed {package_name}.")
    else:
        print(f"Failed to install {package_name}. Error:\n{result.stderr}")
        sys.exit(1)

for pkg in ["torch", "torchvision", "torchaudio"]:
    install_package(pkg)

print("Installation completed successfully!")
