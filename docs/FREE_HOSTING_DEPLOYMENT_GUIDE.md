# Zero-Cost Production Hosting & Deployment Guide

> **Project**: Hybrid Neuro-Symbolic Admission Decision Support System (DSS)  
> **Target Budget**: $0.00 / month (100% Free Forever Tiers)  
> **Stack**: Next.js 16 (React 19) Frontend + FastAPI (Python 3.10) Backend + SQLite / Neon PostgreSQL  

---

## Architecture Overview

```
┌─────────────────────────────────┐           ┌──────────────────────────────────┐
│   Vercel (Hobby Tier: $0/mo)    │           │    Render.com (Free Web Service) │
│   Next.js 16 Frontend (React 19)│  HTTPS    │    FastAPI + Uvicorn Backend     │
│   - Global Edge CDN             ├──────────►│    - Port $PORT, 512 MB RAM      │
│   - Free SSL & Custom Domains   │  REST API │    - Automatic Zero-Cold Startup │
│   - Automatic Git Deploys       │           │    - 8,492 FOL Constraints       │
└─────────────────────────────────┘           └────────────────┬─────────────────┘
                                                               │
                                                               ▼
                                              ┌──────────────────────────────────┐
                                              │   Embedded SQLite / Neon Cloud   │
                                              │   - SQLite in Container ($0/mo)  │
                                              │   - OR Neon Serverless Postgres  │
                                              │     (0.5 GB Free Forever)        │
                                              └──────────────────────────────────┘
```

---

## 1. Hosting the Backend (Option A: Render — Recommended)

Render provides a 100% free web service tier with automated GitHub deploys and free HTTPS.

### Step 1.1: Push Your Code to GitHub
Ensure your repository is pushed to GitHub:
```bash
git add .
git commit -m "feat: add production deployment configurations"
git push origin main
```

### Step 1.2: Create a Free Web Service on Render
1. Go to [render.com](https://render.com) and sign in with your GitHub account.
2. Click **New +** > **Web Service**.
3. Select your GitHub repository (`DSS_implementation`).
4. Fill in the settings:
   - **Name**: `admission-dss-api` (or your preferred name)
   - **Region**: Frankfurt (EU Central) or Oregon (US West)
   - **Branch**: `main`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn backend.app.main:app --host 0.0.0.0 --port $PORT`
   - **Instance Type**: **Free** ($0/month)
5. Under **Advanced** > **Environment Variables**, add:
   - `PYTHON_VERSION`: `3.10.8`
   - `DATABASE_URL`: `sqlite:///./admission_dss.db`
6. Click **Create Web Service**.

> **Note on Cold Starts**: Render's free tier spins down after 15 minutes of inactivity. When a student visits the site, the first request takes ~30 seconds to wake up, after which it responds at sub-second speeds.

Your backend will be live at:  
`https://admission-dss-api.onrender.com`

---

## 2. Hosting the Frontend (Vercel — 100% Free)

Vercel is built specifically for Next.js and provides zero-config deployments, automatic HTTPS, and global Edge caching.

### Step 2.1: Import Your Project into Vercel
1. Go to [vercel.com](https://vercel.com) and log in with GitHub.
2. Click **Add New...** > **Project**.
3. Select your GitHub repository (`DSS_implementation`).
4. In the **Configure Project** screen:
   - **Project Name**: `admission-dss`
   - **Framework Preset**: `Next.js`
   - **Root Directory**: Click **Edit** and choose `frontend`
5. In **Environment Variables**, add:
   - **Key**: `NEXT_PUBLIC_API_URL`
   - **Value**: `https://admission-dss-api.onrender.com/api/v1` *(replace with your Render backend URL)*
6. Click **Deploy**.

Your frontend will be live in under 60 seconds at:  
`https://admission-dss.vercel.app`

---

## 3. Alternative Backend Host: Koyeb (100% Free, No Cold Sleeps)

If you prefer an instance that does not sleep as aggressively as Render:
1. Go to [koyeb.com](https://koyeb.com) and sign in.
2. Click **Create App** > **GitHub**.
3. Select repository and choose **Dockerfile** (the repository includes a ready `Dockerfile`).
4. Select **Free** instance (Nano/Micro: 512 MB RAM, 2 vCPUs).
5. Deploy. You will receive a URL like `https://admission-dss-yourname.koyeb.app`.

---

## 4. (Optional) External PostgreSQL Database on Neon.tech ($0/mo)

If you prefer a persistent managed cloud database rather than the bundled SQLite:
1. Go to [neon.tech](https://neon.tech) and sign up for the **Free Tier** (0.5 GB storage, serverless compute, forever free).
2. Create a database named `admission_dss`.
3. Copy the Postgres connection string:
   `postgresql://username:password@ep-xyz.neon.tech/admission_dss?sslmode=require`
4. In your Render / Koyeb environment variables:
   - Change `DATABASE_URL` to your Neon connection string.
5. On the first startup, the backend will detect the fresh database and automatically seed all 233 universities, 2,123 programme offerings, and 8,492 First-Order Logic constraints!

---

## 5. Verification Checklist

- [ ] Backend health check responds: `GET https://your-backend.onrender.com/api/v1/health` returns `{"status": "ok"}`
- [ ] API documentation is accessible: `https://your-backend.onrender.com/api/v1/docs`
- [ ] Frontend loads smoothly: `https://your-frontend.vercel.app`
- [ ] Step 1 University dropdown populates with all 233 universities
- [ ] Eligibility evaluation runs and returns deterministic verdict in < 100ms

