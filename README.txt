STUDS.SG website

The fundraising site for STUDS, a group of Singapore men racing for charity. Two static pages, no build step.
AI assistants: read AGENTS.md first. It has the full guide and the owner's rules.

WHAT'S HERE
  public/               Everything the site serves. Publish this folder.
    index.html          The fundraising page: HTML, CSS and JavaScript in one file.
    about.html          The About page.
    404.html            The page shown for a wrong address.
    images/             Photos, logos (sponsor logos in images/sponsors/) and studs-share-2026.jpg,
                        the preview WhatsApp and social apps show when the link is shared.
    _headers            Security and caching headers, read by Netlify.
    llms.txt            Plain facts about STUDS for AI assistants.
  netlify.toml          Netlify settings: no build step, publish the public folder as written.
  netlify/functions/instagram.mjs
                        Fetches the latest Instagram posts for the "Follow along." strip (see INSTAGRAM).
  tools/update_csp.py   Run after editing either script in index.html (see SECURITY).
  tools/check_layout.py Loads both pages at phone and desktop sizes and reports anything broken.
  tools/photo.py        Prepares a new photo for the photo walls.
  tools/share_image.py  Makes the link-preview image.
  AGENTS.md, CLAUDE.md  The guide for AI assistants (and anyone editing in depth).

PUBLISH
  Netlify project "studs-sg". Publish directory: public. No build command.
  The code is at github.com/addictweb/studs-sg. Netlify publishes its main branch, so pushing to
  main changes the live site. To let someone else edit, add them as a collaborator on GitHub.
  Without GitHub, drag the public folder onto the project's Deploys page in Netlify. That leaves out
  the Instagram function, so the strip disappears until the next deploy from GitHub.
  The address is https://studs.sg (www.studs.sg and studs-sg.netlify.app reach the same site).

EVERYDAY EDITS
  Season 2 total   Final: US$137,186, closed on 27 December 2026. Change it only if the owner asks
                   (see AGENTS.md for the four places it appears).
  Copy             Plain text inside each <section> of index.html and about.html.
  Photos           Real photos only, never AI images. Nobody may be cropped out: each photo's frame
                   has the same shape as the file. tools/photo.py prepares a new photo in all four
                   sizes and formats and prints the markup; the steps are in AGENTS.md.
  Fundraiser link  Find and replace the GoFundMe address in index.html (links, the share box, the
                   studs-config block and the structured data), about.html and llms.txt.
  Sponsors         Footer of both pages; logos in public/images/sponsors/.

INSTAGRAM
  The strip above the footer shows the latest posts from @studs_hq. Behold (behold.so, free plan)
  turns the account into a feed; netlify/functions/instagram.mjs fetches it once an hour and the page
  shows the posts. The feed address goes in FEED at the top of that file. With no address the strip
  stays hidden. Full steps in AGENTS.md.

CHECKS
  tools/check_layout.py looks for layout problems; tools/check_blank.py makes sure no screen
  is more than half empty as the page scrolls. Both must end with "All clear."

SECURITY
  The page loads no trackers, ads, cookies or third-party scripts. The only outside files are the
  Instagram pictures, which come from Behold's image server (behold.pictures).
  public/_headers holds a strict Content Security Policy that allows only the page's two inline
  scripts, by hash. After editing either script, run:  python3 tools/update_csp.py
  Without that, browsers block the script and the page stops moving and loses its Share button.
  The WhatsApp number behind the About page's sponsorship button is public; anyone can see it.

CHECKING
  python3 tools/check_layout.py   (needs: pip install playwright; python3 -m playwright install)
  It must end with "All clear". Then look at both pages on a phone.
