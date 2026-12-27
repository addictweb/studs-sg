# STUDS.SG: guide for AI assistants

Read this before changing anything. It explains how the site is built, the owner's rules, and how to check and publish a change. People can use it too; README.txt is the short version.

## The site in one paragraph

STUDS (Support Through United Dad Strength) is a group of Singapore men who race triathlons and other endurance events to raise money for charity. This is their fundraising site: two static pages, `public/index.html` (the Season 2 fundraiser) and `public/about.html`. There is no framework and no build step. Each page holds its own HTML, CSS and JavaScript. It is hosted on Netlify.

## The owner's rules (follow these every time)

- Writing: British English. No em dashes. No filler, hype or tell-tale AI phrasing. Short, plain sentences that sound like a person wrote them.
- Call the group "men", not "dads": not every member is a father. The name itself stays "Support Through United Dad Strength".
- Never describe STUDS as a charity or a foundation: registration is in progress. Donations go to Friends Without A Border through GoFundMe.
- Never name a donor or say who gave what unless the owner confirms it.
- Every Donate and Share link uses exactly https://www.gofundme.com/f/studs-season-2-bigger-bolder-and-back-for-more
- Season numbers ("Season 1", "Season 2") appear only beside the money raised, in the totals section. Visitors don't care about them, so keep them out of page titles, headlines, copy, photo descriptions and share text.
- Photos: real photos only. Never use AI-generated or AI-edited images (one was removed for being AI). People must be whole and central: never crop anyone out of a photo. Show children only in group shots the owner has chosen (the Phuket family finish photo).
- Try not to show the same person prominently in more than one photo. Group shots are fine.
- Design: navy `#0C1A33`, off-white `#F3F5F6` and green `#7DC242` as the accent, with mist `#A9B4C6` and slate `#4A5568` for quieter text. One typeface, Archivo, self-hosted. Strict grid, very large headlines, plenty of space. No drop shadows or frames on photos, no gradients, no stock images. The one gradient allowed is the fade under the top photo on phones, which the owner chose.
- Sponsors in the footer: only Boomarang Bistro & Bar, Cupcke and Tsunami, as white logos. Don't add or remove sponsors without the owner.
- Ask before adding anything that shows the owner's WhatsApp number. The "Join us" buttons were removed to keep it from being spammed. Only the About page's sponsorship button uses it now.
- Never let most of the screen go empty as the page scrolls. The owner has turned down a navy screen with the heading stuck at the bottom. `tools/check_blank.py` fails any screen where one flat band of colour takes up more than half of it.
- Ask the owner before publishing. The live site is shared publicly.

## Files

```
AGENTS.md              this guide (CLAUDE.md points here)
README.txt             the short guide for people
netlify.toml           Netlify settings: publish the public folder exactly as written
netlify/functions/instagram.mjs
                       serves /instagram.json, the latest Instagram posts for the "Follow along." strip (see below)
tools/update_csp.py    refreshes the script hashes in public/_headers; run it after editing any script
tools/check_layout.py  loads both pages at phone and desktop sizes and reports layout problems
tools/check_blank.py   scrolls the main page with motion on and reports any screen that is more than half empty
tools/photo.py         prepares a new wall photo (all four files) and prints the markup to paste
tools/share_image.py   makes the link-preview image, the picture apps show when the address is shared
public/                everything the site serves
  index.html           the fundraising page: HTML, CSS and both scripts inline
  about.html           the About page: HTML and CSS, no JavaScript
  404.html             the page shown for a wrong address: HTML and CSS only, and every path in it starts with "/"
  _headers             security and caching headers, including the Content Security Policy
  images/              photos, the STUDS.SG logo files, sponsor logos (images/sponsors/), hero-phuket-* (the top photo), studs-share-2026.jpg (link preview)
  fonts/               the Archivo variable font (woff2)
  llms.txt             plain facts for AI assistants; keep it in step with the pages
  robots.txt, sitemap.xml, site.webmanifest, favicon.*, icon-*.png, apple-touch-icon.png
```

## Facts on the pages (change them everywhere at once)

- Season 1: US$114,454 raised for Caring for Cambodia.
- Season 2: US$137,186 raised for Lao Friends Hospital for Children, run by Friends Without A Border, from 170 donations on GoFundMe. The finish line was IRONMAN 70.3 Western Australia in Busselton on 6 December 2026. The owner closed the season on 27 December 2026, so this total is final and has no "In progress" label. The target was S$200,000 (about US$156,000).
- The hospital facts follow Friends Without A Border's own site: the only provider of free healthcare for children in northern Laos, more than 52,000 children seen each year, 24 neonatal beds, and US$100 for a CT scan.
- Facts appear in four places: the visible copy in index.html and about.html, the structured data (JSON-LD) in the head of index.html, llms.txt, and the share text in the `studs-config` block near the bottom of index.html.

