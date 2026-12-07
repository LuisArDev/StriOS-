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