set -e
mkdir -p build out && cd build
lb config --distribution bookworm --binary-images iso-hybrid --debian-installer none \
  --archive-areas "main contrib non-free-firmware"
mkdir -p config/package-lists config/includes.chroot/opt/kba config/includes.chroot/etc/xdg/openbox config/includes.chroot/etc/lightdm/lightdm.conf.d
cat > config/package-lists/kba.list.chroot <<L
xorg
openbox
lightdm
sudo
python3-tk
python3-pil
python3-pil.imagetk
firefox-esr
xterm
pcmanfm
mousepad
ristretto
network-manager-gnome
pulseaudio
wine
wine64
picom
fonts-dejavu
firmware-linux
firmware-iwlwifi
firmware-realtek
L
cp -r ../kba/. config/includes.chroot/opt/kba/
printf 'python3 /opt/kba/shell.py &\nnm-applet &\npicom --backend xrender -f &\n' > config/includes.chroot/etc/xdg/openbox/autostart
printf '[Seat:*]\nautologin-user=user\nautologin-session=openbox\nuser-session=openbox\n' > config/includes.chroot/etc/lightdm/lightdm.conf.d/50-kba.conf
mkdir -p config/hooks/live config/includes.chroot/usr/share/wine/mono
printf '#!/bin/sh\nset -e\ndpkg --add-architecture i386\napt-get update\napt-get install -y wine32:i386\n' > config/hooks/live/10-wine32.hook.chroot
chmod +x config/hooks/live/10-wine32.hook.chroot
apt-get install -y curl ca-certificates
curl -fL -o config/includes.chroot/usr/share/wine/mono/wine-mono-7.4.0-x86.msi https://dl.winehq.org/wine/wine-mono/7.4.0/wine-mono-7.4.0-x86.msi
lb build
cp *.iso ../out/KBA-OS.iso
