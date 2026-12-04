# Kontinuity Deck releases

[Download Kontinuity Deck for Windows](https://kontinuity.net/download/windows/) or get the same installer and checksum from the [latest release](https://github.com/Keon-Systems/kontinuity-releases/releases/latest).

Each Windows release includes an x64 MSI and a `SHA256SUMS` file. For version 0.1.1, run this command in PowerShell and compare the result with the checksum for the MSI.

```powershell
(Get-FileHash "$env:USERPROFILE\Downloads\KontinuityDeck-0.1.1-x64.msi" -Algorithm SHA256).Hash
```

Version 0.1.1 is unsigned. Windows may display an unknown publisher prompt during installation.
