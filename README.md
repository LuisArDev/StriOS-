# 🎬 Stremio Legacy Web Client (iOS 9 & Modern iOS/iPadOS)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![iOS 9+](https://img.shields.io/badge/iOS-9.0%2B-000000?style=for-the-badge&logo=apple&logoColor=white)
![License](https://img.shields.io/badge/Non--Profit-Community%20Project-blue?style=for-the-badge)

A lightweight, AI-assisted HTML & Python web client designed to bring **Stremio** back to life on legacy devices running **iOS 9** (where the official app is no longer supported), while remaining fully compatible with modern iPhones and iPads.

> **⚠️ Disclaimer:** This project is **100% non-profit** and was built purely for educational and personal use. I receive zero financial gain from this tool. All credit goes to the incredible **Stremio community** and **addon developers** who make movies and TV shows accessible to everyone. Please continue supporting their work!

---

## ✨ Features

* 🔄 **Automatic Account & Addon Sync:** Log in with your Stremio account to automatically fetch your installed stream and subtitle addons.
* 📱 **Native iOS Player:** Plays movies and series directly inside the built-in iPhone and iPad video player (compatible with iOS 9 and newer).
* 🔍 **Catalog & Search:** Browse featured rows on Home or search for movies and TV series.
* ▶️ **Continue Watching & My List:** Resume playback right where you left off with progress tracking, and save titles to your personal list.
* 💬 **Subtitle Customization:** Customize subtitle styling and appearance directly in the interface.

---

## 🧩 Tested Addons

Confirmed working with:
* **FenixFlix**
* **FrostStream**
* **External Subtitle Addons**

*(Other HTTP-compatible Stremio addons synced to your account may also work automatically.)*

---

## 🛠️ Requirements

To bypass legacy SSL/browser limitations on older iOS versions and route streams properly, **a host machine (PC, Mac, or Linux) running Python must stay powered on** on the same Wi-Fi network while you watch.

* **Python 3** installed on your PC.
* An iPhone or iPad (tested on **iOS 9.3.5** and modern iOS/iPadOS).
* A Stremio account with your preferred addons already installed.

---

## 🚀 Setup & Installation

### 1. Prepare the Host PC
1. Download `server.py` and `stremio-ipad.html` from this repository and place both files in the **same folder**.
2. Open your terminal/command prompt inside that folder and start the local server:
   ```bash
   python server.py
   
   2. Open on iPad / iPhone
1. Connect your iPad or iPhone to the same Wi-Fi network as your PC.
2. Open Safari and type the exact address shown in the terminal, with nothing after the port number (e.g., http://192.168.0.10:8000).
3. If you opened an older version before, close the Safari tab completely and open a new one so it doesn't load a cached version.
4. (Optional) Tap Share -> Add to Home Screen in Safari to use it like a full-screen app.
## 📖 How to Use (Step-by-Step)
1. Home (Início): Opens with a large featured banner at the top and rows of posters below.
2. Search (Busca): Tap Busca, type a movie or show name, and tap Buscar. Two rows will appear: Filmes (Movies) and Séries (Series).
3. Connect Account (Ajustes): Go to Ajustes, enter your Stremio email and password, and tap Entrar. You should see "Pronto: X addon(s) de stream encontrados". (If it shows 0, make sure FrostStream or another compatible stream addon is installed on your Stremio account).
4. Video Options (Opções para assistir): Open a movie. Below the synopsis, the "Opções para assistir" section will display available streams (such as FrostStream links). (If it shows "Nenhum stream encontrado", try testing with another popular title).
5. Playback: Tap one of the stream options. The native iOS player will open and start the video (loading may take a few seconds).
6. Series: Open a TV series, choose a season, tap an episode, and select one of the available stream options.
7. Continue Watching (Continuar assistindo): Watch a title for about 2 minutes, close the player, and return to Início — the title will appear in the "Continuar assistindo" row with a progress bar.
8. My List (Minha lista): Open any title, tap + Minha lista, and check the Lista tab to see your saved titles.
9. Subtitles: Customize subtitle styling directly through the subtitle customization options while watching.
