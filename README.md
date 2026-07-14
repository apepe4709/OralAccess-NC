# OralAccess NC — Dental Public Health Advocacy

A clean, multi-page Streamlit website for a student dental public health project on
preventable dental-related emergency room visits in North Carolina's Triad
(Greensboro, High Point, Winston-Salem).

Built with Python + Streamlit — no React, no backend, no database. Everything is in
one file (`oralaccess_nc_app.py`) plus the team photos.

## Pages (top navigation bar, no sidebar)

- **Home** — hero headline, "The Problem", and links to the other pages
- **Data** — real project findings: headline stats, a national payer bar chart
  (2022 NHAMCS), the machine-learning model comparison + logistic-regression factor
  multipliers, the local Triad survey results (N = 88), the "regular dental home"
  divide, access-barrier vs. ER use, an interactive NC map, and data sources
- **Reach Out** — generates an advocacy email to a senator or local official and
  opens it in Outlook / your default mail app (contact-form links for officials
  with no public email)
- **Our Team** — the four project members with photos

## Run it locally

```bash
pip install -r requirements.txt
streamlit run oralaccess_nc_app.py
```

Then open http://localhost:8501. Press `Ctrl+C` in the terminal to stop.

> Run it from **this folder** so the app can find the team photos
> (`antonio.jpg`, `aihab.jpg`, `mikhail.png`, `shaheen.jpg`).

## Deploy to Streamlit Community Cloud

1. Push this folder to a **GitHub repository** (see "Put it on GitHub" below).
2. Go to <https://share.streamlit.io> and sign in with GitHub.
3. Click **Create app** / **Deploy an app**.
4. Choose your repository and branch (`main`), and set the **main file path** to:

   ```
   oralaccess_nc_app.py
   ```

5. Click **Deploy**. Streamlit installs `requirements.txt` and starts the app.

The team photos are committed in this repo, so they load automatically once deployed.

## Put it on GitHub

From this folder (a git repo is already initialized):

```bash
# create an empty repo on github.com first, then:
git remote add origin https://github.com/<your-username>/oralaccess-nc.git
git branch -M main
git push -u origin main
```

Or use the GitHub CLI: `gh repo create oralaccess-nc --public --source . --push`

## Project structure

```
oralaccess_nc_app.py   # the whole website (one file, commented)
requirements.txt       # Python dependencies (streamlit)
README.md              # this file
.gitignore
antonio.jpg  aihab.jpg  mikhail.png  shaheen.jpg   # team photos
```

## Editing content

- **Team members** — edit the `TEAM` list near the top of `oralaccess_nc_app.py`
  (name, role, bio, photo filename). Photos load from this folder; a member with no
  photo shows their initials.
- **Officials to contact** — edit the `OFFICIALS` list. U.S. senators have no public
  email (web form only); NC state legislators use `@ncleg.gov` — look yours up at
  <https://www.ncleg.gov/findyourlegislators>.

## Data sources

- National Hospital Ambulatory Medical Care Survey (NHAMCS) 2022 Emergency
  Department public-use file, CDC/NCHS.
- Local Oral Health Access Survey, 2026 (N = 88 — an illustrative community sample,
  not statistically representative).
