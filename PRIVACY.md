# Privacy Policy for Kemudi

> **DRAFT. Not reviewed, not ready to publish.**
> The statements about data below were carried over from the upstream project's policy. They have **not** been checked against the code of this version. A privacy policy is a legal statement by the publisher, so the owner of the project must verify every line before any release or store listing.

**Last updated:** 2026-12-20

This policy applies to the Android application **Kemudi**, published by **PT. Garuda Sakha Technology** ("we", "us").

## 1. Identification

- **Application name:** Kemudi
- **Package name:** `app.kemudi.receiver` (provisional)
- **Publisher:** PT. Garuda Sakha Technology
- **Contact email:** admin@garudatechnology.com
- **WhatsApp:** +6289520043000
- **Source code:** https://github.com/roothackid/kemudi

## 2. Personal data (to verify)

Kemudi works as a display and input receiver for an Android phone that runs Android Auto. The content shown on screen (maps, music information, messages, contacts) stays on the phone and is handled by Android Auto on that phone, under Google's own privacy policy.

Upstream states that its app collects, stores and shares no personal data. **Verify this for Kemudi** by reading the code and checking which network calls the app makes (for example the update check, which reads the release list of the repository above from GitHub's API and must be reviewed again before release).

## 3. Permissions (to verify against the manifest)

Upstream lists these permissions and purposes. Confirm each one still applies:

- **Microphone:** passes your voice to Android Auto on the phone during voice commands. Upstream says audio is streamed and never stored or sent elsewhere.
- **Location (fine, coarse, background on some builds):** with the "GPS for navigation" setting on, passes the device's position to Android Auto. Upstream says it is not stored or shared.
- **Foreground service permissions:** keep a projection session, audio and microphone capture running.
- **USB, Bluetooth, nearby Wi-Fi, network state:** find and keep the local connection to the phone.

## 4. Third parties

Upstream states there are no analytics, advertising or tracking libraries. Verify this by auditing the dependency list before release.

## 5. Storage

Upstream states that settings are stored only on the device, in the app's private storage, and removed when the app is uninstalled.

## 6. Changes

We will publish changes to this policy with a new "Last updated" date.

## 7. Contact

PT. Garuda Sakha Technology

- Email: admin@garudatechnology.com
- WhatsApp: +6289520043000
