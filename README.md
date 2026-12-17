# Kemudi

Kemudi turns an Android tablet or an Android head unit into a screen for Android Auto. The phone runs Android Auto, Kemudi shows it on the bigger screen and passes touch, keys, audio and the microphone back to the phone. Connection is by USB cable, over Wi-Fi, or on the same device ("self mode").

**Status: early work, not released.** The first build has not been run on a device yet. Anything below that sounds finished is a plan.

## Based on other people's work

Kemudi is a modified version of [Open Headunit](https://github.com/andreknieriem/open-headunit) (formerly Headunit Revived), which continues Michael A. Reid's original [Headunit](https://github.com/mikereidis/headunit) project. All of it is licensed under the GNU Affero General Public License v3. See `LICENSE`, `NOTICE` and `COPYRIGHT_MICHAEL_REID_GPLv3AFFERO.txt`.

Android Auto is a trademark of Google LLC. Kemudi is not made by or affiliated with Google.

## What differs from upstream so far

- a new name, application id and signing key
- no upstream donation links, update checks or issue links
- a new design direction (night-first, large touch targets, a violet accent), still to be applied to the screens

## Building

The upstream build notes still apply to the code: [docs/UPSTREAM-README.md](docs/UPSTREAM-README.md). They talk about the upstream product by its own name.

You need JDK 17 or newer, the Android SDK (platform 36), the NDK version named in `app/build.gradle.kts`, and CMake 3.22.1.

Release signing reads `key.properties` in the repository root. That file and any `*.jks` key are ignored by git. Never commit them.

## Privacy

See `PRIVACY.md`. It is a draft.

## License

GNU Affero General Public License v3. If you run a modified version for other people, you must offer them the source of that version.
