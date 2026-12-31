import { mkdir, readFile, writeFile, cp } from "node:fs/promises";
import { createHash } from "node:crypto";
import { dirname, resolve } from "node:path";

const root = resolve(import.meta.dirname, "..");
const packageRoot = name => resolve(root, "node_modules", name);
const targets = [
  ["@ogds/elements/src/components/ogds-accordion/ogds-accordion.css", "accordion.css"],
  ["@ogds/elements/src/components/ogds-banner/ogds-banner.css", "banner.css"],
  ["@ogds/elements/src/components/ogds-task-list/ogds-task-list.css", "task-list.css"],
  ["@ogds/tokens/build/css/colors.css", "colors.css"],
  ["@ogds/tokens/build/css/spacing.css", "spacing.css"],
  ["@ogds/tokens/build/css/breakpoints.css", "breakpoints.css"],
  ["@ogds/tokens/build/css/typography.css", "typography.css"]
];

await mkdir(resolve(root, "assets/ogds"), { recursive: true });
const manifest = { generatedAt: new Date().toISOString(), packages: {}, assets: [] };
for (const packageName of ["@ogds/elements", "@ogds/tokens", "@ogds/uswds"]) {
  const packageJson = JSON.parse(await readFile(resolve(packageRoot(packageName), "package.json"), "utf8"));
  manifest.packages[packageName] = packageJson.version;
}
for (const [source, target] of targets) {
  const input = resolve(root, "node_modules", source);
  const output = resolve(root, "assets/ogds", target);
  await cp(input, output);
  const content = await readFile(output, "utf8");
  manifest.assets.push({ path: `assets/ogds/${target}`, sha256: createHash("sha256").update(content).digest("hex") });
}
manifest.generatedAt = new Date().toISOString();
await writeFile(resolve(root, "assets/ogds/manifest.json"), `${JSON.stringify(manifest, null, 2)}\n`);
const accordion = await readFile(resolve(root, "assets/ogds/accordion.css"), "utf8");
const banner = await readFile(resolve(root, "assets/ogds/banner.css"), "utf8");
const taskList = await readFile(resolve(root, "assets/ogds/task-list.css"), "utf8");
const tokens = await readFile(resolve(root, "assets/ogds/colors.css"), "utf8");
await writeFile(resolve(root, "assets/ogds/runtime.js"), `window.OGDS_ASSETS=${JSON.stringify({ accordion, banner, taskList, tokens, manifest })};\n`);
