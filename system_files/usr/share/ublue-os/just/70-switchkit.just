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

# Install a set of apps. Options: hardware | onlyoffice | libreoffice | windows-apps
[group("switching")]
install-set NAME:
    @/usr/libexec/switchkit/install-flatpaks {{ NAME }}
