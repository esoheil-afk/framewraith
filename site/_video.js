// Safari and iPhones only play a video when the server can send it in parts, and
// Cloudflare's plain file hosting can't do that. This runs for /video/ and nothing else.
// https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/#range-requests
export default {
  async fetch(request, env) {
    const wanted = /^bytes=(\d*)-(\d*)$/.exec(request.headers.get("Range") || "");
    const file = await env.ASSETS.fetch(new Request(request.url, { method: request.method }));
    if (file.status !== 200 || request.method !== "GET") return file;
    const headers = new Headers(file.headers);
    headers.set("Accept-Ranges", "bytes");
    if (!wanted || (!wanted[1] && !wanted[2])) return new Response(file.body, { headers });

    const all = await file.arrayBuffer();
    const size = all.byteLength;
    // "500-" is from there to the end, "-500" is the last 500 bytes
    const start = wanted[1] ? Number(wanted[1]) : Math.max(0, size - Number(wanted[2]));
    const end = wanted[1] && wanted[2] ? Math.min(Number(wanted[2]), size - 1) : size - 1;
    if (start >= size || end < start) {
      return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${size}` } });
    }
    headers.set("Content-Range", `bytes ${start}-${end}/${size}`);
    headers.set("Content-Length", String(end - start + 1));
    return new Response(all.slice(start, end + 1), { status: 206, headers });
  },
};
