/**
 * Muse subscription usage status for pi.
 *
 * Shows remaining Muse Code subscription quota (5h window + weekly) in the
 * pi footer via ctx.ui.setStatus(), and self-updates on session/turn events
 * plus background timers. Detailed view via /muse-usage.
 *
 * Auth: reuses the existing pi-meta-auth login — the `meta` identity token
 * (dca:...) from ~/.pi/agent/auth.json, falling back to the Muse CLI auth
 * file (~/.config/muse/auth.json). No new login needed.
 *
 * Data source: POST https://api.meta.ai/muse-code/key (the same endpoint the
 * `muse` CLI and pi-meta-oauth mint flow use). The response includes
 * subs_usage { window: { used_percent, resets_at }, weekly: {...} }.
 */

import type { ExtensionAPI, ExtensionContext } from "@earendil-works/pi-coding-agent";
import * as fs from "node:fs";
import * as os from "node:os";
import * as path from "node:path";

const STATUS_KEY = "muse-usage";
const META_PROVIDER_ID = "meta";
const MINT_URL = "https://api.meta.ai/muse-code/key";
const CLIENT_ID = "1031625952748946";
const CACHE_TTL_MS = 5 * 60 * 1000;
const MIN_REFETCH_MS = 60 * 1000;

interface WindowUsage {
	used_percent: number;
	window_duration_mins?: number;
	resets_at: number; // seconds
}

interface MintResponse {
	subs_tier_name?: string;
	is_subs_active?: boolean;
	subs_usage?: {
		window?: WindowUsage;
		weekly?: WindowUsage;
	};
}

interface CachedUsage {
	tierShort: string;
	subsActive: boolean;
	windowUsed: number;
	windowResetsAtMs: number;
	windowMins: number;
	weeklyUsed: number;
	weeklyResetsAtMs: number;
	fetchedAt: number;
}

let cache: CachedUsage | undefined;
let lastFetchAttempt = 0;
let lastError: string | undefined;
let inflight: Promise<CachedUsage | undefined> | undefined;

function piAgentDir(): string {
	return (
		process.env.PI_CODING_AGENT_DIR ??
		process.env.PI_AGENT_DIR ??
		path.join(os.homedir(), ".pi", "agent")
	);
}

function readJsonIfExists(file: string): unknown | undefined {
	try {
		return JSON.parse(fs.readFileSync(file, "utf8"));
	} catch {
		return undefined;
	}
}

/** Resolve the `meta` identity token (dca:...) used as the mint Bearer. */
function resolveIdentityToken(): string | undefined {
	// 1. pi auth.json (pi-meta-auth login)
	const piAuth = readJsonIfExists(path.join(piAgentDir(), "auth.json")) as
		| Record<string, { refresh?: string }>
		| undefined;
	const fromPi = piAuth?.meta?.refresh;
	if (typeof fromPi === "string" && fromPi.startsWith("dca:")) return fromPi;

	// 2. Muse CLI auth file (default + XDG variants + env override)
	const candidates = [
		process.env.MUSE_AUTH_PATH,
		path.join(os.homedir(), ".config", "muse", "auth.json"),
		process.env.XDG_CONFIG_HOME
			? path.join(process.env.XDG_CONFIG_HOME, "muse", "auth.json")
			: undefined,
	].filter((p): p is string => !!p);
	for (const file of candidates) {
		const data = readJsonIfExists(file) as
			| { providers?: { meta?: { access_token?: string } } }
			| undefined;
		const tok = data?.providers?.meta?.access_token;
		if (typeof tok === "string" && tok.startsWith("dca:")) return tok;
	}
	return undefined;
}

function shortenTier(name: string | undefined): string {
	if (!name) return "Muse";
	return name
		.replace(/^Muse Code\s*/i, "")
		.replace(/\s+Usage$/i, "")
		.trim() || "Muse";
}

