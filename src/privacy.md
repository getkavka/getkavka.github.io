---
description: How Kavka handles subscription data, optional iCloud features, device permissions, and public support.
---

# Privacy policy

## Your subscription library

Kavka stores the subscriptions you enter, including prices, dates, notes, participant names, and any thumbnails you add. The library is stored on your device by default. You don’t need a Kavka account. Kavka does not connect to your bank, read your email inbox, or carry out payments for the subscriptions you track.

## iCloud and household sharing

- **Private sync.** If you turn on iCloud sync in a build that supports it, Kavka uses your private Apple iCloud storage to sync the library. Reopen Kavka after changing the setting. Turning sync off does not delete copies already in iCloud.
- **Household sharing.** This is separate from private sync. If you publish a household list, Apple’s iCloud service hosts a view-only copy for people you invite. It contains the selected subscription names, current full prices and currencies, billing intervals, and active or paused status. It does not include notes, participant names, photos, documents, categories, tags, reminder dates, or price history. Editing your library doesn’t update the shared copy until you publish an update. Manage access or stop sharing in Kavka’s household settings.

See [Apple’s privacy policy](https://www.apple.com/legal/privacy/) for how Apple handles data in its services.

## Documents and permissions

- **PDFs, scans and photos.** Kavka reads PDFs and scans you select on the device. It uses the camera if you choose to scan on a device with that option. Text recognition and the optional Apple Intelligence suggestions in Kavka run on the device. Kavka does not send source documents to an AI service or save them as attachments in your library. Details you confirm and save become part of the subscription entry. If you select a photo for a subscription, Kavka stores a small thumbnail with that entry.
- **Reminders, widgets and Apple Watch.** Kavka schedules local notifications if you allow them. Widgets, the Mac menu bar, and a paired Apple Watch can show summaries of spending or upcoming payments, including subscription names and amounts. App lock hides details in these views and in new reminders. A disconnected watch may still show an earlier summary until it reconnects.
- **Device authentication.** App lock uses Apple’s device authentication. Kavka does not receive your biometric data or passcode.
- **Calendar, Siri and search.** If you add a deadline to Calendar, the date and event details go to the system calendar and may sync through its provider. If you enable subscription search, Kavka makes subscription names available to Apple’s system search. Optional Siri Suggestions share actions, not names or prices. If you run a Shortcut or ask Siri for details, the result can appear in that system feature.

## Exchange rates and release reporting

Kavka requests public reference exchange rates from [Frankfurter](https://frankfurter.dev/#faq). The request uses a fixed USD base and contains no library data. The service and its network provider can receive technical connection information such as an IP address. Currency conversions are calculated on the device.

There are no advertising trackers or embedded analytics SDKs in Kavka or on this site. Apple handles App Store transactions and provides its own reporting. For release monitoring, a separate reporting job may send aggregate figures from Apple to PostHog, such as crash counts, store conversion, refund counts, and counts by star rating. That job does not send review text, reviewer identifiers, or library data. The app and this website do not send events to PostHog.

## Copies you control

You can remove records in Kavka. Turning off sync is not the same as erasing cloud data, and stopping sharing does not erase copies someone already made. JSON and CSV exports are not encrypted; they can contain prices, participant names, and thumbnails. Keep them somewhere private and remove copies you no longer need. Apple backups and your chosen storage provider have their own settings.

## Website and public support

GitHub Pages hosts this site. [GitHub says it logs and stores visitors’ IP addresses for security](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection). This site has no tracking scripts or forms. See the [GitHub Privacy Statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement).

GitHub Issues is a public support channel. Other people can read your posts and see your GitHub profile information. Do not post personal details, contracts, receipts, backups, logs, or unredacted screenshots.

For private support or a privacy question, email [me@justsomebody.dev](mailto:me@justsomebody.dev). We use what you send to respond and investigate the issue. Please include only the details needed to explain your request. See [Support](./support.html) for what to include.
