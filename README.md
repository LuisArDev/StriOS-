# 🎬 Stremio Legacy Web Client (iOS 9 & Modern iOS/iPadOS)

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![iOS 9+](https://img.shields.io/badge/iOS-9.0%2B-000000?style=for-the-badge&logo=apple&logoColor=white)
![Status](https://img.shields.io/badge/Status-Active-success?style=for-the-badge)
![License](https://img.shields.io/badge/Non--Profit-Community%20Project-blue?style=for-the-badge)

A lightweight, AI-assisted HTML web client designed to bring **Stremio** back to life on legacy devices running **iOS 9** (where the official app is no longer supported), while remaining fully compatible with modern iPhones and iPads.

> **⚠️ Disclaimer:** This project is **100% non-profit** and was built purely for educational and personal use. I receive zero financial gain from this tool. All credit goes to the incredible **Stremio community** and **addon developers** who make movies and TV shows accessible to everyone. Please continue supporting their work!

---

## ✨ Features

* 🔄 **Automatic Account & Addon Sync:** Log in with your Stremio account and automatically fetch all your installed addons.
* 📱 **Native iOS Player:** Plays streams directly inside the built-in iPhone and iPad video player (compatible with iOS 9 and newer).
* 🔍 **Catalog & Search:** Quickly search for movies and browse your content.
* ⭐ **Favorites Management:** Save titles to your Favorites list for quick access.
* 💬 **Subtitle Customization:** Adjust subtitle appearance and styling to your preference.

---

## 🧩 Tested Addons

The client has been tested and confirmed working with:
* **FenixFlix**
* **FrostStream**
* **External Subtitle Addons** (OpenSubtitles, etc.)

*(Other HTTP-compatible Stremio addons synced to your account may also work automatically.)*

---

## 🛠️ Requirements

To bypass legacy SSL/browser limitations on older iOS versions and handle stream routing, **a host machine (PC, Mac, Linux, or Raspberry Pi) must remain powered on** and running on the same network (or accessible via local IP) while you watch.

* A PC or secondary machine to host the local server/bridge.
* An iPhone or iPad (tested on **iOS 9.3.5** and modern iOS/iPadOS).
* A valid Stremio account with your preferred addons already configured.

---

## 🚀 Installation & Setup Tutorial

### 1. Clone or Download this Repository
On your host PC, download the project files or clone the repository:
```bash
git clone [https://github.com/LuisArDev/](https://github.com/LuisArDev/)[NOME-DO-SEU-REPOSITORIO].git
cd [NOME-DO-SEU-REPOSITORIO]