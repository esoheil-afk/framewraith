# vim: set ft=make :

# Change the desktop style. Options: windows | classic | mac | undo | status
[group("switching")]
desktop-style STYLE="status":
    @switchkit layout {{ STYLE }}

# Install Claude Desktop (Linux beta)
[group("switching")]
install-claude:
    @/usr/libexec/switchkit/install-claude

# Install ChatGPT Desktop (Linux preview)
[group("switching")]
install-chatgpt:
    @/usr/libexec/switchkit/install-chatgpt

# Turn on KVM virtual machines for your account
[group("switching")]
setup-vms:
    @/usr/libexec/switchkit/setup-vms

# Install WinBoat, which runs Windows apps from a hidden Windows VM
[group("switching")]
install-winboat:
    @/usr/libexec/switchkit/install-winboat

# Install a set of apps. Run without a valid name to see the list
[group("switching")]
install-set NAME="":
    @/usr/libexec/switchkit/install-flatpaks {{ NAME }}

# Hide this PC better on networks. Options: on | off | status
[group("switching")]
privacy STATE="status":
    @/usr/libexec/switchkit/privacy {{ STATE }}

# Install Kali Linux security tools in a container
[group("switching")]
install-security-lab:
    @/usr/libexec/switchkit/install-security-lab

# Install or update PowerShell, in your own folder. Take it out with: ujust install-powershell remove
[group("switching")]
install-powershell what="":
    @/usr/libexec/switchkit/install-powershell {{ what }}
