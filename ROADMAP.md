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

## 0.3: ready for other people

- [ ] First public release, then a new ISO every month
- [ ] Signed system images
- [ ] Own boot screen and login screen
- [ ] One ISO file to download, hosted on Cloudflare R2 (the workflow is ready, the account setup isn't)

## 0.4: privacy dashboard

- [ ] **Live info on the wallpaper, like Kodachi:** public and local IP address, location, VPN and Tor status, DNS, processor, graphics card, memory, temperatures and network speed
  - Sits on the right side, clear of the car, in the headlight green. The taskbar and start menu stay as they are
  - One click hides the IP address and location, for people who stream or share their screen
  - Public IP and location need an outside lookup, so the welcome page asks first
- [ ] One window for VPN, Tor, DNS and firewall status, inspired by Kodachi
- [ ] VPN kill switch
- [ ] Choose which apps go through the VPN, so games stay fast

## 0.5: moving from Windows

- [ ] Copy files, bookmarks and wallpaper from a Windows drive
- [ ] Windows 11 virtual machine in one click
- [ ] Older Nvidia cards (GTX 10-series and earlier)

## 1.0 and later

- [ ] **Hardware monitor with an HWiNFO-style layout**, written from scratch on top of Linux's own sensor drivers. Every sensor in one list, with minimum, maximum and logging.
- [ ] More of the small Windows tools people miss, rebuilt as native apps
- [ ] **Join a Windows domain** and follow its group policies, using Samba and SSSD
- [ ] **A small-office server edition** that hosts the domain itself, using Samba
