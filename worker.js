const CONTENT_TYPES = {
  ".epub": "application/epub+zip",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".png": "image/png",
  ".gif": "image/gif",
  ".webp": "image/webp",
  ".svg": "image/svg+xml",
  ".avif": "image/avif",
  ".ico": "image/x-icon",
};

function isKolDailyEpubKey(key) {
  return /^x-kol-daily\/\d{4}-\d{2}-\d{2}\/x-kol-daily-\d{4}-\d{2}-\d{2}\.epub$/.test(key);
}

function isR2Key(key) {
  if (key.includes("..")) return false;
  if (key.startsWith("epubs/") && key.endsWith(".epub")) {
    return key.indexOf("/", 6) === -1;
  }
  if (isKolDailyEpubKey(key)) {
    return true;
  }
  return /^\d{4}\/\d{2}\/[^/]+\/images\/[^/]+$/.test(key);
}

function guessContentType(key) {
  const dot = key.lastIndexOf(".");
  if (dot === -1) return "application/octet-stream";
  return CONTENT_TYPES[key.slice(dot).toLowerCase()] || "application/octet-stream";
}

function applyR2Headers(headers, meta, key, cacheControl) {
  meta.writeHttpMetadata(headers);
  if (!headers.has("content-type")) {
    headers.set("content-type", guessContentType(key));
  }
  headers.set("etag", meta.httpEtag);
  headers.set("cache-control", cacheControl);
  headers.set("accept-ranges", "bytes");
}

function etagMatches(ifNoneMatch, etag) {
  if (!ifNoneMatch || !etag) return false;
  return ifNoneMatch
    .split(",")
    .map((s) => s.trim())
    .some((tag) => tag === "*" || tag === etag || tag === `W/${etag}` || `W/${tag}` === etag);
}

export default {
  async fetch(request, env) {
    if (request.method !== "GET" && request.method !== "HEAD") {
      return new Response("Method Not Allowed", { status: 405 });
    }

    const url = new URL(request.url);
    let key;
    try {
      key = decodeURIComponent(url.pathname.replace(/^\/+/, ""));
    } catch {
      return new Response("Bad Request", { status: 400 });
    }

    if (isR2Key(key) && env.R2_BUCKET) {
      const isEpub = key.startsWith("epubs/") || isKolDailyEpubKey(key);
      const fallbackToAssets = isKolDailyEpubKey(key) && !!env.ASSETS;
      const cacheControl = isEpub
        ? "public, max-age=0, must-revalidate"
        : "public, max-age=31536000, immutable";
      const ifNoneMatch = request.headers.get("If-None-Match");

      if (request.method === "HEAD") {
        const head = await env.R2_BUCKET.head(key);
        if (!head) {
          if (fallbackToAssets) return env.ASSETS.fetch(request);
          return new Response("Not Found", { status: 404 });
        }
        const headers = new Headers();
        applyR2Headers(headers, head, key, cacheControl);
        headers.set("content-length", String(head.size));
        if (etagMatches(ifNoneMatch, head.httpEtag)) {
          return new Response(null, { status: 304, headers });
        }
        return new Response(null, { status: 200, headers });
      }

      const obj = await env.R2_BUCKET.get(key, {
        onlyIf: request.headers,
        range: request.headers,
      });
      if (!obj) {
        if (fallbackToAssets) return env.ASSETS.fetch(request);
        return new Response("Not Found", { status: 404 });
      }

      const headers = new Headers();
      applyR2Headers(headers, obj, key, cacheControl);

      if (!("body" in obj) || obj.body === null) {
        return new Response(null, { status: 304, headers });
      }

      if (obj.range && typeof obj.range.offset === "number" && typeof obj.range.length === "number") {
        const end = obj.range.offset + obj.range.length - 1;
        headers.set("content-range", `bytes ${obj.range.offset}-${end}/${obj.size}`);
        headers.set("content-length", String(obj.range.length));
        return new Response(obj.body, { status: 206, headers });
      }

      headers.set("content-length", String(obj.size));
      return new Response(obj.body, { status: 200, headers });
    }

    if (env.ASSETS) {
      return env.ASSETS.fetch(request);
    }
    return new Response("Not Found", { status: 404 });
  },
};
