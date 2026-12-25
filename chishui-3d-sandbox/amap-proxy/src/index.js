const ALLOWED_ORIGIN = "https://kefanl129-cmd.github.io";
const PREFIX = "/_AMapService/";

function cors(origin) {
  return {
    "Access-Control-Allow-Origin": origin,
    "Access-Control-Allow-Methods": "GET,POST,OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin"
  };
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const origin = request.headers.get("Origin") || "";

    if (origin && origin !== ALLOWED_ORIGIN) {
      return new Response("Forbidden origin", { status: 403 });
    }
    if (request.method === "OPTIONS") {
      return new Response(null, { status: 204, headers: cors(origin || ALLOWED_ORIGIN) });
    }
    if (!env.AMAP_SECURITY_CODE) {
      return new Response("Proxy secret is not configured", { status: 503 });
    }
    if (!url.pathname.startsWith(PREFIX) || !["GET", "POST"].includes(request.method)) {
      return new Response("Not found", { status: 404 });
    }

    const upstream = new URL(`https://restapi.amap.com/${url.pathname.slice(PREFIX.length)}`);
    url.searchParams.forEach((value, key) => upstream.searchParams.append(key, value));
    upstream.searchParams.set("jscode", env.AMAP_SECURITY_CODE);

    const headers = new Headers(request.headers);
    headers.delete("Origin");
    headers.delete("Referer");
    headers.set("Host", "restapi.amap.com");
    const init = { method: request.method, headers, redirect: "follow" };
    if (request.method === "POST") init.body = request.body;

    const response = await fetch(upstream, init);
    const outputHeaders = new Headers(response.headers);
    Object.entries(cors(origin || ALLOWED_ORIGIN)).forEach(([key, value]) => outputHeaders.set(key, value));
    outputHeaders.set("Cache-Control", "no-store");
    return new Response(response.body, { status: response.status, headers: outputHeaders });
  }
};
