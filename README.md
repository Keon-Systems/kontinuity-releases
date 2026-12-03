# Kontinuity releases

Public downloads for Kontinuity Deck. Source code lives elsewhere; this repository only hosts release files and their checksums.

- **Windows:** download `KontinuityDeck-<version>-x64-setup.exe` from the [latest release](https://github.com/Keon-Systems/kontinuity-releases/releases/latest).
- **Instructions:** https://kontinuity.net/download/windows/

Each release lists `SHA256SUMS`. Check your download in PowerShell:

```powershell
(Get-FileHash "$env:USERPROFILE\Downloads\KontinuityDeck-0.1.0-x64-setup.exe" -Algorithm SHA256).Hash
```

The installers are not code-signed yet, so Windows SmartScreen shows "Windows protected your PC". Click **More info**, then **Run anyway**.
