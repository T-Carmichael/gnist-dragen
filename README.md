# Gnist Dragen

Dansk lærings-app for børn (sprog, matematik, følelser, farver) med en indtalt
dansk intro-video, pakket som en rigtig Android/iOS-app via
[Capacitor](https://capacitorjs.com/).

## Struktur

- `www/index.html` – intro-skærm der afspiller den indtalte video
  (`www/assets/gnist-dragen-intro-dansk.mp4`), og derefter går videre til appen
- `www/app.html` – selve Gnist Dragen-appen
- `android/` – natívt Android-projekt (Gradle)
- `ios/` – nativt iOS-projekt (Xcode)

## Byg appen lokalt

Dette repo kan **ikke** bygges færdigt i en cloud-sandbox, fordi de nødvendige
byggeservere (`dl.google.com` for Android, samt Xcode for iOS) kræver adgang
du kun har på din egen computer.

### Android (kræver Android Studio)

1. Installer [Android Studio](https://developer.android.com/studio)
2. Klon dette repo, og kør:
   ```bash
   npm install
   npx cap sync android
   ```
3. Åbn mappen `android/` i Android Studio
4. Tryk "Run" (▶) for at bygge og installere appen på en emulator eller din
   telefon (forbundet via USB med udvikler-tilstand slået til)

Vil du bare have en installerbar `.apk`-fil, kan du i stedet vælge
**Build → Build Bundle(s) / APK(s) → Build APK(s)** i Android Studio.

### iOS (kræver en Mac med Xcode)

1. Installer [Xcode](https://apps.apple.com/app/xcode/id497799835) fra Mac App Store
2. Klon dette repo, og kør:
   ```bash
   npm install
   npx cap sync ios
   ```
3. Åbn `ios/App/App.xcworkspace` i Xcode
4. Tryk "Run" (▶) for at bygge og installere på simulator eller din iPhone

## Ændre intro-videoen eller appen

- Skift videoen: erstat `www/assets/gnist-dragen-intro-dansk.mp4` med en ny fil
  (samme filnavn), eller ret stien i `www/index.html`
- Ret selve appen: rediger `www/app.html`
- Husk at køre `npx cap sync` efter ændringer i `www/`, så native-projekterne
  får de nye filer med
