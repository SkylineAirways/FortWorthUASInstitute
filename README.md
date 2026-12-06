# Fort Worth UAS Institute — Website

Plain static site (HTML + CSS, no build step). Hosted free on GitHub Pages.

```
index.html      home page
404.html        "Off course" page
styles.css      all styling (brand colors at the top)
assets/         mark.svg (logo), lockup-horizontal.svg, hero-skyline.svg, favicon.svg, concepts/ (alternates)
.nojekyll       tells GitHub Pages to serve files as-is
```

## Edit checklist (things only you can fill in)
- [ ] `index.html` → "Jonathan [Last name]"
- [ ] Instructor photo: save as `assets/instructor.jpg`, then replace the `<div class="photo">…</div>` with `<img src="assets/instructor.jpg" alt="Jonathan, FWUI instructor">`
- [ ] Email address in the footer (`hello@example.com`)
- [ ] Email signup form: create a free list (Buttondown, MailerLite, or Kit), then paste its form URL into the `<form action="…">` and remove the `onsubmit` alert
- [ ] Decide whether to name your employer in the bio (currently "drone delivery operations")

## Publish on GitHub Pages (about 10 minutes)
1. Create a free GitHub account if needed. Create a **public** repository, e.g. `fwui-website`.
   *GitHub Pages on a free account requires a public repo. Private repos need GitHub Pro.*
2. Upload everything in this `website` folder to the repo root, including `.nojekyll`.
   *Use "Add file → Upload files", or GitHub Desktop.*
3. Repo **Settings → Pages** → Source: *Deploy from a branch* → Branch: `main`, folder `/ (root)` → Save.
4. After a minute the site is live at `https://<your-username>.github.io/fwui-website/`.

## Connect your domain
1. Buy the domain at an at-cost or low-cost registrar (Cloudflare Registrar, Porkbun, or Namecheap). No Squarespace needed.
2. Repo **Settings → Pages → Custom domain**: enter `fortworthuas.org` (or whichever you got) and save. GitHub adds a `CNAME` file to the repo.
3. At your registrar's DNS settings, add:

| Type | Host | Value |
|---|---|---|
| A | @ | 185.199.108.153 |
| A | @ | 185.199.109.153 |
| A | @ | 185.199.110.153 |
| A | @ | 185.199.111.153 |
| CNAME | www | `<your-username>.github.io` |

   **On Cloudflare:** set these records to **DNS only** (grey cloud), not Proxied, so GitHub can issue the HTTPS certificate. You can switch to Proxied later with SSL mode "Full".
4. Wait for DNS (minutes to a few hours), then tick **Enforce HTTPS** in Settings → Pages.
5. Recommended: in your GitHub **account Settings → Pages**, verify the domain. That prevents anyone else's repo from claiming it.

## Business email on your domain (optional, free options)
- **Cloudflare Email Routing**: forwards hello@yourdomain to your Gmail for free, if the domain's DNS is on Cloudflare.
- **Zoho Mail**: has a free tier for a real mailbox.

## Ongoing cost
Domain only, roughly $10–20 per year. Hosting and HTTPS are free.
