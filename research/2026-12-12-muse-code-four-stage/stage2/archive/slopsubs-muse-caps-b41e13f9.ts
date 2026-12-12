// Muse Code's weekly caps, per model, from our own gauge readings on the
// Everyday tier: research/plans.md ("Muse Code's cap, from our gauge readings").

import { OUR_GAUGE_READINGS } from "../src/domain/enums.ts";
import type { KnownTier } from "./tier-ladder.ts";

const READINGS =
	"https://github.com/NavHur/slopsubs/blob/main/research/plans.md";

/** dev.meta.ai/products/muse-code: High "5x", Power "20x" and Maximum "80x
 * more usage than the Everyday Usage plan". */
export const MUSE_TIMES_EVERYDAY = {
	everyday: 1,
	high: 5,
	power: 20,
	maximum: 80,
} as const;

/** The weekly gauge rose a third as fast as the 5-hour window in every
 * reading, so a full week holds three full windows. */
const WINDOWS_PER_WEEK = 3;

/**
 * Runs on a model in Muse Code, contributor mode on: the share of one gauge
 * they used up, and what one run costs at Meta's list price. A reading is off
 * the 5-hour window or off the weekly gauge.
 */
type GaugeReading = { runs: number; listUsdPerRun: number } & (
	| { windowPercent: number }
	| { weeklyPercent: number }
);

// 2026-11-16, Muse Code 1.4.20, `high` effort, one prompt of about 39K input
// tokens and a few hundred output per run. The gauge shows whole percents.
const EVERYDAY_READINGS: Record<string, GaugeReading> = {
	// Routed to muse-wonder-1.0-contributor: 28% -> 31% -> 34%.
	"muse-wonder": { runs: 2, windowPercent: 6, listUsdPerRun: 0.16 },
	// Routed to muse-spark-1.3-contributor: 25% -> 26%.
	"muse-spark-1-3": { runs: 5, windowPercent: 1, listUsdPerRun: 0.05 },
	// No contributor variant, so both toggle states: 24% -> 25%, 26% -> 28%.
	"muse-ember": { runs: 10, windowPercent: 3, listUsdPerRun: 0.004 },
	// 2026-12-08: 44 review sessions, clamped to `high`, moved the weekly gauge
	// 35% -> 63%. They read 150.8M cached and 7.9M fresh input tokens and wrote
	// 2.68M output and reasoning: $1.79 at $0.07/$0.35, cache reads $0.002.
	"muse-ember-1-1": { runs: 44, weeklyPercent: 28, listUsdPerRun: 1.79 / 44 },
};

/** List-priced usage that fills a whole weekly gauge, from one reading. */
function weeklyCapUsd(reading: GaugeReading) {
	const usd = reading.runs * reading.listUsdPerRun * 100;
	return "weeklyPercent" in reading
		? usd / reading.weeklyPercent
		: (usd / reading.windowPercent) * WINDOWS_PER_WEEK;
}

/** Everyday's weekly gauge in list-priced usage, by model: the known tier the
 * higher Muse Code tiers scale from. */
export const MUSE_EVERYDAY: KnownTier = {
	label: "Everyday",
	base: "Everyday",
	times: MUSE_TIMES_EVERYDAY.everyday,
	cap: {
		weeklyCapApiUsdByFamily: Object.fromEntries(
			Object.entries(EVERYDAY_READINGS).map(([family, reading]) => [
				family,
				weeklyCapUsd(reading),
			]),
		),
		by: OUR_GAUGE_READINGS,
		url: READINGS,
		basis: "Our Everyday gauge readings, contributor mode on",
	},
};
