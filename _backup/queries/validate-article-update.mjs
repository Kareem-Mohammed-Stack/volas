import { spawn } from "node:child_process";
import { readFileSync } from "node:fs";

const code = readFileSync(
  new URL("./article-update.graphql", import.meta.url),
  "utf8"
);
const prompt = Buffer.from(
  "# VOLAS BLOG CONTENT REPAIR AND CONTINUATION WORKFLOW\n\nYou are working on the live Volas Shopify store."
).toString("base64");
const script =
  "C:\\Users\\zezos\\.cursor\\plugins\\cache\\cursor-public\\shopify-plugin\\51a7d6cbed88fec14658f4e2d243dcdab128cf77\\skills\\shopify-admin\\scripts\\validate.mjs";
const child = spawn(
  process.execPath,
  [
    script,
    "--code",
    code,
    "--user-prompt-base64",
    prompt,
    "--model",
    "cursor-grok-4.6",
    "--client-name",
    "cursor",
    "--client-version",
    "none",
    "--artifact-id",
    "volas-article-update",
    "--revision",
    "1",
    "--version",
    "2026-07",
  ],
  { stdio: "inherit" }
);
child.on("exit", (code) => process.exit(code ?? 1));
