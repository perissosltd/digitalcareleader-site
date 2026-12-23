# Digital Care Leader website

The site served at digitalcareleader.com.

- `site/` is the finished website. Netlify publishes this folder as it is, with no build step.
- `src/` holds the words and layout for each page.
- `assets/` holds the logo, fonts and share image.

## Making a change

1. Edit the page in `src/`.
2. Run `python3 build.py` (needs Python and Pillow). It rebuilds `site/` and flags commas before joining words, em dashes and prices.
3. Commit `src/` and `site/` together.

`build.py` also makes `preview/`, which is a private preview that links to the test version of the plan tool. It isn't committed.

## Site rules

- One call to action: "Get my free plan".
- No prices, no names or experience and no book a call button.
- No company details in the footer. They're in the terms, which the law requires somewhere on the site.
- Google Analytics only loads after someone accepts cookies.