async function fetchUsage(force = false): Promise<CachedUsage | undefined> {
	const now = Date.now();
	if (!force && cache && now - cache.fetchedAt < CACHE_TTL_MS) return cache;
	if (!force && now - lastFetchAttempt < MIN_REFETCH_MS) return cache;
	if (inflight) return inflight;

	const token = resolveIdentityToken();
	if (!token) {
		lastError = "not logged in (run /login for meta)";
		return cache;
	}

	lastFetchAttempt = now;
	inflight = (async () => {
		try {
			const res = await fetch(MINT_URL, {
				method: "POST",
				headers: {
					Authorization: `Bearer ${token}`,
					"Content-Type": "application/json",
					Accept: "application/json",
					"x-api-version": "1.0.0",
					"x-meta-client-id": CLIENT_ID,
				},
				body: "{}",
				signal: AbortSignal.timeout(15_000),
			});
			if (!res.ok) throw new Error(`mint ${res.status}`);
			const data = (await res.json()) as MintResponse;
			const win = data.subs_usage?.window;
			const week = data.subs_usage?.weekly;
			if (!win || !week) throw new Error("no subs_usage in response");
			cache = {
				tierShort: shortenTier(data.subs_tier_name),
				subsActive: data.is_subs_active ?? true,
				windowUsed: win.used_percent,
				windowResetsAtMs: win.resets_at * 1000,
				windowMins: win.window_duration_mins ?? 300,
				weeklyUsed: week.used_percent,
				weeklyResetsAtMs: week.resets_at * 1000,
				fetchedAt: Date.now(),
			};
			lastError = undefined;
			return cache;
		} catch (e) {
			lastError = e instanceof Error ? e.message : String(e);
			return cache;
		} finally {
			inflight = undefined;
		}
	})();
	return inflight;
}

function fmtCountdown(targetMs: number, now: number): string {
	const ms = Math.max(0, targetMs - now);
	const mins = Math.floor(ms / 60000);
	const d = Math.floor(mins / 1440);
	const h = Math.floor((mins % 1440) / 60);
	const m = mins % 60;
	if (d > 0) return `${d}d${h}h`;
	if (h > 0) return `${h}h${m}m`;
	return `${m}m`;
}

function fmtWindowLen(mins: number): string {
	if (mins % 60 === 0) return `${mins / 60}h`;
	return `${mins}m`;
}

/** Only show the tracker when a Meta Muse model is selected. */
function isMetaMuseSelected(
	ctx: { model?: { provider?: string } | undefined },
	evt?: { model?: { provider?: string } | undefined } | unknown,
): boolean {
	const fromEvt = (evt as { model?: { provider?: unknown } } | undefined)?.model
		?.provider;
	if (typeof fromEvt === "string") return fromEvt === META_PROVIDER_ID;
	return ctx.model?.provider === META_PROVIDER_ID;
}

/** Footer text — remaining quota, e.g. "🌀 High 5h 100% (4h47m) · wk 13% (4d16h)" */
function formatStatus(c: CachedUsage, now: number): string {
	const winLeft = Math.max(0, 100 - c.windowUsed);
	const wkLeft = Math.max(0, 100 - c.weeklyUsed);
	return (
		`🌀 ${c.tierShort} ${fmtWindowLen(c.windowMins)} ${winLeft}% ` +
		`(${fmtCountdown(c.windowResetsAtMs, now)}) · wk ${wkLeft}% ` +
		`(${fmtCountdown(c.weeklyResetsAtMs, now)})`
	);
}

function formatDetail(c: CachedUsage, now: number): string {
	const lines = [
		`Muse Code subscription · ${c.tierShort}`,
		`5h window: ${100 - c.windowUsed}% left (used ${c.windowUsed}%, resets in ${fmtCountdown(c.windowResetsAtMs, now)})`,
		`Weekly: ${100 - c.weeklyUsed}% left (used ${c.weeklyUsed}%, resets in ${fmtCountdown(c.weeklyResetsAtMs, now)})`,
		`Updated ${Math.round((now - c.fetchedAt) / 1000)}s ago`,
	];
	if (!c.subsActive) lines.push("Subscription flag currently inactive.");
	return lines.join("\n");
}

