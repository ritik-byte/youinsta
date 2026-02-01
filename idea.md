# 📱 Video Saver – Download & Share App
**React Native (Expo) + FastAPI**

A mobile application that allows users to download videos from supported social media platforms and instantly share them to WhatsApp and Instagram.

---

## 🚀 Features
- Download videos using a public URL
- Save videos directly to device gallery
- Share videos instantly to:
  - WhatsApp Chat
  - WhatsApp Status
  - Instagram Story
  - Instagram DM
- Fast and lightweight Android app
- Clean UI with smooth UX

---

## 🧠 Tech Stack

### 📱 Frontend (Mobile)
- React Native
- Expo (Managed Workflow)
- TypeScript
- Axios
- expo-file-system
- expo-media-library
- expo-sharing
- react-native-share

### 🖥️ Backend (Server)
- Python 3.10+
- FastAPI
- yt-dlp
- ffmpeg
- Uvicorn

---

## 🏗️ System Architecture

```txt
User (Mobile App)
      |
      |  Video URL
      v
React Native App
      |
      |  POST /api/download
      v
FastAPI Backend
      |
      |  yt-dlp downloads video
      v
Temporary Storage (Server)
      |
      |  Public download URL
      v
Mobile App
      |
Save to Gallery → Share
