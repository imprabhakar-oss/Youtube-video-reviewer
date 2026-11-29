# 🚀 YouTube Video Reviewer Skill (for Google Antigravity)

Free, local pre-upload auditing skill for YouTube creators. Check your **Retention, First 30s Hook, Dead Air (>1.5s), Visual Pacing, Audio Loudness, and Clipping** directly on your desktop before hitting Publish — **100% Free & Local**.

> **Created by Prabhakar Singh**
> For step-by-step video tutorials, AI creative workflows & free tools:
> 👉 **[🔴 SUBSCRIBE ON YOUTUBE — @imprabhakar](https://www.youtube.com/@imprabhakar?sub_confirmation=1)**

---

## 📦 What This Skill Checks

| Skill Folder | Best For | What It Checks |
| :--- | :--- | :--- |
| **`yt-video-reviewer`** | Standard / Face-Cam / Tutorial Videos | First 30s Hook, Dead Air (>1.5s), Visual Pacing, Audio Loudness & Clipping |

Every audit uses a **Traffic-Light Alert System**:
* **🟢 CLEAR** — Ready to publish
* **🟡 BORDERLINE** — 5-minute polish recommended
* **🔴 CRITICAL** — Major retention or audio issue; fix before uploading

---

## ⚙️ Prerequisites (One-Time Setup)

Make sure you have these 3 free tools installed on your computer:
1. **Google Antigravity** (Desktop App)
2. **Python 3** ([Download here](https://www.python.org/downloads/))
3. **FFmpeg** (for local frame & audio extraction)
   * **Windows (Command Prompt / PowerShell):**
     ```bash
     winget install Gyan.FFmpeg
     ```
   * **Mac (Terminal):**
     ```bash
     brew install ffmpeg
     ```
   *(Restart your computer or Antigravity after installing FFmpeg.)*

---

## 🚀 How to Use (3 Simple Steps)

### Step 1: Open Folder in Antigravity
Download and unzip the `yt-video-reviewer` folder, then open it inside **Google Antigravity**.

### Step 2: Drop Your Video
Copy your edited video file (`.mp4`, `.mov`, or `.mkv`) directly into this folder (e.g., `my_video.mp4`).

### Step 3: Run the Audit Prompt
Open a **New Chat** in Antigravity and paste this prompt:

> `Use the yt-video-reviewer skill to audit "my_video.mp4" and give me a retention scorecard.`

---

## 📁 Where Are My Reports Saved?
After running the audit, check the newly created `audit_output/` folder:
* `review_report.md` — Full retention scorecard & prioritized fix list
* `metrics.json` — Raw duration, silence timestamps, and audio dB stats
* `frames/` — Extracted hook & pacing frames inspected by the AI

---

## 🛠️ Troubleshooting
* **"ffmpeg is not recognized":** Run `winget install Gyan.FFmpeg` (Windows) and restart Antigravity so it picks up the system PATH.
* **Old format showing up:** Always start a **New Chat** in Antigravity when auditing a new video.

---

### ⭐ Support the Project
If this tool saved your video from a retention drop or audio issue, **Star this repo** and subscribe to the channel:
👉 **[https://www.youtube.com/@imprabhakar](https://www.youtube.com/@imprabhakar?sub_confirmation=1)**