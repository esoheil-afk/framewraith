# Pictures for the dual boot steps in VMware

From Sam's test of 0.7.1 on December 26, cut to the window itself. They go on the website when the test has passed.

| Picture | Step |
|---|---|
| `01-windows-wants-tpm.png` | What Windows Setup says without a TPM. The virtual machine is missing it, not the PC |
| `02-encryption-page.png` | VM > Settings > Options > Encryption, then Encrypt |
| `03-encrypt-only-tpm-files.png` | "Only the files needed to support a virtual TPM", with a password. The password fields are emptied here |
| `04-add-tpm.png` | Hardware > Add > Trusted Platform Module > Finish. Encrypting alone doesn't add it, and it's easy to miss (Sam ran into this) |

Still to come: picking the 80 GB drive, Secure Boot off, switching the CD drives, what the installer says about each drive, the startup menu with "Start Windows", and the button in Welcome.
