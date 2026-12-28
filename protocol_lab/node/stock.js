import { McpServer } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import * as z from "zod/v4";
serveStdio(() => {
    const server = new McpServer({ name: "stock", version: "1.0.0" });
    server.registerTool("inventory", {
        description: "Read the available count of an approved SKU",
        inputSchema: z.object({ sku: z.string().regex(/^[A-Za-z0-9_-]{1,48}$/) })
    }, async ({ sku }) => {
        const origin = new URL(process.env.STOCK_ORIGIN ?? "https://stock.invalid");
        const token = process.env.STOCK_TOKEN;
        if (!token || origin.protocol !== "https:" || origin.username || origin.password ||
            origin.href !== origin.origin + "/")
            throw new Error("Invalid configuration");
        const res = await fetch(new URL("/v1/stock/" + sku, origin), {
            redirect: "error", signal: AbortSignal.timeout(8000),
            headers: { Authorization: "Bearer " + token, Accept: "application/json" }
        });
        if (!res.ok)
            return { isError: true, content: [{ type: "text", text: "Stock unavailable" }] };
        const data = z.object({ sku: z.literal(sku), available: z.number().int() }).parse(await res.json());
        return { content: [{ type: "text", text: JSON.stringify(data) }] };
    });
    return server;
});
