# Privacy Policy for Kemudi

> **DRAFT: not yet approved by the publisher and not reviewed by a lawyer.** The statements below were checked against the source code (commit `22bd4629`) on 2026-12-20. Check them again when the code changes.

**Last updated:** 2026-12-20

This policy applies to the Android application **Kemudi**, published by **PT. Garuda Sakha Technology** ("we", "us").

## 1. Identification

- **Application name:** Kemudi
- **Package name:** `app.kemudi.receiver` (provisional)
- **Publisher:** PT. Garuda Sakha Technology
- **Contact email:** admin@garudatechnology.com
- **WhatsApp:** +6289520043000
- **Source code:** https://github.com/roothackid/kemudi

## 2. In short

- We run no server for Kemudi, and the app sends us no data.
- The app has no account, no advertising, no analytics, no tracking and no crash reporting.
- Your data stays on your devices, apart from the cases in sections 4, 5 and 6.

Kemudi works as a screen and controls for a phone: an Android phone running Android Auto, or an iPhone in CarPlay mode. Maps, music, messages and contacts are handled by your phone, under Google's or Apple's privacy policy. Kemudi shows the picture and plays the sound the phone sends.

## 3. What the app handles on your device

- **Location.** If you allow location access, the position of the device running Kemudi is passed to your phone. The setting for this is on by default and you can turn it off. The app also uses the position for day and night switching and for speed-dependent volume, and keeps the places you save and the last known position in its settings.
- **Microphone.** Your voice is passed to your phone for voice commands and calls. The app does not save microphone audio or the projected screen to storage.
- **Phones, car and networks.** To reconnect, the app keeps the names and Bluetooth addresses of your phones and car, and Wi-Fi or hotspot names and passwords.
- **Calls, contacts and messages.** The app has no feature that reads or stores your contacts, call log, messages or phone number.

Settings and pairing data are kept in the app's own storage.

## 4. Copies outside the app's own storage

- **Android backup.** Kemudi does not switch Android's backup off. Depending on your device's settings, Android may copy the app's data, including saved places, paired phones and Wi-Fi passwords, to your Google account or to a new device.
- **Settings export.** A file you create yourself. It holds your settings, including the hotspot password and saved places. Keep it private.
- **Logs.** Log recording is off by default. A log can contain device and phone names, Bluetooth, Wi-Fi and network addresses, network names and details of your device. At the most detailed level it can also contain data exchanged with your phone. On Android 12 and older, if the log permission has been granted by hand (with a computer or root), a log may also contain lines written by other apps. Logs can be saved in the app's folder or in a Downloads folder; on older Android, other apps with storage access can read files in Downloads. Nothing is sent automatically. Read a log before you share it.

Uninstalling Kemudi removes the app's own storage. Files you saved to shared folders, and backup copies, remain until you delete them.

## 5. Other apps on the same device

- The connection state (for example connected or disconnected, the connection type and the reason) is announced on the device, so that automation tools can react to it. Other apps can receive it.
- Turn-by-turn directions, including the destination, are passed only to the apps you choose for navigation sharing, or to apps signed with Kemudi's own key.
- Now-playing information and navigation notices appear in Android's media controls and notifications. Apps you have allowed to read notifications can see them.
- Automation apps can send commands such as connect or disconnect. Reading or changing settings and exporting logs work only if you turn on **Allow external configuration**, which is off by default. While it is on, another app can read your settings, including saved places and some Bluetooth addresses. Wi-Fi names and passwords are left out.
- On some head units the app talks to services built in by the manufacturer, for example for Bluetooth, steering-wheel keys and audio.

## 6. Internet connections and third parties

The connection between your phone and Kemudi is local (USB, Bluetooth or Wi-Fi) and does not pass through any server of ours.

| When | Who receives data | What they receive |
| --- | --- | --- |
| You tap **Check for updates** | GitHub | Your IP address and the app name `Kemudi-App` |
| You open the map to pick a place | OpenStreetMap tile servers | Your IP address, the usual browser details of your device and the map area you view |
| You use the **Nearby** wireless mode | Google Play services (Nearby Connections) and your phone | Your device model is given to the phone as this device's name. Google's terms apply to Google Play services |
| You open a link in the app | The site you open, in your browser | Whatever your browser sends |

The map is drawn with Android's WebView component, which Google provides and which follows your device's own settings. Your phone uses the internet on its own, under Google's or Apple's privacy policy.

## 7. Permissions

- **Location** (approximate and precise; the GitHub build can also use it in the background if you choose "Allow all the time"): navigation, day and night switching, speed-dependent volume, and finding Wi-Fi and Bluetooth devices on some Android versions.
- **Microphone and audio settings:** voice and sound.
- **Bluetooth, nearby Wi-Fi devices, Wi-Fi and network state, internet, USB access:** find the phone and keep the connection.
- **Phone state:** declared by the app; the app does not read your phone number or call log.
- **Notifications, foreground service, full-screen alerts, display over other apps, keep awake, turn the screen on, start at boot and related system permissions:** keep a session running, show it, offer the floating button and start automatically.
- **Modify system settings:** turn on the hotspot automatically for wireless connections.
- **Storage:** save logs and exports on older Android versions.
- **Read logs** (Android 12 and older, only if granted by hand): fuller log exports, and steering-wheel keys on some Dongfeng head units, where only the vendor's key messages are read.
- **Root or Shizuku** (only if you grant it): optional system functions on head units.
- **Device administrator** (optional): only to lock the screen so it turns off.
- **VPN** (GitHub build, offline mode): a local VPN with no server. While it is on, internet traffic from other apps is not delivered. Kemudi does not read or record it.

You can refuse or withdraw permissions in Android's settings. Features that need a refused permission will not work.

## 8. Changes

We will publish changes to this policy with a new "Last updated" date.

## 9. Contact

PT. Garuda Sakha Technology

- Email: admin@garudatechnology.com
- WhatsApp: +6289520043000
