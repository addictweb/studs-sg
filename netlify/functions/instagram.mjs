/* The latest posts from the STUDS Instagram account (@studs_hq), for the "Follow along." strip on the main page.

   Behold (behold.so) reads the account and publishes its posts as a JSON feed. This function fetches that feed
   and passes on only what the page needs: the link to each post, its picture in up to three sizes, and a short
   description for screen readers. Netlify keeps each answer for an hour, so Behold is asked about once an hour
   however many people visit, well inside its free plan (1,200 requests a month).

   To connect the feed, or to change it, paste its address (https://feeds.behold.so/...) into FEED below.
   With no address, or while Behold is unreachable, there are no posts and the page keeps the strip hidden. */

const FEED = "https://feeds.behold.so/J9jbO1yXXTIKhG8YXimX";
const MAX_POSTS = 12;

const PICTURE = /^https:\/\/([a-z0-9-]+\.)*behold\.pictures\//i;
const POST = /^https:\/\/(www\.)?instagram\.com\//i;

export default async () => {
  if (!FEED) return answer([], "public, durable, s-maxage=300");
  try {
    const res = await fetch(FEED, { headers: { accept: "application/json" }, signal: AbortSignal.timeout(8000) });
    if (!res.ok) throw new Error("Behold answered " + res.status);
    const data = await res.json();
    const posts = (Array.isArray(data.posts) ? data.posts : []).map(slim).filter(Boolean).slice(0, MAX_POSTS);
    return answer(posts, "public, durable, s-maxage=3600, stale-while-revalidate=86400");
  } catch (err) {
    console.error("Instagram feed:", err.message);
    return new Response(JSON.stringify({ posts: [] }), {
      status: 503,
      headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
    });
  }
};

export const config = { path: "/instagram.json" };

function answer(posts, cdn) {
  return new Response(JSON.stringify({ account: "studs_hq", posts }), {
    headers: {
      "content-type": "application/json; charset=utf-8",
      "cache-control": "public, max-age=0, must-revalidate",
      "netlify-cdn-cache-control": cdn,
    },
  });
}

/* Keep only links to Instagram posts and pictures on Behold's own image server, so the page never shows
   anything from anywhere else */
function slim(post) {
  if (!post || !POST.test(post.permalink || "")) return null;
  const sizes = post.sizes || {};
  const seen = new Set();
  const images = ["small", "medium", "large"]
    .map((name) => sizes[name])
    .filter((s) => s && PICTURE.test(s.mediaUrl || "") && s.width > 0 && s.height > 0)
    .map((s) => ({ src: s.mediaUrl, w: Math.round(s.width), h: Math.round(s.height) }))
    .filter((im) => !seen.has(im.w) && seen.add(im.w));
  if (!images.length) return null;
  const text = label(post.altText || post.prunedCaption || "");
  return {
    url: post.permalink,
    video: post.mediaType === "VIDEO",
    date: post.timestamp || "",
    text,
    images,
  };
}

/* What a screen reader says for each post: the first line of the alt text or caption, without emoji,
   at most 120 characters */
function label(raw) {
  const lines = String(raw)
    .replace(/[\p{Extended_Pictographic}\u{1F3FB}-\u{1F3FF}\uFE0F\u200D]/gu, "")
    .split(/\n+/)
    .map((line) => line.replace(/\s+/g, " ").trim())
    .filter((line) => line.length > 2);
  const first = lines[0] || "";
  return first.length > 120 ? first.slice(0, 117).trimEnd() + "…" : first;
}
