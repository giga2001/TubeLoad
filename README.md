# TubeLoad

**Video & music downloader for Android, iPhone and Windows** — YouTube, TikTok, Instagram, Facebook.
**ვიდეოსა და მუსიკის გადმომწერი Android-ისთვის, iPhone-ისა და Windows-ისთვის** — YouTube, TikTok, Instagram, Facebook.

- 🎬 Video up to 4K (MP4) · ვიდეო 4K-მდე (MP4)
- ✅ Up to 1080p always H.264 — plays correctly on every phone and in Messenger · 1080p-მდე ყოველთვის H.264, ყველა ტელეფონზე და Messenger-ში სწორად უკრავს
- 🎵 Music as MP3 320/192/128 kbps or original M4A · მუსიკა MP3-ად ან ორიგინალი M4A
- 💾 Save to phone memory, SD card, USB drive or any folder · შენახვა ტელეფონში, SD ბარათზე, USB ფლეშკაზე ან ნებისმიერ საქაღალდეში
- 📤 “Share → TubeLoad” from YouTube, TikTok, Instagram, Facebook
- 🌐 English / ქართული

Requires Android 8.0 or newer · საჭიროა Android 8.0 ან უფრო ახალი.

---

## Install with Obtainium (automatic updates) · დაყენება Obtainium-ით (ავტომატური განახლებები)

1. Install **Obtainium** from its official page: <https://github.com/ImranR98/Obtainium/releases>
   (download the APK for your phone — usually the one with `arm64-v8a` in the name).
   დააყენე **Obtainium** მისი ოფიციალური გვერდიდან (ჩვეულებრივ, ფაილი, რომლის სახელშიც `arm64-v8a` წერია).
