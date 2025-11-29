# Debian 13 (Trixie) Setup for SyMoNeuRaL

This doc configures Debian Trixie for:

- NVIDIA GPU compute
- Stable Diffusion
- Python dev
- Safe updates

## Confirm Trixie

```bash
lsb_release -a
```

Should show `Codename: trixie`.

## `/etc/apt/sources.list`

```text
deb http://deb.debian.org/debian trixie main contrib non-free non-free-firmware
deb http://deb.debian.org/debian trixie-updates main contrib non-free non-free-firmware
deb http://security.debian.org/debian-security trixie-security main contrib non-free non-free-firmware

# Backports
deb http://deb.debian.org/debian trixie-backports main contrib non-free non-free-firmware
```

Then:

```bash
sudo apt update
sudo apt upgrade -y
```

## Firmware

```bash
sudo apt install firmware-linux firmware-misc-nonfree firmware-iwlwifi firmware-realtek -y
```

## NVIDIA Driver

```bash
sudo apt install nvidia-driver nvidia-detect -y
sudo reboot
nvidia-smi
```

## CUDA Toolkit

```bash
sudo apt install nvidia-cuda-toolkit -y
```

## PyTorch with CUDA

```bash
pip install torch torchvision torchaudio --extra-index-url https://download.pytorch.org/whl/cu121
```

Test:

```bash
python3 - << 'EOF'
import torch
print("CUDA:", torch.cuda.is_available())
print("GPU:", torch.cuda.get_device_name(0))
EOF
```

## Dev Tools

```bash
sudo apt install build-essential pkg-config python3-dev libssl-dev -y
python3 -m venv ~/venv_symon
source ~/venv_symon/bin/activate
```

## Disable Nouveau (if needed)

```bash
sudo nano /etc/modprobe.d/blacklist-nouveau.conf
```

```text
blacklist nouveau
options nouveau modeset=0
```

```bash
sudo update-initramfs -u
sudo reboot
```

## Headless GPU Xorg (optional)

```bash
sudo nano /etc/X11/xorg.conf
```

```text
Section "Device"
    Identifier "Nvidia Card"
    Driver "nvidia"
    Option "AllowEmptyInitialConfiguration" "true"
EndSection
```

## Do NOT:

- Mix Bookworm + Trixie repos  
- Install NVIDIA `.run` drivers  
- Install CUDA from NVIDIA.com  
- Use random PPAs  

## Readiness Checklist

- `nvidia-smi` works  
- `torch.cuda.is_available()` is True  
- System updates cleanly  
- No firmware errors in `dmesg`  