## Common jobs

### The Season 2 total

The total is final: the owner closed the season on 27 December 2026. GoFundMe still takes donations, so its own total may creep up; change the site's figure only if the owner asks. If he does, change it in four places: the comment `SEASON 2 TOTAL` in index.html and the figure under it, the structured data near the top of index.html, the 2026 entry on the About page, and llms.txt. None of these is a script, so no hash refresh is needed.

If the owner closes the GoFundMe page itself, the Donate buttons would lead nowhere: replace them (the hero, the floating button on phones, the donate section and the About page) with a thank-you, and ask him what the Share button should share instead.

### Change the top photo or the link preview

The top photo is `hero-phuket-800` and `hero-phuket-1400`, each as JPEG and WebP, cut to 16:9. A phone held upright shows all of it, with its foot fading into the page under the headline, so a new photo needs:

- faces and bodies in the upper half. The fade darkens the lower half, and the headline covers the bottom eighth.
- heads no higher than a third of the way down. Short phones trim the sky to make room.
- the people in the middle carrying it. When it opens to the full screen, phones show only the middle.

If a new photo sits differently, change the numbers that describe it: `--fit`, the fade's height and the headline's overlap in the hero CSS of index.html (the comment above them explains each), and the matching limits in `HERO_CHECK` and `TEXT_CHECK` in tools/check_layout.py.

The link preview is made from the same photo:

```
python3 tools/share_image.py hero-phuket-1400.jpg <new-name> "<caption line 1>" "<caption line 2>"
```

Give it a new file name each time, because apps keep old previews. Then change `og:image` and `twitter:image` in both pages and the two `image` entries in the structured data of index.html, and delete the old file. Keep the caption free of anything that will go out of date.

### The Instagram strip

