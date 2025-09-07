# 🌍 Ubuntu Image Fetcher  

A mindful Python tool that respectfully connects to the global web community to fetch and organize shared images — honoring creators, avoiding harm, and enriching your local collection.

Built with ❤️ to practice **Community, Respect, Sharing, and Practicality** — the core values of Ubuntu.

---

## 🎯 Purpose

In the spirit of Ubuntu — recognizing our shared humanity and interdependence — this tool:

- **Connects** you to the creative work of others across the web.
- **Respects** servers and content by validating responses and handling errors gracefully.
- **Shares** by organizing images for later appreciation or use.
- **Protects** you by checking content types and avoiding duplicates.

---

## 🚀 Features

✅ Fetches images from URLs using the `requests` library  
✅ Creates `Fetched_Images/` directory automatically  
✅ Extracts or generates meaningful filenames  
✅ Validates `Content-Type` header to ensure you’re downloading an image  
✅ Prevents duplicate downloads using SHA-256 hashing  
✅ Handles network errors, timeouts, and HTTP failures gracefully  
✅ Supports multiple URLs (comma-separated)  
✅ Clean terminal output with Ubuntu-inspired messaging  

---

## 🛠️ Requirements

- Python 3.6+
- `requests` library

Install dependencies:

```bash
pip install requests
