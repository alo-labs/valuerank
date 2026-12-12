import { expect, test } from "bun:test"
import { museCodeAccount } from "./muse-code"

const cookie = "sid=synthetic-muse"
const team = "90071992547409930"
const quota = {
  tier: "Muse Code Everyday Usage", as_of: 1796426956, window_duration_secs: 18000,
  window_weighted_used: "0", window_weighted_limit: "20000000000",
  weekly_weighted_used: "36845216840", weekly_weighted_limit: "60000000000", weekly_resets_at: 1796601600,
}
const jsonFetcher = (body: unknown) => (async () => Response.json(body)) as unknown as typeof fetch

test("Muse Code reads only the bound team and preserves weighted token counts", async () => {
  const calls: [string, RequestInit | undefined][] = []
  const fetcher = (async (url: string | URL | Request, init?: RequestInit) => {
    calls.push([String(url), init])
    return Response.json({ subscription_quota: quota })
  }) as unknown as typeof fetch
  const result = await museCodeAccount(cookie, fetcher, team)
  expect(calls).toHaveLength(1)
  expect(calls[0]?.[0]).toBe(`https://dev.meta.ai/api/portal/teams/${team}/subscription-quota`)
  expect(calls[0]?.[1]?.method ?? "GET").toBe("GET")
  expect(new Headers(calls[0]?.[1]?.headers).get("cookie")).toBe(cookie)
  expect(result).toEqual({
    account: { plan: "Muse Code Everyday Usage", windows: [
      { label: "5 hours", used: 0, limit: 20000000000, unit: "weighted tokens", percent: 0 },
      { label: "Weekly", used: 36845216840, limit: 60000000000, unit: "weighted tokens", percent: 61.4086, resets: new Date(1796601600 * 1000).toISOString() },
    ] },
    sections: { balance: "unavailable", quota: "success", usage: "unavailable" },
    sectionErrors: [],
    partial: false,
  })
})

test("Muse Code omits an absent window and null weekly reset", async () => {
  const result = await museCodeAccount(cookie, jsonFetcher({ subscription_quota: {
    weekly_weighted_used: "0", weekly_weighted_limit: "0", weekly_resets_at: null,
  } }), team)
  expect(result.account).toEqual({ windows: [{ label: "Weekly", unit: "weighted tokens", used: 0, limit: 0 }] })
})

test("Muse Code rejects missing or nonnumeric team bindings before fetching", async () => {
  let calls = 0
  const fetcher = (async () => {
    calls++
    return Response.json({ subscription_quota: quota })
  }) as unknown as typeof fetch
  for (const subject of [undefined, "", "1/../../usage", "5?team_id=6", "5\n"]) {
    expect((await museCodeAccount(cookie, fetcher, subject)).sections.quota).toBe("unavailable")
  }
  expect(calls).toBe(0)
})

test("Muse Code handles malformed quota and provider failures without exposing raw data", async () => {
  const cases = [
    [jsonFetcher({ subscription_quota: null }), "malformed_response"],
    [jsonFetcher({ subscription_quota: { ...quota, weekly_weighted_used: "9007199254740993" } }), "malformed_response"],
    [jsonFetcher({ subscription_quota: { ...quota, weekly_weighted_used: null } }), "malformed_response"],
    [(async () => new Response(cookie, { status: 403 })) as unknown as typeof fetch, "session_rejected"],
    [(async () => { throw new Error(cookie) }) as unknown as typeof fetch, "internal_error"],
  ] as const
  for (const [fetcher, code] of cases) {
    const result = await museCodeAccount(cookie, fetcher, team)
    expect(result.account).toEqual({})
    expect(result.sections.quota).toBe("unavailable")
    expect(result.sectionErrors[0]?.code).toBe(code)
    expect(JSON.stringify(result)).not.toContain(cookie)
  }
})