"Follow along.", between the donate section and the footer, shows the latest posts from @studs_hq (https://www.instagram.com/studs_hq/). It works like this:

- Behold (behold.so) reads the account and publishes its posts as a JSON feed at an address like `https://feeds.behold.so/<id>`. Its free plan gives 6 posts, refreshed once a day, and 1,200 requests a month. Behold only connects professional Instagram accounts (Creator or Business), which is a free switch in Instagram's settings.
- `netlify/functions/instagram.mjs` fetches that feed and serves a slimmed copy at `/instagram.json`. Netlify keeps each answer for an hour, so Behold sees about one request an hour however many people visit. The function passes on only links to instagram.com and pictures on Behold's image server, `behold.pictures`, which is also the only outside address the Content Security Policy in `_headers` allows for images.
- The script in index.html (the "Instagram" part) loads `/instagram.json` after the page has loaded and builds the strip. The section stays hidden when there are no posts: no feed address, Behold down, or the month's requests used up. With JavaScript off it stays hidden too; the footer links to the Instagram page either way.
- Each picture keeps its own shape at one height, so nobody is cropped. Videos carry a small play mark. Phones swipe the strip; desktops also get arrow buttons.

The feed is connected: it lives in the owner's Behold account, set up on 30 November 2026, and only he can change its settings. Anything posted to @studs_hq appears on the site within a day, so the site's photo rules apply to what goes on Instagram too.

To connect a different feed, or to point it at another account: connect the account in Behold, add a JSON feed, copy its address into `FEED` at the top of `netlify/functions/instagram.mjs`, and push. If Behold ever serves pictures from another address, update both the `PICTURE` check in the function and `img-src` in `_headers`.

A plain local server doesn't run the function, so the strip stays hidden when you check the site on your own machine. To see it, save a sample `public/instagram.json` in the shape the function returns, and delete it before you commit.

### Change some copy

Edit the text inside the right section of index.html or about.html. Keep headlines short: the big headlines are sized to fill their lines.

### Add or replace a photo

1. Get the original from the owner. Check that it is a real photo and that everyone in it is whole.
2. Pick the frame shape closest to the photo, so nobody gets cut off: portrait (3:4), upright (2:3), landscape (4:3) or wide (3:2). (A fifth shape, tall, is used only for the Laguna runner.)
3. Run `python3 tools/photo.py <original> <new-name> <shape>`, for example `python3 tools/photo.py ~/Downloads/IMG_1234.jpg training-swim landscape`. Use a name that hasn't been used before (browsers keep images for a week): `training-*` for training, `race-*` for racing. It writes four files to public/images/ (full size and 600px wide, each as JPEG and WebP), strips the EXIF data (which can hold the place it was taken), and prints the markup.
4. Paste the markup into the shortest column of the right wall, and replace the alt text with a description of who is in the photo and what is happening, without names. The markup looks like this:

   ```html
   <figure class="wall-item plx landscape"><picture><source type="image/webp" srcset="images/training-swim-600.webp 600w, images/training-swim.webp 1000w" sizes="(min-width: 1440px) 384px, (min-width: 960px) 27vw, calc(50vw - 25px)"><img src="images/training-swim.jpg" srcset="images/training-swim-600.jpg 600w, images/training-swim.jpg 1000w" sizes="(min-width: 1440px) 384px, (min-width: 960px) 27vw, calc(50vw - 25px)" width="1000" height="750" loading="lazy" decoding="async" alt="Four STUDS members swimming at Sentosa at dawn"></picture></figure>
   ```

5. The frame's shape must match the file's shape, or people get cropped. tools/check_layout.py reports any cropped photo.

### Change the sponsors

The sponsors are in the footer of both pages (`<ul class="sponsors">`). Logos are white PNGs with a transparent background in public/images/sponsors/. Each has a width class (`.logo-boomarang`, `.logo-cupcke`, `.logo-tsunami`) in the CSS of both pages, set by eye so the logos look the same size. On phones a media query shrinks the row so that three logos fit on one line: with a fourth sponsor, check the footer at 360px wide. Also update the sponsor list in the JSON-LD of index.html and in llms.txt.

### Edit a script

index.html has two inline scripts. The first is the Lenis smooth-scrolling library: leave it alone. The second runs the page. After any change to either one, even a single character, run:

```
python3 tools/update_csp.py
```

Otherwise browsers block the script on the live site, and the page loses its motion and its Share button. Edits to HTML or CSS don't need this. The JSON blocks (the structured data and `studs-config`) are not hashed.

## How the main page works

Sections in order: the hero ("Ordinary men."), the challenge (the STUDS acronym, the training wall, then "Race days." with the family photo and the race wall), the cause (the hospital), "Recovery drinks.", the season totals, "Every penny helps." (donate and share), "Follow along." (Instagram, hidden until there are posts), and the footer.

- Motion: every movement follows the scroll position and runs in one animation loop (the "Motion" part of the second script). Visitors who ask their device for reduced motion get the same page without movement. With JavaScript off, they get a plain layout. The page's background colour fades from one section to the next.
- The top of the page on phones: a phone held upright shows the whole top photo. Its lower half fades into the navy page and the headline sits over the fade, so there is no hard edge under the picture. The CSS works everything out from the size of the screen (`--fit` and `--slot`, explained in the comment above those rules). The script only keeps the fade on the photo's lower edge while the photo opens out, and thins it away so the full-screen photo is clear. Short or sideways screens keep the plain layout: no fade, and the headline under a cropped photo. Desktop has the photo beside the headline, with no fade.
- From the top photo to the STUDS acronym: the photo opens out to the full screen and fades to navy while it is pinned. The STUDS section starts at the foot of the first screen (`.motion .challenge`, a negative margin of the whole `--hero-travel`), and it stays see-through until the photo has faded, so the photo is whole behind it. The heading and the Busselton line (`.intro`) appear as the photo fades, with the letters centred on the screen, and hold still there while every letter opens into its word. Once the page has scrolled them up to that spot, they move with it as normal. While they wait, invisible, over the top photo, they take no taps (`pointer-events: none`), so the buttons under them still work.
- Big type on wide screens: the layout stops getting wider at 1440px. Big type on desktop uses `calc(var(--vu) * N)`, where `--vu` is 1vw capped at 14.4px, so it stops growing at the same point. Never size big text in plain `vw`: on wide monitors it outgrows its column and runs into the next block. That bug has happened once already.
- Photo walls (`.wall`): three `.wall-col` columns of `figure.wall-item`. The shape class on each figure sets the shape of its frame. On phones the script moves the third column's photos into the two columns shown (`arrangeWalls`). With motion on, the columns drift at different speeds and each photo opens from a slit.
- Recovery drinks: two `.social-row` groups. Each figure carries `style="--a: …"` with its photo's width divided by its height, so every desktop row fills the width with each photo whole. On phones the rows turn into a two-column mosaic.
- Photos fade from a navy tint to full colour as they scroll into view (`paintTint`).
- Photo files: every photo is served as WebP, with the JPEG as a fallback, inside `<picture>`. Wall photos also have 600px-wide copies, which phones and ordinary screens use. Once the page has loaded, the script fetches the remaining photos quietly, three at a time, so they are ready before visitors scroll to them. Keep new photos to this pattern: the page was slow on phones when it sent full-size photos.
- On phones, a floating Donate button appears once the hero has scrolled away. Share opens the phone's share menu, with Copy link as the fallback.

## Checking a change

1. Run `python3 tools/check_layout.py` (add `--all` to include Firefox and Safari's engine). It needs Playwright, and must end with "All clear." It checks the Instagram strip only if a sample `public/instagram.json` is present (see The Instagram strip).
2. Run `python3 tools/check_blank.py` after any change to sizes, spacing or motion on the main page. It must also end with "All clear."
3. Look at both pages on a real phone if you can.
4. If you changed a script, make sure tools/update_csp.py has run and the page still moves as you scroll.

## Publishing

- Netlify project: "studs-sg", site ID `c904b41a-d842-4734-82aa-f3e8372f083f`. Publish directory: `public`. No build command. Netlify packages the function in `netlify/functions` by itself on every deploy.
- The address is https://studs.sg (www.studs.sg and studs-sg.netlify.app reach the same site). Netlify provides the security certificate and sends http visitors to https. Links that must be full addresses (canonical, link previews, structured data, sitemap.xml, robots.txt and llms.txt) use `https://studs.sg/`.
- Don't make studscharity.com or studsfoundation.com the main address while the charity registration is pending.
- The code is at https://github.com/addictweb/studs-sg. The Netlify project publishes its main branch, so a push to main changes the live site: ask the owner before pushing. Work on another branch if a change isn't ready.
- Other people can edit by being added as collaborators on the GitHub repository; they never need the owner's Netlify login. On Netlify's free plan this only works while the repository stays public.
- Without GitHub: use the Netlify CLI from the repository folder, which includes the Instagram function: `netlify deploy --prod --dir public --site c904b41a-d842-4734-82aa-f3e8372f083f`. Dragging the public folder onto the project's Deploys page also works, but it leaves out the function, so the Instagram strip disappears until the next deploy from GitHub.
- Afterwards, open the live site on a phone and a desktop and check that it loads and moves as you scroll.

## Decisions already made (don't undo them without asking)

- The "Join us" WhatsApp buttons were removed.
- Sponsors were cut to Boomarang and Tsunami, and XXL Design & Construct was removed. The owner added Cupcke back on 25 November 2026.
- A beach sunrise photo turned out to be AI-generated and was removed.
- Photo frames match the photos' shapes, and the drift inside frames that cut off people at the edges was removed.
- Big type is capped at the 1440px layout width.
- The hospital section comes after the STUDS section and before Recovery drinks.
- The browser tab title is "STUDS | Ordinary men, extraordinary challenges" (the About page: "About STUDS | Ordinary men, extraordinary challenges").
- "Season 2" was taken out of the page title, the hero, the Busselton line, the photo descriptions and the About page. Season numbers now appear only on the totals.
- Photos are WebP with JPEG fallbacks, with 600px copies of the wall photos, and the rest are fetched in the background after the page loads. This cut a phone visit from about 4.2 MB of photos to under 2 MB.
- The About page says the kit suppliers donate a share of what STUDS spends with them, with no percentages or amounts. The owner found the figures crass, and wrote the wording himself.
- The owner chose two photos from Laguna Phuket 2026: the line-up on the beach, now the top photo and the link preview, and the squad wading into the surf (`race-surf`), which stays on the race wall.
- The About page says "not all of us are men": a woman raced in STUDS kit at Phuket in 2026. Everywhere else the group is still described as men.
- The link preview's caption names no upcoming race, so it does not go out of date.
- On phones the foot of the top photo fades into the page, with the headline over it. The owner wanted the hard edge under the photo gone and chose the fade on 25 November 2026, over a version with the headline cut into the photo in two hard-edged colours. He knew it is a gradient and that it darkens people's legs. Keep it to this one place. Cutting the men out to stand in front of the letters was turned down, because it would mean editing the photo with an AI tool.
- A phone held upright never crops the top photo at the sides. Before, tall phones cut off the people at each end, and small phones cut off heads and feet.
- The owner asked on 30 November 2026 for less empty scrolling between the top photo and the STUDS letters, and again on 27 December 2026, when a phone still showed a navy screen with the letters at the bottom. The heading now appears in the middle of the screen as the photo fades and holds there while it opens. The worst screen in that stretch went from 70% empty to 36%.
- The owner closed Season 2 on 27 December 2026 ("close the book"). The total is final and the "In progress" label is gone. GoFundMe still took donations, so the Donate and Share buttons stayed.
- The Instagram strip sits after the donate section, so it never comes between the totals and the ask. It uses Behold's free plan through the function, so the site needs no Instagram login or Meta developer app, and shows nothing when the feed is missing.
- The child mortality figure is Friends Without A Border's: 1 in 25 children in rural Laos die before turning five. It replaced UNICEF's 1 in 34, so the site agrees with the hospital's own site and the GoFundMe page.
