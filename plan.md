# 🚀 App Roadmap  
## YouTube / Instagram Video Downloader & Share App  
**Tech Stack: React Native (Expo) + FastAPI**

---

## 🔷 PHASE 0 – CLARITY (Before Coding)

### 1. Define MVP (Must-Have Only)

#### Version 1 (MVP)
- Paste video link (YouTube / Instagram)
- Download video
- Save video to device gallery
- Share video to:
  - WhatsApp Chat
  - WhatsApp Status
  - Instagram Story
- Android only

#### ❌ Skip for Now
- Login system
- Download history
- Cloud storage
- iOS support

---

## 🔷 PHASE 1 – HIGH-LEVEL ARCHITECTURE

### 🧠 Overall Flow

```txt
Mobile App (Expo)
   |
   |  POST /api/download
   v
FastAPI Backend
   |
   | yt-dlp fetches video
   v
Temporary Video File
   |
   | stream / return URL
   v
Mobile App
   |
Save → Share → Done
