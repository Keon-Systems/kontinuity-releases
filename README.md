# Kontinuity Deck releases

[Download Kontinuity Deck](https://kontinuity.net/download/) for Windows x64, Apple silicon macOS, or Ubuntu Linux amd64. The [latest release](https://github.com/Keon-Systems/kontinuity-releases/releases/latest) contains the same installers.

<<<<<<< HEAD
Choose the MSI on Windows, the DMG on macOS, or the DEB on Ubuntu. Compare the downloaded file's SHA-256 with its entry in `SHA256SUMS-all.txt`. On Windows, `SHA256SUMS` also lists the x64 MSI.
=======
- **Windows:** download `KontinuityDeck-<version>-x64-setup.exe` from the [latest release](https://github.com/Keon-Systems/kontinuity-releases/releases/latest).
- **macOS (Apple silicon):** when a `.dmg` is listed on the release, download it, open the disk image, and drag Kontinuity Deck to Applications. The build is unsigned and not notarized.
- **Linux (x86-64):** choose `.deb` for Debian/Ubuntu, `.rpm` for Fedora, or `.AppImage` for a standalone download. For AppImage, mark the file executable before launching it.
- **Windows instructions:** https://kontinuity.net/download/windows/
>>>>>>> da94b98 (README updates)

In PowerShell, run `Get-FileHash -Algorithm SHA256 <file>`. On macOS, use `shasum -a 256 <file>`. On Linux, use `sha256sum <file>`.

<<<<<<< HEAD
Version 0.1.3 includes the native worktree lock dependency for Lumber Jack. The Deck can preview recovery for an idle worktree and hold it when another process is using it. The Windows installer is unsigned and the Mac app is not notarized.
=======
```powershell
(Get-FileHash "$env:USERPROFILE\Downloads\KontinuityDeck-0.1.0-x64-setup.exe" -Algorithm SHA256).Hash
```

On macOS, use `shasum -a 256 "path/to/download.dmg"`; on Linux, use `sha256sum "path/to/download"`. Compare the digest with the line for that filename in the release's `SHA256SUMS`.

The Windows installers are not code-signed yet, so Windows SmartScreen shows "Windows protected your PC". Click **More info**, then **Run anyway**.

### Staging macOS and Linux assets (maintainers)

Run the source repository's `desktop.yml` workflow with `platforms=all`. After both the macOS and Linux bundle jobs succeed, use Python 3 and a `gh` login with artifact read access:

```sh
python3 scripts/stage-installers.py RUN_ID staging/RUN_ID
```

This creates a new local directory with the four installers and their `SHA256SUMS`; it does not publish them. Before publishing, smoke-test each platform and include any Windows checksum in the same release manifest.
>>>>>>> da94b98 (README updates)
