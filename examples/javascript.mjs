import { CraigslistClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new CraigslistClient({ apiKey });

  const categories = await client.categories({ area: "sfbay" });
  console.log("categories", categories);
  const search = await client.search({ area: "sfbay", category: "bia", q: "bicycle" });
  console.log("search", search);
