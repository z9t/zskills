#!/usr/bin/env node
import fs from "node:fs";

const tokenFile = process.env.CLOUDFLARE_TOKEN_FILE || "";
const token =
  process.env.CLOUDFLARE_API_TOKEN ||
  (tokenFile
    ? fs
        .readFileSync(tokenFile, "utf8")
        .split(/\r?\n/)
        .map((s) => s.trim())
        .find((s) => s.startsWith("cf"))
    : "");

if (!token) {
  console.error("Set CLOUDFLARE_API_TOKEN or CLOUDFLARE_TOKEN_FILE.");
  process.exit(2);
}

const headers = {
  Authorization: `Bearer ${token}`,
  "Content-Type": "application/json",
};

async function cf(path, options = {}) {
  const res = await fetch(`https://api.cloudflare.com/client/v4${path}`, {
    ...options,
    headers: { ...headers, ...(options.headers || {}) },
  });
  const json = await res.json().catch(() => ({}));
  if (!res.ok || json.success === false) {
    throw new Error(`${options.method || "GET"} ${path}: ${JSON.stringify(json.errors || json)}`);
  }
  return json.result;
}

async function zoneByName(name) {
  return (await cf(`/zones?name=${encodeURIComponent(name)}&per_page=1`))[0] || null;
}

async function cname(zoneId, name, content, proxied = true) {
  const existing = await cf(
    `/zones/${zoneId}/dns_records?type=CNAME&name=${encodeURIComponent(name)}&per_page=100`,
  );
  const payload = { type: "CNAME", name, content, proxied, ttl: 1 };
  if (existing.length > 0) {
    return cf(`/zones/${zoneId}/dns_records/${existing[0].id}`, {
      method: "PUT",
      body: JSON.stringify(payload),
    });
  }
  return cf(`/zones/${zoneId}/dns_records`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

const [cmd, ...args] = process.argv.slice(2);

try {
  if (cmd === "zone") {
    const zone = await zoneByName(args[0]);
    console.log(JSON.stringify(zone && {
      id: zone.id,
      name: zone.name,
      status: zone.status,
      name_servers: zone.name_servers,
      original_name_servers: zone.original_name_servers,
    }, null, 2));
  } else if (cmd === "cname") {
    const [zoneId, name, content, proxied = "true"] = args;
    const record = await cname(zoneId, name, content, proxied !== "false");
    console.log(JSON.stringify({
      id: record.id,
      type: record.type,
      name: record.name,
      content: record.content,
      proxied: record.proxied,
    }, null, 2));
  } else {
    console.error("Usage:");
    console.error("  cloudflare_api.mjs zone <domain>");
    console.error("  cloudflare_api.mjs cname <zone-id> <fqdn> <target> [true|false]");
    process.exit(2);
  }
} catch (err) {
  console.error(err.message);
  process.exit(1);
}
