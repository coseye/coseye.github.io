# Abhay Sharma — Portfolio & STEM Lab (v0.2)

Built with **Astro 5 + MDX + Tailwind CSS v4** and styled with a **Zune HD / Windows Phone 7 Metro UI** (Horizontal Panorama Hub, single unified accent color + dark/light theme switcher, lowercase Pivot navigation, and a Windows Phone bottom App Bar that parallaxes away on scroll), ready for **GitHub Pages**.

---

## Local Development

```bash
npm install
npm run dev       # Start local dev server (http://localhost:4321)
npm run check     # Run Astro & TypeScript diagnostics
npm run build     # Build static output into ./dist
npm run preview   # Preview production build locally
```

---

## Adding Projects & Blog Posts

All content lives in `src/content/` as standard `.mdx` files (supporting Markdown, LaTeX math via `$...$` / `$$...$$`, syntax-highlighted code blocks, and future interactive components):

- **Add a project:** Create a new `.mdx` file in `src/content/projects/`.
  - Required frontmatter: `title`, `shortTitle`, `summary`, `date`, `domain` (`ai-vision` | `hardware-embedded` | `physics-simulation` | `medical-ai` | `systems`), `domainLabel`, `status`, `accent`, `tags`.
- **Add a blog post / lab note:** Create a new `.mdx` file in `src/content/writing/`.
  - Required frontmatter: `title`, `shortTitle`, `summary`, `date`, `category` (`deep-dive` | `engineering-note` | `exploration`), `categoryLabel`, `accent`, `tags`, `readingTime`.

---

## Customizing Visual Design & Profile Links

- **Unified Single-Accent System:** The site uses a stark monochrome canvas paired with one active Metro accent color (`--metro-accent`). Visitors can switch between **Dark / Light** and **Cyan, Cobalt, Teal, Emerald, or Amber** directly from the bottom `•••` App Bar drawer.
- **Restyle the Metro theme anytime:** Edit `src/styles/tokens.css` (surfaces, accent palette, type ramp, tile gap, motion curves) without touching any `.mdx` content.
- **Update personal links & CV details:** Edit `src/data/profile.ts` to add your `github`, `linkedin`, or `resumeUrl` links.

---

## Deploying to GitHub Pages

A GitHub Actions workflow is already configured in `.github/workflows/deploy.yml`.

1. **Configure `astro.config.mjs`:**
   - If deploying to `https://<username>.github.io`, keep `base: '/'` and set `site: 'https://<username>.github.io'`.
   - If deploying to a project repository (`https://<username>.github.io/<repo-name>`), set `site: 'https://<username>.github.io'` and `base: '/<repo-name>'`.
2. **Push to GitHub** on the `main` branch.
3. **Enable Pages:** In your GitHub repo go to **Settings → Pages → Build and deployment → Source** and select **GitHub Actions**.
