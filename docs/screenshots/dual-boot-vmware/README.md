# Pictures for the dual boot steps in VMware

From Sam's test of 0.7.1 on December 26, cut to the window itself. They go on the website when the test has passed.

| Picture | Step |
|---|---|
| `01-windows-wants-tpm.png` | What Windows Setup says without a TPM. The virtual machine is missing it, not the PC |
| `02-encryption-page.png` | VM > Settings > Options > Encryption, then Encrypt |
| `03-encrypt-only-tpm-files.png` | "Only the files needed to support a virtual TPM", with a password. The password fields are emptied here |
| `04-add-tpm.png` | Hardware > Add > Trusted Platform Module > Finish. Encrypting alone doesn't add it, and it's easy to miss (Sam ran into this) |
| `05-tpm-needs-encryption.png` | Why both steps are needed: without the encryption, VMware doesn't let you add the TPM |
| `06-windows-drive-wrong-one-marked.png` | Both drives in Windows Setup. The 100 GB one is marked here, and Windows belongs on the 80 GB one. Use a picture with Disk 0 marked on the website |
| `07-windows-update-23-minutes.png` | For the time comparison, not a step: Windows Setup wants to update first and says "About 23 minutes". "Update later" skips it |
| `08-windows-wants-an-account.png` | Windows Setup asks for a Microsoft account, and says that device encryption then turns on by itself. That matters for dual boot: a locked Windows drive is left out of the startup menu |
| `09-windows-privacy-switches.png` | For the comparison, not a step: the end of the privacy page. All five switches were on |
| `10-encryption-turning-off.png` | Settings > Privacy & security > Device encryption, turned off for the first round. Windows had turned it on by itself |
| `11-secure-boot-off.png` | VM > Settings > Options > Advanced: "Enable secure boot" unticked, with the virtual machine off |
| `12-framewraith-cd-on.png` | VM > Settings > Hardware: the CD/DVD drive with the Framewraith ISO, "Connect at power on" ticked. The one with Windows11.iso gets unticked |
| `13-installer-windows-marked.png` | The installer, behind "Change destination": "Windows is on this drive" on the 80 GB one, and the 100 GB one ticked. It shows them as 85.9 and 107 GB, which is the same size counted another way |
| `14-installer-what-gets-erased.png` | Review and install: what stays and what gets erased. Cut above the account name |
| `15-welcome-found-windows.png` | Welcome > Your PC: "Windows on this PC. Found, and it's in the startup menu", with the Restart into Windows button |
| `16-startup-menu.png` | The startup menu with "Start Windows" as the last line |
| `17-waking-the-drive.png` | For us, not for the website: the error line that shows before Windows starts. Take a new picture when it's gone |
| `18-restart-into-windows.png` | The question after clicking Restart into Windows |
| `19-power-on-to-firmware.png` | Right-click the virtual machine > Power > "Power On to Firmware", not the green button. Otherwise Windows starts, and not the ISO (Sam, December 27) |
| `20-boot-manager-cd-drive.png` | VMware's blue Boot Manager after that. (2.0) is the second CD/DVD drive, the one with the Framewraith ISO. Arrow keys, then Enter |
| `21-welcome-opening-the-installer.png` | From here on: 0.7.3 on December 27. The live desktop's window after clicking Install |
| `22-choose-the-drive.png` | The installer says which drive has Windows |
| `23-what-stays-what-goes.png` | Review page, cut above the account name |
| `24-installing.png` | 29 percent, about 7 minutes left |
| `25-installed-and-the-blue-screen.png` | Done in 7 minutes, with the steps for the blue screen |
| `26-startup-menu-before.png` | The startup menu in 0.7.3, the last version with the plain one. For a before and after next to 0.7.4 |
| `27-startup-menu-after.png` | The startup menu in 0.7.4, with Secure Boot on and a Windows drive that's locked with BitLocker |

`site/dual-boot.html` uses 15 and 18 to 25. Before it goes live with 0.7.4: a new picture 18 and the new startup menu, and a check of the blue screen's 10 seconds.

Still to come: the 80 GB drive marked in Windows Setup.
