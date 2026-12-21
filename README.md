# Kontinuity Deck releases

[Download Kontinuity Deck](https://kontinuity.net/download/) for Apple silicon macOS or Ubuntu Linux amd64. The [latest release](https://github.com/Keon-Systems/kontinuity-releases/releases/latest) contains the same installers.

The full Windows Deck 0.1.3 installer has been withdrawn. Windows users can use the [standalone CLI](https://kontinuity.net/cli/).

Choose the DMG on macOS or the DEB on Ubuntu. Compare the downloaded file's SHA-256 with its entry in `SHA256SUMS-all.txt`.

On macOS, use `shasum -a 256 <file>`. On Linux, use `sha256sum <file>`.

Version 0.1.3 includes the native worktree lock dependency for Lumber Jack. The Deck can preview recovery for an idle worktree and hold it when another process is using it. The Mac app is not notarized.
