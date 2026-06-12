# Awwwards Technology Category List

Full list at: `/Users/max/Documents/Code/Minimal Gallery Parser/awwards-tech-lists/technologies-list-awwards.txt`

103 categories total. ~70 are tech-only (filter out design tools, generic standards, infrastructure).

## Tech-Only Filtering

The `tech_only` set in `scrape_awwards_categories.py` defines which categories are kept. Key groups:
- **Frontend frameworks:** react, vue-js, svelte, angularjs, next-js, nuxt-js, gatsby, astro
- **Animation/3D:** three-js, d3, p5js, pixijs, matterjs, curtains, gsap, anime-js, motion, lottie, webgl, glsl
- **CSS/Tooling:** tailwind, bootstrap, sass, webpack, vite, font-awesome
- **Backend/Platform:** node-js, express, laravel, php, ruby, python, go, wordpress, shopify, webflow, framer
- **Infra/Hosting:** docker, vercel, netlify, firebase, lambda

## Pagination

Each category: `https://www.awwwards.com/websites/<tech>/?page=N`. Scrape until page returns zero new sites.

## Already-Have (do not re-scrape)
gsap (4,134), anime-js (78), elementor (226), motion (161), rellax-js (17), three-js (127), tween-js (195)

## Per-Category Format
```json
{"tech": "react", "source": "https://www.awwwards.com/websites/react/", "total": 42, "urls": ["https://site1.com"]}
```
