# Roadmap

## 0.2: the foundation (now)

- [x] AMD, Intel and Nvidia drivers in one image
- [x] Windows 11, Windows 10 and Mac desktop styles
- [x] Own wallpaper, start menu logo and accent color
- [x] Privacy mode, VPN, private browsers, virus scanner
- [x] `how`: ask for a command in plain English
- [x] KVM virtual machines
- [ ] Install, update and roll back in a virtual machine
- [ ] Install next to Windows 11 on a real AMD PC
- [ ] Test on a real Nvidia PC

## 0.3: two desktops (the next build, after 0.2 passes its test)

People pick one on the welcome page and can switch at any time.

- [ ] **Command Center:** high tech, with the feel of Kodachi, in our own design
  - Live panels down the right side of the wallpaper, in the headlight green
  - Network: public and local IP address, location, VPN and Tor status, DNS, hardware (MAC) address, speed
  - PC: processor, graphics card, memory, temperatures
  - A dock with the privacy and security tools, grouped by job. The Windows-style taskbar and start menu stay
  - One click hides the IP address and location, for people who stream or share their screen
  - Public IP and location need an outside lookup, so the welcome page asks first
  - Has to stay light: no effect on frame rates in games
- [ ] **Clean:** a plain wallpaper, taskbar and start menu, with nothing else, ready to customize
- [ ] Both work with the Windows 11, Windows 10 and Mac layouts
- [ ] **Privacy Tools** folder on the desktop
- [ ] **Better car wallpaper:** a clean badge in place of the blur, a much darker building without the orange trim, and the car moved left to make room for the panels
- [ ] A plain dark wallpaper without the car

## 0.4: ready for other people

- [ ] First public release, planned for February 1, 2027, then a new ISO every month
- [ ] Signed system images
- [ ] Own boot screen and login screen
- [x] One ISO file to download, hosted on Cloudflare R2

## 0.5: privacy dashboard

- [ ] One window for VPN, Tor, DNS and firewall status, inspired by Kodachi
- [ ] VPN kill switch
- [ ] Choose which apps go through the VPN, so games stay fast

## 0.6: moving from Windows

- [ ] Copy files, bookmarks and wallpaper from a Windows drive
- [ ] Windows 11 virtual machine in one click
- [ ] Older Nvidia cards (GTX 10-series and earlier)

## 1.0 and later

- [ ] **Hardware monitor with an HWiNFO-style layout**, written from scratch on top of Linux's own sensor drivers. Every sensor in one list, with minimum, maximum and logging.
- [ ] More of the small Windows tools people miss, rebuilt as native apps
- [ ] **Join a Windows domain** and follow its group policies, using Samba and SSSD
- [ ] **A small-office server edition** that hosts the domain itself, using Samba