export default function (pi: ExtensionAPI) {
	let countdownTimer: ReturnType<typeof setInterval> | undefined;
	let refreshTimer: ReturnType<typeof setInterval> | undefined;
	// Never touch a captured ctx after reload/replacement: pi throws a stale-ctx
	// uncaughtException that kills the whole session (see crash on repaint).
	// All timer work goes through safeSet, which swallows stale-ctx errors and
	// stops the timers so they never fire again with a dead ctx.
	const stopTimers = () => {
		if (countdownTimer) clearInterval(countdownTimer);
		if (refreshTimer) clearInterval(refreshTimer);
		countdownTimer = undefined;
		refreshTimer = undefined;
	};
	const isStaleCtxError = (e: unknown): boolean =>
		/stale after session replacement or reload/i.test(
			e instanceof Error ? e.message : String(e),
		);
	const safeSet = (
		ctx: { ui: { setStatus: (k: string, v: string | undefined) => void } },
		value: string | undefined,
	) => {
		try {
			ctx.ui.setStatus(STATUS_KEY, value);
		} catch (e) {
			if (isStaleCtxError(e)) stopTimers();
			// Swallow: timer fired after reload/switch with a dead ctx.
		}
	};

	const publish = async (
		ctx: { ui: { setStatus: (k: string, v: string | undefined) => void } },
		force = false,
		evt?: unknown,
	) => {
		try {
			if (!isMetaMuseSelected(ctx as ExtensionContext, evt)) {
				safeSet(ctx, undefined);
				return;
			}
			const data = await fetchUsage(force);
			if (data) safeSet(ctx, formatStatus(data, Date.now()));
			else if (lastError) safeSet(ctx, `🌀 Muse: ${lastError}`);
		} catch (e) {
			if (isStaleCtxError(e)) stopTimers();
		}
	};

	const repaint = (
		ctx: {
			ui: { setStatus: (k: string, v: string | undefined) => void };
		},
		evt?: unknown,
	) => {
		try {
			if (!isMetaMuseSelected(ctx as ExtensionContext, evt)) {
				safeSet(ctx, undefined);
				return;
			}
			if (cache) safeSet(ctx, formatStatus(cache, Date.now()));
		} catch (e) {
			if (isStaleCtxError(e)) stopTimers();
		}
	};

	pi.on("session_start", async (_e, ctx) => {
		// Rebind timers to the fresh ctx; the old ctx is dead after reload/switch.
		stopTimers();
		const liveCtx = ctx as ExtensionContext & {
			ui: { setStatus: (k: string, v: string | undefined) => void };
		};
		await publish(liveCtx, true, _e);
		countdownTimer = setInterval(() => {
			repaint(liveCtx);
		}, 60_000);
		refreshTimer = setInterval(() => {
			void (async () => {
				try {
					if (!isMetaMuseSelected(liveCtx as ExtensionContext)) return;
					await fetchUsage(true);
					repaint(liveCtx);
				} catch (e) {
					if (isStaleCtxError(e)) stopTimers();
				}
			})();
		}, CACHE_TTL_MS);
		const t1 = countdownTimer as unknown as { unref?: () => void };
		const t2 = refreshTimer as unknown as { unref?: () => void };
		t1.unref?.();
		t2.unref?.();
	});

	pi.on("session_shutdown", async () => {
		stopTimers();
	});

	const maybeRefresh = async (_e: unknown, ctx: ExtensionContext) => {
		try {
			const c = ctx as ExtensionContext & {
				ui: { setStatus: (k: string, v: string | undefined) => void };
				model?: { provider?: string };
			};
			// Hide entirely when not on a Meta Muse model (clears stale status).
			if (!isMetaMuseSelected(c, _e)) {
				safeSet(c, undefined);
				return;
			}
			// Light repaint always; network refetch at most once/min (CACHE guarded).
			if (cache && Date.now() - cache.fetchedAt < MIN_REFETCH_MS) {
				repaint(c, _e);
				return;
			}
			await publish(c, false, _e);
		} catch (e) {
			if (isStaleCtxError(e)) stopTimers();
			// Swallow stale-ctx: event arrived with a dead ctx after reload/switch.
		}
	};

	pi.on("turn_end", maybeRefresh);
	pi.on("agent_settled", maybeRefresh);
	pi.on("model_select", maybeRefresh);

	pi.registerCommand("muse-usage", {
		description: "Show Muse Code subscription quota (5h + weekly remaining)",
		handler: async (args, ctx) => {
			const force = args.trim().includes("--refresh");
			const data = await fetchUsage(force || !cache);
			if (data) {
				await publish(ctx, false);
				ctx.ui.notify(formatDetail(data, Date.now()), "info");
			} else {
				ctx.ui.notify(
					lastError
						? `Muse usage unavailable: ${lastError}`
						: "Muse usage unavailable: not logged in (run /login for meta)",
					"warning",
				);
			}
		},
	});
}
