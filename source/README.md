# How ParaQ Times is made

- `build_issue1.py OUTPUT.html` builds issue 1 as one self-contained page (needs Pillow and numpy).
- `engine.js` is the page-turning and games code, `pageflip.html` the StPageFlip library (MIT licence inside).
- `img/` holds the logo and the photos. The photos are AI-generated with Canva.
- `test_issue1.js` checks pages, swipes and games with Playwright:
  `URL_=file:///full/path/index.html OUT=/tmp node test_issue1.js pages 1 40` (also `swipe`, `inter`, `wide`).

For a new issue, copy the build file, change the content and the storage key `paraq1`, and keep the page count even.

## Addresses

- `/` always shows the newest issue.
- When a new issue goes online, the previous one moves to `/issue-N/`.

No surnames, dates of birth or student photos belong in this repository. It is public.