2. Open Obtainium → **Add App** → paste this address → **Add**:
   გახსენი Obtainium → **Add App** → ჩასვი ეს მისამართი → **Add**:

   ```
   https://github.com/giga2001/TubeLoad
   ```

   Or tap / ან დააჭირე: [**Add to Obtainium**](https://apps.obtainium.imranr.dev/redirect?r=obtainium://app/%7B%22id%22%3A%22com.tubeload.app%22%2C%22url%22%3A%22https%3A%2F%2Fgithub.com%2Fgiga2001%2FTubeLoad%22%2C%22author%22%3A%22giga2001%22%2C%22name%22%3A%22TubeLoad%22%7D)
   (opens Obtainium's own redirect page · Obtainium-ის გადამისამართების გვერდი).
3. Tap **Install**. Obtainium will tell you when a new version is out.
   დააჭირე **Install**. ახალი ვერსიის გამოსვლისას Obtainium შეგატყობინებს.

## Or download the APK directly · ან APK პირდაპირ

Open [**Releases**](https://github.com/giga2001/TubeLoad/releases/latest) and download:
გახსენი [**Releases**](https://github.com/giga2001/TubeLoad/releases/latest) და გადმოწერე:

| File · ფაილი | For · რისთვის |
|---|---|
| `TubeLoad-…-arm64-v8a.apk` | almost all phones · თითქმის ყველა ტელეფონი |
| `TubeLoad-…-armeabi-v7a.apk` | very old phones · ძალიან ძველი ტელეფონები |
| `TubeLoad-…-x86_64.apk` | PC emulators, Chromebooks · კომპიუტერის ემულატორი |

Android will ask to allow installing from this source — allow it once.
Android ნებართვას მოგთხოვს „უცნობი წყაროდან დაყენებაზე“ — დართე ერთხელ.

## iPhone

Apple does not allow download apps like this in the App Store, so on iPhone TubeLoad runs inside the free **a-Shell** app — same features, same updates.
Apple ასეთ აპებს App Store-ში არ უშვებს, ამიტომ iPhone-ზე TubeLoad უფასო **a-Shell** აპში მუშაობს — იგივე ფუნქციებით და განახლებებით.

1. Install **a-Shell** from the App Store · დააყენე **a-Shell** App Store-იდან: <https://apps.apple.com/app/a-shell/id1473805438>
2. Open a-Shell, paste this line and press Enter (once, ~2 min) · გახსენი a-Shell, ჩასვი ეს ხაზი და დააჭირე Enter (ერთხელ, ~2 წთ):

   ```
   curl -fsSL https://raw.githubusercontent.com/giga2001/TubeLoad/main/ios/install.sh -o install.sh && sh install.sh
   ```

3. Copy a video link (Share → Copy link), open a-Shell, type `tubeload` and press Enter. Choose **1 = Video** or **2 = Music**, then the quality.
   დააკოპირე ვიდეოს ბმული (Share → Copy link), გახსენი a-Shell, ჩაწერე `tubeload` და დააჭირე Enter. აირჩიე **1 = ვიდეო** ან **2 = მუსიკა**, შემდეგ ხარისხი.
4. Files are in **Files → On My iPhone → a-Shell → TubeLoad → Video / Music**. After a download TubeLoad offers to open the file: use **Share → Save to Files** to move it anywhere — iCloud, another folder or a USB drive.
   ფაილები: **Files → On My iPhone → a-Shell → TubeLoad → Video / Music**. გადმოწერის შემდეგ TubeLoad ფაილის გახსნას შემოგთავაზებს: **Share → Save to Files**-ით შეინახე სადაც გინდა — iCloud, სხვა საქაღალდე ან USB ფლეშკა.

Georgian / ქართული: `tubeload --lang ka` · English: `tubeload --lang en`

**Optional — from the Share button · სურვილისამებრ — „გაზიარების“ ღილაკიდან:** in the Shortcuts app create a shortcut with one action, a-Shell **Execute Command**: `tubeload "` + *Shortcut Input* + `"` (run it in the a-Shell app), and turn on **Show in Share Sheet**.
Shortcuts აპში შექმენი shortcut ერთი მოქმედებით — a-Shell **Execute Command**: `tubeload "` + *Shortcut Input* + `"` (გაუშვი a-Shell აპში) — და ჩართე **Show in Share Sheet**.

YouTube on iPhone uses the [yt-dlp-ios](https://github.com/yousif-toama/yt-dlp-ios) helper (Apple's built-in JavaScript engine), installed automatically.

## Windows (PC · კომპიუტერი)

1. Open [**Releases**](https://github.com/giga2001/TubeLoad/releases/latest) and download `TubeLoad-Setup-….exe` (Windows 10/11, 64-bit).
   გახსენი [**Releases**](https://github.com/giga2001/TubeLoad/releases/latest) და გადმოწერე `TubeLoad-Setup-….exe` (Windows 10/11, 64-bit).
2. Run it. If Windows says “Windows protected your PC”, click **More info → Run anyway** (the app is free and not signed with a paid certificate). No administrator rights needed.
   გაუშვი. თუ Windows დაწერს „Windows protected your PC“, დააჭირე **More info → Run anyway** (აპი უფასოა და ფასიანი სერტიფიკატით არ არის ხელმოწერილი). ადმინისტრატორის უფლებები საჭირო არ არის.
3. Videos are saved to **Videos\TubeLoad**, music to **Music\TubeLoad** — or choose a USB drive or any folder with **Save to**.
   ვიდეოები ინახება **Videos\TubeLoad**-ში, მუსიკა **Music\TubeLoad**-ში — ან **შენახვა** ღილაკით აირჩიე USB ფლეშკა ან ნებისმიერი საქაღალდე.

For a new version, install the new `TubeLoad-Setup` over the old one · ახალი ვერსიისთვის ახალი `TubeLoad-Setup` ძველის თავზე დააყენე.

## Notes · შენიშვნები

- Instagram & Facebook: only **public** posts · მხოლოდ **საჯარო** პოსტები.
- Some TikTok posts are blocked in some countries · ზოგი TikTok პოსტი ზოგ ქვეყანაში დაბლოკილია.
- Download only content you have the right to download · გადმოწერე მხოლოდ ის, რისი უფლებაც გაქვს.
- This repository hosts the Android and Windows releases and the iPhone script · ეს რეპოზიტორია შეიცავს Android-ისა და Windows-ის ვერსიებს და iPhone-ის სკრიპტს.

Built on [yt-dlp](https://github.com/yt-dlp/yt-dlp) and [youtubedl-android](https://github.com/yausername/youtubedl-android).
