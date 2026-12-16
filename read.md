# 🌍 KQ Finest — East African & International Travel Portal

**KQ Finest** is a high-fidelity, interactive Django MVP prototype for a premium travel and tour agency. It models an East African and outbound travel booking portal tailored for both **Kenyan Residents (KES pricing)** and **International Travelers (USD pricing)**. 

The platform incorporates localized fintech concepts including a **Travel Wallet (M-Pesa Paybill integration)**, **Installment Plans (Lipa Pole Pole)**, and **Gift Vouchers**.

![Python](https://img.shields.io/badge/Python-3.11+-blue?logo=python)
![Django](https://img.shields.io/badge/Django-5.x-green?logo=django)
![Tailwind](https://img.shields.io/badge/Tailwind-CSS-38B2AC?logo=tailwind-css)
![Alpine.js](https://img.shields.io/badge/Alpine.js-3.x-8D9097)

---

## ✨ Key Features

- 🌐 **Dual Currency & Residency Toggle:** Instantly switch between 🇰🇪 Kenyan Resident (KES) and 🌍 Non-Resident (USD) pricing across the entire platform via Alpine.js.
- 💳 **Travel Wallet Simulator:** Interactive M-Pesa Paybill top-up simulation with progress tracking toward a savings goal.
- 🎁 **Gift Voucher Generator:** Live-preview modal to create and customize digital travel vouchers.
- 💸 **Lipa Pole Pole Calculator:** Interactive booking modal that calculates 30% deposits and monthly installment breakdowns.
- 🎨 **African Savannah Design System:** Strict adherence to a warm, earthy palette (Savannah Sand, Acacia Espresso, Acacia Green, Golden Hour Ochre).
- 🌱 **Zero-Broken-Images:** All photography uses verified Unsplash URLs with CSS aspect-ratio containers and `onerror` fallback handlers.
- 🗄️ **Rich Seed Data:** Custom management command to instantly populate the database with 12 tours, 8 hotels, 6 destinations, and 3 blog posts.

---

## 🛠️ Tech Stack

- **Backend:** Python 3.11+ & Django 5.x
- **Database:** SQLite3 (Pre-configured for instant local startup)
- **Frontend:** Django HTML Templates
- **Styling:** Tailwind CSS (via CDN for zero-build-step portability)
- **Interactivity:** Alpine.js (via CDN)
- **Icons:** Lucide Icons (via CDN)
- **Typography:** Plus Jakarta Sans (Headings) & Inter (Body)

---

## 🚀 Quick Start & Installation

Follow these steps to get the project running locally in under 2 minutes.

### 1. Clone the repository and navigate into the folder
```bash
git clone <your-repo-url>
cd kq_finest