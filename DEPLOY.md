# Put Malath online (for client in another country)

After deploy you will have **two public links** to send your client:

| Site | URL |
|------|-----|
| **Customer shop** | `https://YOUR-SITE-NAME.onrender.com` |
| **Admin** (categories & photos) | `https://YOUR-SITE-NAME.onrender.com/admin/login` |

Replace `YOUR-SITE-NAME` with the name Render gives you (e.g. `malath-shop`).

---

## Step 1 — GitHub account

1. Go to [github.com](https://github.com) and create a free account (if you don’t have one).
2. Click **New repository**.
3. Name it `malath-shop` → **Create repository** (leave it empty).

---

## Step 2 — Upload your project to GitHub

Open **PowerShell** on your PC and run:

```powershell
cd c:\Users\admin\Desktop\malath
git init
git add .
git commit -m "Malath shop ready for online deploy"
git branch -M main
git remote add origin https://github.com/YOUR-GITHUB-USERNAME/malath-shop.git
git push -u origin main
```

Replace `YOUR-GITHUB-USERNAME` with your GitHub username.  
(GitHub may ask you to log in in the browser.)

---

## Step 3 — Deploy on Render (free hosting)

1. Go to [render.com](https://render.com) → **Get Started** (free account).
2. Click **New +** → **Blueprint**.
3. Connect your **GitHub** account and select the `malath-shop` repo.
4. Render reads `render.yaml` automatically.
5. When asked for **ADMIN_PASSWORD**, choose a strong password (not `1234`) — this is what your client will use.
6. Click **Apply** and wait 5–10 minutes for the first deploy.

When it says **Live**, click the URL at the top.

---

## Step 4 — Links to send your client

Example (your URL may differ):

```
Customer shop:
https://malath-shop.onrender.com

Admin (add categories & photos):
https://malath-shop.onrender.com/admin/login

Username: dodo
Password: (the ADMIN_PASSWORD you set in Step 3)
```

---

## Notes

- **Free Render plan:** the site may sleep after ~15 minutes with no visitors. The first visit can take 30–60 seconds to wake up.
- **Photos & products** are stored in a cloud database — they stay even if you restart the server.
- **Uploaded image files** stay on the server until the next code redeploy. Avoid redeploying often once the client has uploaded photos.
- **Change admin password:** Render dashboard → your service → **Environment** → edit `ADMIN_PASSWORD` → **Save** (service restarts).

---

## Local testing (your PC)

Still works as before:

- Shop: http://localhost:5050  
- Admin: http://localhost:5050/admin/login (`dodo` / `1234`)

Run: double-click `run.bat` or:

```powershell
cd c:\Users\admin\Desktop\malath
python app.py
```

---

## Need help?

If deploy fails, check **Logs** in the Render dashboard and share the error message.
