# Deploy Malath — simple guide (no Git needed)

Follow these steps **in order**. Takes about 15 minutes.

---

## STEP 1 — GitHub (upload your project)

1. Open: **https://github.com/signup** — create a free account.
2. Open: **https://github.com/new**
3. Repository name: **malath-shop**
4. Choose **Public** → click **Create repository**
5. On the new page, click **uploading an existing file**
6. Drag this zip from your Desktop folder, OR browse to:
   **`C:\Users\admin\Desktop\malath-for-github.zip`**
   - Easier: open folder `C:\Users\admin\Desktop\malath` in File Explorer, select **all files and folders** (not the zip), drag them into GitHub.
7. Scroll down → **Commit changes**

Your code is now on GitHub.

---

## STEP 2 — Render (put site online)

1. Open: **https://dashboard.render.com/register**
2. Sign up with **GitHub** (same account as Step 1).
3. Click **New +** → **Blueprint**
4. Click **Connect account** if asked → allow Render to see GitHub.
5. Find **malath-shop** → click **Connect**
6. Render shows a list (web service + database). Find **ADMIN_PASSWORD**:
   - Click to set a password your client will use (example: `Malath2026!`)
   - **Write it down!**
7. Click **Apply**
8. Wait 5–10 minutes until status is **Live** (green).

---

## STEP 3 — Your public links

Click your site name in Render. At the top you see a URL like:

**https://malath-shop.onrender.com**

Send your client:

```
SHOP (customers):
https://malath-shop.onrender.com

ADMIN (add categories & photos):
https://malath-shop.onrender.com/admin/login

Username: dodo
Password: (the ADMIN_PASSWORD you set in Step 2)
```

---

## Tips

- First visit after sleep may take **30–60 seconds** (free plan).
- Keep your PC off — the site runs on Render, not your computer.
- To change password later: Render → malath-shop → **Environment** → **ADMIN_PASSWORD** → Save.

---

## Still on your PC (local only)

- Shop: http://localhost:5050
- Admin: http://localhost:5050/admin/login (dodo / 1234)

Run `run.bat` in the malath folder to start locally.
