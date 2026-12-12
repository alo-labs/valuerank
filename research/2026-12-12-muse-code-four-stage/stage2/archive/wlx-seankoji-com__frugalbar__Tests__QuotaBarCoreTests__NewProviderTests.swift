import Testing
import Foundation
import SQLite3
@testable import QuotaBarCore

// MARK: - File-local HTTP stub

/// A stub keyed by request host.
///
/// The three suites below each drive a different vendor host, so keying the
/// canned response by host lets them run concurrently without clobbering one
/// another's handler — a shared single-slot handler made every suite's result
/// depend on which one happened to be mid-flight. Tests within a suite share a
/// host, so each suite is also `.serialized`.
private final class NewProviderStub: URLProtocol {
    nonisolated(unsafe) private static var _stubs: [String: @Sendable (URLRequest) -> Stubbed] = [:]
    nonisolated(unsafe) private static var _lastRequests: [String: URLRequest] = [:]
    nonisolated(unsafe) private static var _requests: [String: [URLRequest]] = [:]
    /// The request bodies, captured at request time. A `URLProtocol` sees a
    /// POST body as a stream rather than `httpBody`, and that stream is spent
    /// by the time a test reads `lastRequest`, so it is drained here.
    nonisolated(unsafe) private static var _lastBodies: [String: Data] = [:]
    private static let lock = NSLock()

    struct Stubbed: Sendable {
        let status: Int
        let body: Data
        var headers: [String: String] = [:]
        var hangs = false
    }

    static func install(_ stub: Stubbed, host: String) {
        lock.withLock { _stubs[host] = { _ in stub }; _requests[host] = [] }
    }

    /// For a provider that calls several paths on one host — Grok reads its
    /// usage and its plan name from two different endpoints.
    static func install(host: String, responder: @escaping @Sendable (URLRequest) -> Stubbed) {
        lock.withLock { _stubs[host] = responder; _requests[host] = [] }
    }

    static func remove(host: String) {
        lock.withLock { _stubs[host] = nil; _requests[host] = nil }
    }

    static func lastRequest(host: String) -> URLRequest? {
        lock.withLock { _lastRequests[host] }
    }

    static func requests(host: String) -> [URLRequest] {
        lock.withLock { _requests[host] ?? [] }
    }

    /// The body that went out in the most recent request to `host`.
    static func lastBody(host: String) -> Data? {
        lock.withLock { _lastBodies[host] }
    }

    /// Reads a request body, which the loading system hands a `URLProtocol` as
    /// a stream rather than as `httpBody`.
    private static func drain(_ request: URLRequest) -> Data? {
        if let body = request.httpBody { return body }
        guard let stream = request.httpBodyStream else { return nil }
        stream.open()
        defer { stream.close() }
        var data = Data()
        var buffer = [UInt8](repeating: 0, count: 4096)
        while stream.hasBytesAvailable {
            let read = stream.read(&buffer, maxLength: buffer.count)
            if read <= 0 { break }
            data.append(buffer, count: read)
        }
        return data
    }

    static func makeSession() -> URLSession {
        let config = URLSessionConfiguration.ephemeral
        config.protocolClasses = [NewProviderStub.self]
        return URLSession(configuration: config)
    }

    override class func canInit(with request: URLRequest) -> Bool { true }
    override class func canonicalRequest(for request: URLRequest) -> URLRequest { request }

    override func startLoading() {
        guard let url = request.url, let host = url.host else {
            client?.urlProtocol(self, didFailWithError: URLError(.unknown))
            return
        }
        var captured = request
        captured.httpBody = Self.drain(request)
        let responder: (@Sendable (URLRequest) -> Stubbed)? = Self.lock.withLock {
            Self._lastRequests[host] = request
            Self._requests[host, default: []].append(captured)
            Self._lastBodies[host] = captured.httpBody
            return Self._stubs[host]
        }
        guard let stub = responder?(captured) else {
            client?.urlProtocol(self, didFailWithError: URLError(.unknown))
            return
        }
        if stub.hangs { return }
        let response = HTTPURLResponse(
            url: url, statusCode: stub.status, httpVersion: "HTTP/1.1",
            headerFields: stub.headers.isEmpty ? nil : stub.headers)!
        client?.urlProtocol(self, didReceive: response, cacheStoragePolicy: .notAllowed)
        client?.urlProtocol(self, didLoad: stub.body)
        client?.urlProtocolDidFinishLoading(self)
    }

    override func stopLoading() {}
}

private enum StubHost {
    static let grok = "cli-chat-proxy.grok.com"
    static let devpass = "api.llmgateway.io"
    static let opencode = "opencode.ai"
    static let commandcode = "api.commandcode.ai"
    static let deepseek = "api.deepseek.com"
    static let muse = "api.meta.ai"
}

private func withRoutedHTTP<T: Sendable>(
    host: String,
    routes: [String: String],
    _ operation: @Sendable () async throws -> T
) async throws -> T {
    NewProviderStub.install(host: host) { request in
        let path = request.url?.path ?? ""
        let body = routes.first { path.hasSuffix($0.key) }?.value ?? "{}"
        return NewProviderStub.Stubbed(status: 200, body: Data(body.utf8))
    }
    defer { NewProviderStub.remove(host: host) }
    return try await QuotaHTTP.$session.withValue(NewProviderStub.makeSession()) {
        try await operation()
    }
}

private func withStubbedHTTP<T: Sendable>(
    host: String,
    status: Int = 200,
    body: String,
    _ operation: @Sendable () async throws -> T
) async throws -> T {
    NewProviderStub.install(
        NewProviderStub.Stubbed(status: status, body: Data(body.utf8)), host: host)
    defer { NewProviderStub.remove(host: host) }
    return try await QuotaHTTP.$session.withValue(NewProviderStub.makeSession()) {
        try await operation()
    }
}

// MARK: - Kiro

/// The exact body `AmazonCodeWhispererService.GetUsageLimits` returned for a
/// live KIRO FREE account, with the account identifiers scrubbed. Captured
/// rather than imagined, so a field rename upstream shows up here as a
/// failing test instead of a silently empty gauge.
private let kiroLiveBody = """
{"daysUntilReset":0,"limits":[],"nextDateReset":1.7882208E9,
 "overageConfiguration":{"overageStatus":"DISABLED"},
 "subscriptionInfo":{"overageCapability":"OVERAGE_INCAPABLE",
   "subscriptionManagementTarget":"PURCHASE","subscriptionTitle":"KIRO FREE",
   "type":"Q_DEVELOPER_STANDALONE_FREE","upgradeCapability":"UPGRADE_CAPABLE"},
 "usageBreakdownList":[{"bonuses":[{"bonusCode":"scrubbed","currentUsage":295.94,
     "description":"bonus","displayName":"bonus","expiresAt":1.7907768E9,
     "redeemedAt":1.787190028206E9,"status":"ACTIVE","usageLimit":500.0}],
   "currency":"USD","currentOverages":0,"currentOveragesWithPrecision":0.0,
   "currentUsage":18,"currentUsageWithPrecision":18.43,"displayName":"Credit",
   "nextDateReset":1.7882208E9,"overageCap":10000,"overageCapWithPrecision":10000.0,
   "overageCharges":0.0,"overageRate":0.04,"resourceType":"CREDIT","unit":"INVOCATIONS",
   "usageLimit":50,"usageLimitWithPrecision":50.0}],
 "userInfo":{"userId":"scrubbed"}}
"""

private func kiroSnapshot(_ body: String, now: Date = Date()) throws -> QuotaSnapshot {
    let response = try JSONDecoder().decode(
        KiroQuotaProvider.UsageLimitsResponse.self, from: Data(body.utf8))
    return KiroQuotaProvider.snapshot(
        from: response, provider: KiroQuotaProvider(), now: now)
}

@Suite("KiroQuotaProvider", .serialized)
struct KiroQuotaProviderTests {

    @Test("the live GetUsageLimits body produces a measured credit gauge")
    func liveBody() throws {
        let snapshot = try kiroSnapshot(kiroLiveBody)

        #expect(snapshot.status.confidence == .measured)
        #expect(snapshot.planName == "KIRO FREE")
        #expect(snapshot.resetsAt == Date(timeIntervalSince1970: 1_788_220_800))
        #expect(snapshot.row1?.label == "MO")
        // 18.43 of 50, and the plan bar must not absorb the bonus pool.
        let fraction = try #require(snapshot.row1?.primaryFraction)
        #expect(abs(fraction - 0.3686) < 0.0001)
        #expect(snapshot.row1?.usedText == "18.43/50 credits used")
    }

    @Test("bonus credits get their own bar with their own expiry")
    func bonusRow() throws {
        let snapshot = try kiroSnapshot(kiroLiveBody)
        let bonus = try #require(snapshot.row2)

        #expect(bonus.label == "BN")
        // A bonus pool outlives the plan; it must never read as the plan.
        #expect(bonus.allowanceRole == .bonus)
        #expect(snapshot.row1?.allowanceRole == .plan)
        #expect(abs(try #require(bonus.primaryFraction) - 0.59188) < 0.0001)
        #expect(bonus.resetsAt == Date(timeIntervalSince1970: 1_790_776_800))
    }

    @Test("an overage cap reported alongside DISABLED is a price list, not an allowance")
    func overageDisabled() throws {
        // The live body carries overageCap 10000 with overageStatus DISABLED.
        // Drawing that as headroom would claim 200x the real allowance.
        #expect(try kiroSnapshot(kiroLiveBody).row3 == nil)
    }

    @Test("an enabled overage does get its own bar")
    func overageEnabled() throws {
        let body = kiroLiveBody
            .replacingOccurrences(of: "\"overageStatus\":\"DISABLED\"", with: "\"overageStatus\":\"ENABLED\"")
            .replacingOccurrences(of: "\"currentOveragesWithPrecision\":0.0", with: "\"currentOveragesWithPrecision\":25.0")
            .replacingOccurrences(of: "\"currentUsageWithPrecision\":18.43", with: "\"currentUsageWithPrecision\":43.43")
        let overage = try #require(try kiroSnapshot(body).row3)

        #expect(overage.label == "OV")
        // Paid overage spends money, so it is never a recommendation's headroom.
        #expect(overage.allowanceRole == .paidOverage)
        #expect(abs(try #require(overage.primaryFraction) - 0.0025) < 0.00001)
    }

    @Test("overage larger than total usage is impossible, so the reading is refused")
    func overageExceedsTotal() throws {
        // `currentUsage` already includes overage. If the overage exceeds it,
        // the two fields disagree and neither can be trusted — better to
        // report nothing than a plan percentage computed from a negative.
        let body = kiroLiveBody.replacingOccurrences(
            of: "\"currentOveragesWithPrecision\":0.0", with: "\"currentOveragesWithPrecision\":99.0")
        #expect(try kiroSnapshot(body).status.confidence == .unavailable)
    }

    @Test("a reset timestamp in milliseconds is rejected rather than drawn centuries out")
    func implausibleReset() throws {
        let body = kiroLiveBody.replacingOccurrences(of: "1.7882208E9", with: "1.7882208E12")
        #expect(try kiroSnapshot(body).status.confidence == .unavailable)
    }

    @Test("a zero plan limit has no denominator, so no fraction is invented")
    func zeroLimit() throws {
        let body = kiroLiveBody.replacingOccurrences(
            of: "\"usageLimitWithPrecision\":50.0", with: "\"usageLimitWithPrecision\":0.0")
        #expect(try kiroSnapshot(body).status.confidence == .unavailable)
    }

    @Test("credits pass 80% and 95% into warning and critical")
    func urgencyThresholds() throws {
        func urgency(used: String) throws -> Urgency {
            let body = kiroLiveBody.replacingOccurrences(
                of: "\"currentUsageWithPrecision\":18.43", with: "\"currentUsageWithPrecision\":\(used)")
            return try kiroSnapshot(body).status.urgency
        }
        #expect(try urgency(used: "18.43") == Urgency.none)
        #expect(try urgency(used: "41.0") == .warning)
        #expect(try urgency(used: "48.0") == .critical)
    }
}

// MARK: - Kiro CLI credentials

@Suite("KiroQuotaProvider credentials")
struct KiroCredentialTests {

    /// Builds a throwaway copy of the CLI's state database.
    private func makeDatabase(tokenKey: String, arnInState: Bool) throws -> URL {
        let url = URL(fileURLWithPath: NSTemporaryDirectory())
            .appendingPathComponent("kiro-test-\(UUID().uuidString).sqlite3")
        var db: OpaquePointer?
        #expect(sqlite3_open(url.path, &db) == SQLITE_OK)
        defer { sqlite3_close(db) }

        let token = #"{"access_token":"tok-abc","profile_arn":"arn:from:token"}"#
        let profile = #"{"arn":"arn:from:state","profile_name":"Social_Default_Profile"}"#
        var sql = """
        CREATE TABLE auth_kv (key TEXT PRIMARY KEY, value TEXT);
        CREATE TABLE state (key TEXT PRIMARY KEY, value TEXT);
        INSERT INTO auth_kv VALUES ('\(tokenKey)', '\(token)');
        """
        if arnInState {
            sql += "INSERT INTO state VALUES ('api.codewhisperer.profile', '\(profile)');"
        }
        #expect(sqlite3_exec(db, sql, nil, nil, nil) == SQLITE_OK)
        return url
    }

    @Test("both login methods are read", arguments: ["kirocli:odic:token", "kirocli:social:token"])
    func bothTokenKeys(key: String) throws {
        let url = try makeDatabase(tokenKey: key, arnInState: true)
        defer { try? FileManager.default.removeItem(at: url) }

        guard case .found(let identity) = KiroQuotaProvider.readIdentity(databaseURL: url) else {
            Issue.record("expected .found, got no identity")
            return
        }
        #expect(identity.accessToken == "tok-abc")
        #expect(identity.profileARN == "arn:from:state")
    }

    @Test("the ARN in the token blob covers a profile row the CLI has not written yet")
    func arnFallback() throws {
        let url = try makeDatabase(tokenKey: "kirocli:social:token", arnInState: false)
        defer { try? FileManager.default.removeItem(at: url) }

        guard case .found(let identity) = KiroQuotaProvider.readIdentity(databaseURL: url) else {
            Issue.record("expected .found, got no identity")
            return
        }
        #expect(identity.profileARN == "arn:from:token")
    }

    @Test("a missing database is not logged in, not a crash")
    func missingDatabase() {
        let url = URL(fileURLWithPath: "/nonexistent/kiro/data.sqlite3")
        #expect(KiroQuotaProvider.readIdentity(databaseURL: url) == .notLoggedIn)
    }

    @Test("KIRO_DATA_DIR overrides the default location")
    func dataDirOverride() {
        let url = KiroQuotaProvider.stateDatabaseURL(environment: ["KIRO_DATA_DIR": "/custom/kiro"])
        #expect(url.path == "/custom/kiro/data.sqlite3")
    }

    @Test("the default location is the CLI's Application Support directory")
    func defaultLocation() {
        let url = KiroQuotaProvider.stateDatabaseURL(environment: [:])
        #expect(url.path.hasSuffix("Library/Application Support/kiro-cli/data.sqlite3"))
    }
}

// MARK: - Grok

/// The exact body `cli-chat-proxy.grok.com/v1/billing?format=credits` returned
/// for a live account.
private let grokLiveBody = """
{"config":{"currentPeriod":{"type":"USAGE_PERIOD_TYPE_WEEKLY",
   "start":"2026-08-30T13:06:43.146982+00:00","end":"2026-09-06T13:06:43.146982+00:00"},
 "creditUsagePercent":21.0,"onDemandCap":{"val":0},"onDemandUsed":{"val":0},
 "productUsage":[{"product":"GrokBuild","usagePercent":21.0}],"isUnifiedBillingUser":true,
 "prepaidBalance":{"val":0},"topUpMethod":"TOP_UP_METHOD_SAVED_PAYMENT_METHOD",
 "billingPeriodStart":"2026-08-30T13:06:43.146982+00:00",
 "billingPeriodEnd":"2026-09-06T13:06:43.146982+00:00"}}
"""

@Suite("GrokQuotaProvider", .serialized)
struct GrokQuotaProviderTests {
    private static let proxyHost = "grok-proxy.example.invalid"
    private static let now = Date(timeIntervalSince1970: 1_788_094_800)
    private static let proxy = CLIProxyConfig(
        url: URL(string: "https://grok-proxy.example.invalid")!, managementKey: "fixture-management-key")
    private static let inventory = #"{"files":[{"auth_index":"disabled","provider":"xai","disabled":true},{"auth_index":"unrelated","provider":"codex"},{"auth_index":"selected-xai","provider":"xai"}]}"#

    private func withProxy(
        billingStatus: Int = 200, billingBody: String = grokLiveBody,
        outerStatus: Int = 200, settingsStatus: Int = 200, hangs: Bool = false,
        directStatus: Int = 200, directBody: String = grokLiveBody, rawEnvelope: String? = nil,
        retryAfter: String = "90",
        inventoryStatus: Int = 200,
        inventory: String = Self.inventory,
        operation: () async throws -> QuotaSnapshot
    ) async throws -> QuotaSnapshot {
        NewProviderStub.install(host: Self.proxyHost) { request in
            if request.url?.path.hasSuffix("auth-files") == true {
                return .init(status: inventoryStatus, body: Data(inventory.utf8), headers: ["Retry-After": retryAfter])
            }
            let payload = request.httpBody.flatMap { try? JSONSerialization.jsonObject(with: $0) as? [String: Any] }
            let settings = payload?["url"] as? String == GrokQuotaProvider.settingsURL
            let inner = settings ? #"{"subscription_tier_display":"SuperGrok Lite"}"# : billingBody
            let envelope: [String: Any] = ["status_code": settings ? settingsStatus : billingStatus,
                "body": inner, "header": ["rEtRy-AfTeR": [retryAfter]]]
            return .init(status: outerStatus, body: rawEnvelope.map { Data($0.utf8) }
                ?? (try! JSONSerialization.data(withJSONObject: envelope)),
                headers: ["Retry-After": retryAfter], hangs: settings && hangs)
        }
        NewProviderStub.install(host: StubHost.grok) { request in
            .init(status: directStatus, body: Data((request.url?.path == "/v1/settings"
                ? #"{"subscription_tier_display":"SuperGrok"}"# : directBody).utf8),
                headers: ["Retry-After": "45"])
        }
        defer {
            NewProviderStub.remove(host: Self.proxyHost)
            NewProviderStub.remove(host: StubHost.grok)
        }
        let session = NewProviderStub.makeSession()
        defer { session.invalidateAndCancel() }
        return try await QuotaHTTP.$session.withValue(session) { try await operation() }
    }

    @Test("proxy uses one inventory and the enabled xai credential for billing and settings")
    func proxyReading() async throws {
        _ = try await withProxy {
            let snapshot = try await GrokQuotaProvider(cliProxyConfig: Self.proxy,
                directCredential: { Issue.record("A valid proxy reading must not load a local credential"); return nil })
                .fetchSnapshot(now: Self.now)
            #expect(snapshot.status.confidence == .measured)
            #expect(snapshot.row1?.primaryFraction == 0.21)
            #expect(snapshot.row1?.label == "WK")
            #expect(snapshot.resetsAt == GrokQuotaProvider.parseISO8601("2026-09-06T13:06:43.146982+00:00"))
            #expect(abs(try #require(snapshot.row1?.windowLength) - 7 * 86_400) < 0.001)
            #expect(snapshot.planName == "SuperGrok Lite")
            #expect(snapshot.cliSource == "CLI Proxy (grok-proxy.example.invalid)")
            let requests = NewProviderStub.requests(host: Self.proxyHost)
            let inventories = requests.filter { $0.url?.path.hasSuffix("auth-files") == true }
            #expect(inventories.count == 1)
            #expect(inventories.first?.httpMethod == "GET")
            #expect(inventories.first?.value(forHTTPHeaderField: "Authorization") == "Bearer [REDACTED-credential-shaped]")
            let calls = requests.filter { $0.url?.path.hasSuffix("api-call") == true }
            #expect(calls.count == 2)
            var urls: Set<String> = []
            for call in calls {
                #expect(call.httpMethod == "POST")
                #expect(call.value(forHTTPHeaderField: "Authorization") == "Bearer [REDACTED-credential-shaped]")
                #expect(call.url?.query == nil)
                let body = try #require(call.httpBody)
                #expect(!String(decoding: body, as: UTF8.self).contains("fixture-management-key"))
                let payload = try #require(try JSONSerialization.jsonObject(with: body) as? [String: Any])
                #expect(payload["auth_index"] as? String == "selected-xai")
                #expect(payload["method"] as? String == "GET")
                urls.insert(try #require(payload["url"] as? String))
                let headers = try #require(payload["header"] as? [String: String])
                #expect(headers["Authorization"] == "Bearer $TOKEN$")
                #expect(headers["x-xai-token-auth"] == "xai-grok-cli")
            }
            #expect(urls == [GrokQuotaProvider.billingURL, GrokQuotaProvider.settingsURL])
            #expect(NewProviderStub.requests(host: StubHost.grok).isEmpty)
            return snapshot
        }
    }

    @Test("proxy failures stay unavailable, including outer errors and malformed or missing billing", arguments: [
        (200, 429, "{}", UnavailableReason.rateLimited(retryAfter: Self.now.addingTimeInterval(90))),
        (429, 200, grokLiveBody, .rateLimited(retryAfter: Self.now.addingTimeInterval(90))),
        (200, 401, grokLiveBody, .credentialRejected),
        (200, 500, grokLiveBody, .badResponse),
        (200, 200, "not-json", .badResponse),
        (200, 200, "{}", .badResponse)
    ])
    func proxyFailure(outer: Int, inner: Int, body: String, expected: UnavailableReason) async throws {
        _ = try await withProxy(billingStatus: inner, billingBody: body, outerStatus: outer) {
            let snapshot = try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { nil })
                .fetchSnapshot(now: Self.now)
            #expect(!NewProviderStub.requests(host: Self.proxyHost).isEmpty)
            #expect(snapshot.status == .unavailable(expected))
            #expect(snapshot.row1 == nil)
            #expect(snapshot.cliSource == nil)
            return snapshot
        }
    }

    @Test("a throttled proxy credential falls back to an independent direct credential")
    func proxyFallback() async throws {
        _ = try await withProxy(billingStatus: 429) {
            let snapshot = try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" })
                .fetchSnapshot(now: Self.now)
            #expect(!NewProviderStub.requests(host: Self.proxyHost).isEmpty)
            let direct = NewProviderStub.requests(host: StubHost.grok)
            #expect(direct.count == 2)
            #expect(direct.allSatisfy { $0.value(forHTTPHeaderField: "Authorization") == "Bearer local-token" })
            #expect(snapshot.status.confidence == .measured)
            #expect(snapshot.row1?.primaryFraction == 0.21)
            #expect(snapshot.cliSource == "grok CLI")
            #expect(snapshot.planName == "SuperGrok")
            return snapshot
        }
    }

    @Test("when both credentials fail the proxy retry instruction survives")
    func proxyFailureSurvivesDirectFailure() async throws {
        _ = try await withProxy(billingStatus: 429, directStatus: 401) {
            let snapshot = try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" })
                .fetchSnapshot(now: Self.now)
            #expect(!NewProviderStub.requests(host: Self.proxyHost).isEmpty)
            #expect(NewProviderStub.requests(host: StubHost.grok).count == 2)
            #expect(snapshot.status == .unavailable(.rateLimited(retryAfter: Self.now.addingTimeInterval(90))))
            #expect(snapshot.row1 == nil)
            return snapshot
        }
    }

    @Test("a malformed relay envelope cannot become a reading", arguments: ["not-json", "{}"])
    func malformedProxyEnvelope(body: String) async throws {
        _ = try await withProxy(rawEnvelope: body) {
            let snapshot = try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { nil })
                .fetchSnapshot(now: Self.now)
            #expect(NewProviderStub.requests(host: Self.proxyHost).count == 3)
            #expect(snapshot.status == .unavailable(.badResponse))
            #expect(snapshot.row1 == nil)
            return snapshot
        }
    }

    @Test("direct throttles also keep the vendor retry instruction")
    func directRetryAfter() async throws {
        _ = try await withProxy(directStatus: 429) {
            let snapshot = try await GrokQuotaProvider(accessToken: "local-token").fetchSnapshot(now: Self.now)
            #expect(NewProviderStub.requests(host: StubHost.grok).count == 2)
            #expect(snapshot.status == .unavailable(.rateLimited(retryAfter: Self.now.addingTimeInterval(45))))
            return snapshot
        }
    }

    @Test("settings failure or a hung request cannot discard valid proxy billing", arguments: [false, true])
    func proxySettingsBestEffort(hangs: Bool) async throws {
        _ = try await withProxy(settingsStatus: 500, hangs: hangs) {
            let outcome = await withDeadline(seconds: 4) {
                try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { nil })
                    .fetchSnapshot(now: Self.now)
            }
            guard case .success(let snapshot) = outcome else {
                Issue.record("Best-effort settings consumed the provider budget")
                return GrokQuotaProvider(accessToken: "").unavailable(.timedOut)
            }
            let calls = NewProviderStub.requests(host: Self.proxyHost)
            #expect(calls.count == 3)
            #expect(snapshot.status.confidence == .measured)
            #expect(snapshot.row1?.primaryFraction == 0.21)
            #expect(snapshot.planName == nil)
            return snapshot
        }
    }

    @Test("explicit tokens bypass the configured proxy, and empty tokens stay unconfigured", arguments: ["explicit-token", ""])
    func explicitToken(token: String) async throws {
        _ = try await withProxy {
            let snapshot = try await GrokQuotaProvider(accessToken: token, cliProxyConfig: Self.proxy,
                directCredential: { Issue.record("Injected token must bypass credential lookup"); return nil })
                .fetchSnapshot(now: Self.now)
            #expect(NewProviderStub.requests(host: Self.proxyHost).isEmpty)
            #expect(NewProviderStub.requests(host: StubHost.grok).count == (token.isEmpty ? 0 : 2))
            #expect(snapshot.status.confidence == (token.isEmpty ? .unavailable : .measured))
            return snapshot
        }
    }

    @Test("an inventory with only disabled xai accounts never relays them")
    func disabledProxyAccount() async throws {
        _ = try await withProxy(inventory: #"{"files":[{"auth_index":"disabled","provider":"xai","disabled":true}]}"#) {
            let snapshot = try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { nil })
                .fetchSnapshot(now: Self.now)
            #expect(NewProviderStub.requests(host: Self.proxyHost).count == 1)
            #expect(snapshot.status == .unavailable(.notConfigured))
            #expect(snapshot.row1 == nil)
            return snapshot
        }
    }

    @Test("a proxy without xai accounts preserves the local credential's own failure", arguments: [
        (401, UnavailableReason.credentialRejected),
        (429, .rateLimited(retryAfter: Self.now.addingTimeInterval(45)))
    ])
    func unrelatedProxyKeepsDirectFailure(status: Int, expected: UnavailableReason) async throws {
        _ = try await withProxy(directStatus: status,
            inventory: #"{"files":[{"auth_index":"codex-only","provider":"codex"}]}"#) {
            let snapshot = try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" })
                .fetchSnapshot(now: Self.now)
            #expect(NewProviderStub.requests(host: Self.proxyHost).count == 1)
            #expect(!NewProviderStub.requests(host: StubHost.grok).isEmpty)
            #expect(snapshot.status == .unavailable(expected))
            #expect(snapshot.row1 == nil)
            return snapshot
        }
    }

    @Test("a published period and on-demand budget survive an absent headline percentage", arguments: [
        "proxy", "direct-after-absent-xai", "direct-after-throttle"
    ])
    func partialBillingSurvives(route: String) async throws {
        let partial = grokLiveBody
            .replacingOccurrences(of: "\"creditUsagePercent\":21.0,", with: "")
            .replacingOccurrences(of: "\"onDemandCap\":{\"val\":0}", with: "\"onDemandCap\":{\"val\":50}")
            .replacingOccurrences(of: "\"onDemandUsed\":{\"val\":0}", with: "\"onDemandUsed\":{\"val\":10}")
        let fromProxy = route == "proxy"
        let inventory = route == "direct-after-absent-xai" ? #"{"files":[]}"# : Self.inventory
        _ = try await withProxy(billingStatus: fromProxy ? 200 : 429, billingBody: partial,
            directBody: partial, inventory: inventory) {
            let snapshot = try await GrokQuotaProvider(cliProxyConfig: Self.proxy,
                directCredential: { fromProxy ? nil : "local-token" }).fetchSnapshot(now: Self.now)
            #expect(!NewProviderStub.requests(host: Self.proxyHost).isEmpty)
            #expect(NewProviderStub.requests(host: StubHost.grok).isEmpty == fromProxy)
            #expect(snapshot.status == .unavailable(.unsupported("Grok published no usage figure")))
            #expect(snapshot.row1?.primaryFraction == nil)
            #expect(snapshot.row1?.usedText == "Usage not published")
            #expect(snapshot.resetsAt == GrokQuotaProvider.parseISO8601("2026-09-06T13:06:43.146982+00:00"))
            #expect(snapshot.row2?.label == "OD")
            #expect(snapshot.row2?.allowanceRole == .paidOverage)
            #expect(snapshot.row2?.primaryFraction == 0.2)
            #expect(snapshot.planName == (fromProxy ? "SuperGrok Lite" : "SuperGrok"))
            #expect(snapshot.cliSource == (fromProxy ? "CLI Proxy (grok-proxy.example.invalid)" : "grok CLI"))
            return snapshot
        }
    }

    private func proxyBillingCount() -> Int {
        NewProviderStub.requests(host: Self.proxyHost).filter { request in
            guard let data = request.httpBody,
                  let payload = try? JSONSerialization.jsonObject(with: data) as? [String: Any]
            else { return false }
            return payload["url"] as? String == GrokQuotaProvider.billingURL
        }.count
    }

    @Test("successful direct fallback preserves proxy Retry-After across provider recreation and expiry",
        arguments: [false, true])
    func automaticProxyHoldAfterDirectSuccess(inventoryThrottled: Bool) async throws {
        let backoff = GrokProxyBackoff()
        _ = try await withProxy(billingStatus: 429, retryAfter: "300", inventoryStatus: inventoryThrottled ? 429 : 200) {
            for offset in [0.0, 30, 120, 300] {
                let snapshot = try await QuotaFetchContext.$isUserInitiated.withValue(false) {
                    try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" },
                        proxyBackoff: backoff).fetchSnapshot(now: Self.now.addingTimeInterval(offset))
                }
                #expect(snapshot.status.confidence == .measured)
                #expect(snapshot.cliSource == "grok CLI")
                #expect(snapshot.row1?.primaryFraction == 0.21)
                #expect(proxyBillingCount() == (inventoryThrottled ? 0 : (offset == 300 ? 2 : 1)))
                if inventoryThrottled {
                    #expect(NewProviderStub.requests(host: Self.proxyHost).count == (offset == 300 ? 2 : 1))
                }
            }
            #expect(NewProviderStub.requests(host: StubHost.grok).count == 8)
            return GrokQuotaProvider(accessToken: "").unavailable(.notConfigured)
        }
    }

    @Test("manual bypass probes the proxy, but a failed probe cannot retract its earlier Retry-After",
        arguments: [(401, "0"), (429, "10")])
    func failedManualProbeKeepsProxyHold(status: Int, retryAfter: String) async throws {
        let backoff = GrokProxyBackoff()
        _ = try await withProxy(billingStatus: 429, retryAfter: "300") {
            try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" },
                proxyBackoff: backoff).fetchSnapshot(now: Self.now)
        }
        _ = try await withProxy(billingStatus: status, retryAfter: retryAfter) {
            let manual = try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" },
                proxyBackoff: backoff).fetchSnapshot(now: Self.now.addingTimeInterval(60))
            #expect(manual.status.confidence == .measured)
            #expect(proxyBillingCount() == 1)
            let automatic = try await QuotaFetchContext.$isUserInitiated.withValue(false) {
                try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { nil },
                    proxyBackoff: backoff).fetchSnapshot(now: Self.now.addingTimeInterval(120))
            }
            #expect(proxyBillingCount() == 1)
            #expect(automatic.status == .unavailable(.rateLimited(retryAfter: Self.now.addingTimeInterval(300))))
            return automatic
        }
    }

    @Test("a successful manual proxy probe retracts its hold")
    func successfulManualProbeClearsProxyHold() async throws {
        let backoff = GrokProxyBackoff()
        _ = try await withProxy(billingStatus: 429, retryAfter: "300") {
            try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" },
                proxyBackoff: backoff).fetchSnapshot(now: Self.now)
        }
        _ = try await withProxy {
            for offset in [30.0, 60] {
                let snapshot = try await QuotaFetchContext.$isUserInitiated.withValue(offset == 30) {
                    try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { nil },
                        proxyBackoff: backoff).fetchSnapshot(now: Self.now.addingTimeInterval(offset))
                }
                #expect(snapshot.status.confidence == .measured)
                #expect(snapshot.cliSource == "CLI Proxy (grok-proxy.example.invalid)")
            }
            #expect(proxyBillingCount() == 2)
            return GrokQuotaProvider(accessToken: "").unavailable(.notConfigured)
        }
    }

    @Test("a hold never follows a different proxy URL, credential, account index or file identity",
        arguments: ["url", "credential", "account-index", "file-id"])
    func proxyHoldIdentityIsolation(change: String) async throws {
        let backoff = GrokProxyBackoff()
        _ = try await withProxy(billingStatus: 429, retryAfter: "300") {
            try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" },
                proxyBackoff: backoff).fetchSnapshot(now: Self.now)
        }
        let config = CLIProxyConfig(
            url: change == "url" ? URL(string: "https://grok-proxy.example.invalid/another-base")! : Self.proxy.url,
            managementKey: change == "credential" ? "different-fixture-key" : Self.proxy.managementKey)
        let inventory = change == "account-index" ? #"{"files":[{"auth_index":"another-xai","provider":"xai"}]}"#
            : change == "file-id" ? #"{"files":[{"id":"another-file","auth_index":"selected-xai","provider":"xai"}]}"#
            : Self.inventory
        _ = try await withProxy(inventory: inventory) {
            let snapshot = try await QuotaFetchContext.$isUserInitiated.withValue(false) {
                try await GrokQuotaProvider(cliProxyConfig: config, directCredential: { nil },
                    proxyBackoff: backoff).fetchSnapshot(now: Self.now.addingTimeInterval(120))
            }
            #expect(proxyBillingCount() == 1)
            #expect(snapshot.status.confidence == .measured)
            #expect(snapshot.cliSource == "CLI Proxy (grok-proxy.example.invalid)")
            return snapshot
        }
        _ = try await withProxy {
            let original = try await QuotaFetchContext.$isUserInitiated.withValue(false) {
                try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { nil },
                    proxyBackoff: backoff).fetchSnapshot(now: Self.now.addingTimeInterval(120))
            }
            #expect(proxyBillingCount() == 0)
            #expect(original.status == .unavailable(.rateLimited(retryAfter: Self.now.addingTimeInterval(300))))
            return original
        }
    }

    @Test("Grok invents no hold when Retry-After is absent, zero or invalid", arguments: ["", "0", "not-a-delay"])
    func noUnpublishedProxyHold(retryAfter: String) async throws {
        let backoff = GrokProxyBackoff()
        _ = try await withProxy(billingStatus: 429, retryAfter: retryAfter) {
            for offset in [0.0, 30] {
                let snapshot = try await QuotaFetchContext.$isUserInitiated.withValue(false) {
                    try await GrokQuotaProvider(cliProxyConfig: Self.proxy, directCredential: { "local-token" },
                        proxyBackoff: backoff).fetchSnapshot(now: Self.now.addingTimeInterval(offset))
                }
                #expect(snapshot.status.confidence == .measured)
            }
            #expect(proxyBillingCount() == 2)
            return GrokQuotaProvider(accessToken: "").unavailable(.notConfigured)
        }
    }

    @Test("the live billing body produces a measured weekly gauge")
    func liveBody() async throws {
        let snapshot = try await withStubbedHTTP(host: StubHost.grok, body: grokLiveBody) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }

        #expect(snapshot.status.confidence == .measured)
        #expect(snapshot.row1?.label == "WK")
        #expect(abs(try #require(snapshot.row1?.primaryFraction) - 0.21) < 0.0001)
        #expect(snapshot.row1?.usedText == "21% used")
        #expect(snapshot.badgeText == "79% left")
        // A seven-day period, measured from the two dates xAI published.
        #expect(abs(try #require(snapshot.row1?.windowLength) - 7 * 86_400) < 1)
    }

    @Test("the request carries the client header the proxy requires")
    func clientHeader() async throws {
        _ = try await withStubbedHTTP(host: StubHost.grok, body: grokLiveBody) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }
        let request = try #require(NewProviderStub.lastRequest(host: StubHost.grok))
        #expect(request.value(forHTTPHeaderField: "x-xai-token-auth") == "xai-grok-cli")
        #expect(request.value(forHTTPHeaderField: "Authorization") == "Bearer tok")
    }

    @Test("an expired token surfaces as a rejected credential, not a zeroed bar")
    func expiredToken() async throws {
        let body = #"{"error":"Invalid or expired credentials"}"#
        let snapshot = try await withStubbedHTTP(host: StubHost.grok, status: 401, body: body) {
            try await GrokQuotaProvider(accessToken: "stale").fetchSnapshot()
        }
        #expect(snapshot.status == .unavailable(.credentialRejected))
        #expect(snapshot.row1 == nil)
    }

    @Test("an on-demand cap above zero gets its own bar")
    func onDemandRow() async throws {
        let body = grokLiveBody
            .replacingOccurrences(of: "\"onDemandCap\":{\"val\":0}", with: "\"onDemandCap\":{\"val\":50}")
            .replacingOccurrences(of: "\"onDemandUsed\":{\"val\":0}", with: "\"onDemandUsed\":{\"val\":10}")
        let snapshot = try await withStubbedHTTP(host: StubHost.grok, body: body) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }
        #expect(snapshot.row2?.label == "OD")
        #expect(abs(try #require(snapshot.row2?.primaryFraction) - 0.2) < 0.0001)
    }

    @Test("a zero on-demand cap draws no bar rather than an empty one")
    func zeroOnDemandCap() async throws {
        let snapshot = try await withStubbedHTTP(host: StubHost.grok, body: grokLiveBody) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }
        #expect(snapshot.row2 == nil)
    }

    @Test("a period with no usage figure reports the cycle and leaves the gauge unmeasured")
    func periodWithoutUsage() async throws {
        let body = grokLiveBody.replacingOccurrences(of: "\"creditUsagePercent\":21.0,", with: "")
        let snapshot = try await withStubbedHTTP(host: StubHost.grok, body: body) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }
        #expect(snapshot.status.confidence == .unavailable)
        #expect(snapshot.row1?.primaryFraction == nil)
        #expect(snapshot.resetsAt != nil)
    }

    @Test("no plan percentage but a live on-demand cap leaves the gauge unmeasured, not doubled")
    func onDemandNeverPromotedToHeadline() async throws {
        // The bug this pins: a plan reporting no creditUsagePercent but a
        // live on-demand cap used to fall back to the on-demand ratio for
        // the headline gauge — showing the same figure twice, once
        // mislabeled as plan usage and again correctly as the OD bar.
        let body = grokLiveBody
            .replacingOccurrences(of: "\"creditUsagePercent\":21.0,", with: "")
            .replacingOccurrences(of: "\"onDemandCap\":{\"val\":0}", with: "\"onDemandCap\":{\"val\":50}")
            .replacingOccurrences(of: "\"onDemandUsed\":{\"val\":0}", with: "\"onDemandUsed\":{\"val\":10}")
        let snapshot = try await withStubbedHTTP(host: StubHost.grok, body: body) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }
        #expect(snapshot.status.confidence == .unavailable)
        #expect(snapshot.row1?.primaryFraction == nil)
        #expect(snapshot.row1?.usedText == "Usage not published")
        #expect(snapshot.row2?.label == "OD")
        #expect(abs(try #require(snapshot.row2?.primaryFraction) - 0.2) < 0.0001)
    }

    @Test("the plan name comes from /v1/settings, which is where xAI puts it")
    func planNameFromSettings() async throws {
        let snapshot = try await withRoutedHTTP(host: StubHost.grok, routes: [
            "/v1/billing": grokLiveBody,
            "/v1/settings": #"{"subscription_tier_display":"SuperGrok Lite","leader_mode":false}"#,
        ]) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }
        #expect(snapshot.planName == "SuperGrok Lite")
        // The gauge still comes from billing, unaffected by the second call.
        #expect(abs(try #require(snapshot.row1?.primaryFraction) - 0.21) < 0.0001)
    }

    @Test("a settings endpoint that fails costs the label, never the gauge")
    func settingsFailureKeepsGauge() async throws {
        // Only /v1/billing answers; /v1/settings falls through to "{}".
        let snapshot = try await withRoutedHTTP(host: StubHost.grok, routes: [
            "/v1/billing": grokLiveBody,
        ]) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }
        #expect(snapshot.planName == nil)
        #expect(snapshot.status.confidence == .measured)
        #expect(abs(try #require(snapshot.row1?.primaryFraction) - 0.21) < 0.0001)
    }

    @Test("a blank tier in settings is not a plan name")
    func blankTier() async throws {
        let snapshot = try await withRoutedHTTP(host: StubHost.grok, routes: [
            "/v1/billing": grokLiveBody,
            "/v1/settings": #"{"subscription_tier_display":"  "}"#,
        ]) {
            try await GrokQuotaProvider(accessToken: "tok").fetchSnapshot()
        }
        #expect(snapshot.planName == nil)
    }

    @Test("period labels come from the type xAI states", arguments: [
        ("USAGE_PERIOD_TYPE_WEEKLY", "WK"),
        ("USAGE_PERIOD_TYPE_MONTHLY", "MO"),
        ("USAGE_PERIOD_TYPE_DAILY", "1D"),
    ])
    func periodLabels(type: String, expected: String) {
        #expect(GrokQuotaProvider.periodLabel(type, windowLength: nil) == expected)
    }

    @Test("an unrecognised period type falls back to its length, never to a guess")
    func periodLabelFallback() {
        #expect(GrokQuotaProvider.periodLabel("SOMETHING_NEW", windowLength: 7 * 86_400) == "WK")
        #expect(GrokQuotaProvider.periodLabel(nil, windowLength: 30 * 86_400) == "MO")
        #expect(GrokQuotaProvider.periodLabel(nil, windowLength: nil) == "PLAN")
    }

    @Test("tier tokens map to the labels xAI markets", arguments: [
        ("supergrok", "SuperGrok"),
        ("SuperGrok Heavy", "SuperGrok Heavy"),
        ("heavy", "SuperGrok Heavy"),
    ])
    func planNames(raw: String, expected: String) {
        #expect(GrokQuotaProvider.planDisplayName(raw) == expected)
    }

    @Test("an unknown tier is passed through rather than blanked")
    func unknownPlanName() {
        #expect(GrokQuotaProvider.planDisplayName("SuperGrok Ultra") == "SuperGrok Ultra")
        #expect(GrokQuotaProvider.planDisplayName("   ") == nil)
    }

    @Test("the freshest unexpired auth.json entry wins")
    func tokenSelection() throws {
        let now = Date(timeIntervalSince1970: 1_000_000)
        let body = """
        {"https://auth.x.ai::old": {"key":"stale","expires_at":"1970-01-01T00:00:00Z"},
         "https://auth.x.ai::new": {"key":"fresh","expires_at":"2100-01-01T00:00:00Z"}}
        """
        let url = URL(fileURLWithPath: NSTemporaryDirectory())
            .appendingPathComponent("grok-auth-\(UUID().uuidString).json")
        try Data(body.utf8).write(to: url)
        defer { try? FileManager.default.removeItem(at: url) }

        #expect(GrokQuotaProvider.discoverCLIToken(authURL: url, now: now) == "fresh")
    }

    @Test("with only expired entries the token is still returned, so the reason is 'rejected' not 'not configured'")
    func allExpired() throws {
        let body = #"{"a": {"key":"stale","expires_at":"1970-01-01T00:00:00Z"}}"#
        let url = URL(fileURLWithPath: NSTemporaryDirectory())
            .appendingPathComponent("grok-auth-\(UUID().uuidString).json")
        try Data(body.utf8).write(to: url)
        defer { try? FileManager.default.removeItem(at: url) }

        #expect(GrokQuotaProvider.discoverCLIToken(authURL: url, now: Date()) == "stale")
    }

    @Test("a missing auth.json yields no token")
    func missingAuthFile() {
        let url = URL(fileURLWithPath: "/nonexistent/.grok/auth.json")
        #expect(GrokQuotaProvider.discoverCLIToken(authURL: url) == nil)
    }
}

// MARK: - DevPass

/// A full `/v1/key` response, including the weekly premium fields that
/// FrugalBar deliberately ignores. Keeping them in the fixture proves the
/// decode-and-ignore path: a paid premium window must never surface, because
/// DevPass is a monthly product.
private func devPassBody(
    plan: String = "pro",
    creditsUsed: String = "\"79.50\"",
    creditsLimit: String = "\"237.00\"",
    remaining: String = "\"157.50\"",
    premiumUsed: String = "\"10.00\"",
    premiumLimit: String = "\"40.00\"",
    premiumReset: String = "\"2026-09-06T00:00:00Z\""
) -> String {
    """
    {"data":{"label":"laptop","usage":"412.30","limit":null,"devPlan":"\(plan)",
      "devPlanCreditsUsed":\(creditsUsed),"devPlanCreditsLimit":\(creditsLimit),
      "devPlanCreditsRemaining":\(remaining),"devPlanPremiumWeeklyLimit":\(premiumLimit),
      "devPlanPremiumCreditsUsed":\(premiumUsed),"devPlanPremiumWeekResetsAt":\(premiumReset)}}
    """
}

/// A fixed "now" before the pinned renewal (Oct 1, 2026 09:10 GMT+10), so the
/// renewal assertions below hold whatever day the suite runs. They used to
/// call `fetchSnapshot()` with the real clock and went red the day the pinned
/// date passed — the exact `Date()` dependence AGENTS.md warns about.
private let devPassFixedNow = Date(timeIntervalSince1970: 1_789_000_000) // 2026-09-10T12:26:40Z

@Suite("DevPassQuotaProvider", .serialized)
struct DevPassQuotaProviderTests {

    @Test("a plan key reports only the monthly allowance")
    func planUsage() async throws {
        let snapshot = try await withStubbedHTTP(host: StubHost.devpass, body: devPassBody()) {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_x").fetchSnapshot(now: devPassFixedNow)
        }

        #expect(snapshot.status.confidence == .measured)
        #expect(snapshot.planName == "DevPass Pro")
        #expect(snapshot.bars.count == 1)
        #expect(snapshot.row1?.label == "MO")
        #expect(abs(try #require(snapshot.row1?.primaryFraction) - 79.5 / 237.0) < 0.0001)
        #expect(snapshot.resetsAt != nil)
        #expect(snapshot.row1?.expectedPaceFraction != nil)
        #expect(snapshot.row1?.resetText == "Renews Oct 1, 2026 09:10 GMT+10")
        // The monthly plan allowance drives the badge and the pressure reading.
        #expect(snapshot.badgeText == "\(DevPassQuotaProvider.money(Decimal(string: "157.50")!)) left")
        #expect(abs(try #require(snapshot.consumptionFraction) - 79.5 / 237.0) < 0.0001)
    }

    @Test("the monthly allowance pins the subscriber's renewal so the bar gets a pace marker and countdown")
    func monthlyCycleMarker() async throws {
        let snapshot = try await withStubbedHTTP(host: StubHost.devpass, body: devPassBody()) {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_x").fetchSnapshot(now: devPassFixedNow)
        }
        // The vendor publishes no monthly turnover date (only the ignored
        // weekly premium reset), so the renewal is the pinned, known one — which
        // is what lets the MO bar draw a period-time marker at all.
        #expect(snapshot.row1?.label == "MO")
        #expect(snapshot.resetsAt == DevPassQuotaProvider.pinnedMonthlyRenewal)
        #expect(snapshot.row1?.resetsAt == DevPassQuotaProvider.pinnedMonthlyRenewal)
        #expect(snapshot.row1?.expectedPaceFraction != nil)
        #expect(snapshot.row1?.resetText == "Renews Oct 1, 2026 09:10 GMT+10")
    }

    /// The pinned/injected renewal is a recurring monthly point; once the
    /// anchored moment passes, the next renewal must roll to the following
    /// month (same day/time) rather than going stale. Uses an explicit calendar
    /// and fixed dates so the assertion never depends on `Date()`.
    @Test("the monthly renewal rolls forward to the next occurrence after now")
    func renewalRollsForward() throws {
        var cal = Calendar(identifier: .gregorian)
        cal.timeZone = TimeZone(secondsFromGMT: 10 * 3600)! // GMT+10, always valid
        let make = { (y: Int, mo: Int, d: Int, h: Int, mi: Int) in
            var c = DateComponents()
            c.year = y; c.month = mo; c.day = d; c.hour = h; c.minute = mi
            return cal.date(from: c)
        }
        // Anchored on the 15th at 10:00; now well past that date.
        let anchor = try #require(make(2026, 10, 15, 10, 0))
        let provider = DevPassQuotaProvider(monthlyRenewal: anchor)
        let now = try #require(make(2026, 11, 20, 0, 0))
        let next = try #require(provider.nextMonthlyRenewal(after: now, calendar: cal))
        let comps = cal.dateComponents([.year, .month, .day, .hour, .minute], from: next)
        #expect(comps.year == 2026)
        #expect(comps.month == 12)
        #expect(comps.day == 15)   // same day-of-month preserved
        #expect(comps.hour == 10)
        #expect(comps.minute == 0)

        // A now before the anchor returns the anchor itself.
        let before = try #require(make(2026, 9, 1, 0, 0))
        #expect(provider.nextMonthlyRenewal(after: before, calendar: cal) == anchor)
    }

    @Test("a high premium window never leaks into a monthly reading")
    func premiumWindowIgnored() async throws {
        // Premium window (30/40 = 0.75) far worse than plan credits (10/237 ≈
        // 0.04). If the weekly premium were tracked, this would read 75% —
        // instead the monthly allowance stays the sole figure, at ~4%.
        let body = devPassBody(creditsUsed: "\"10.00\"", premiumUsed: "\"30.00\"")
        let snapshot = try await withStubbedHTTP(host: StubHost.devpass, body: body) {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_x").fetchSnapshot(now: devPassFixedNow)
        }
        #expect(abs(try #require(snapshot.consumptionFraction) - 10.0 / 237.0) < 0.0001)
        #expect(snapshot.status.urgency == .none)
        #expect(snapshot.row1?.label == "MO")
        // The exact pinned monthly renewal — not merely non-nil — so a leaked
        // weekly-premium reset (2026-09-06) could never slip through as the
        // snapshot's "renewal".
        #expect(snapshot.resetsAt == DevPassQuotaProvider.pinnedMonthlyRenewal)
        #expect(snapshot.row1?.resetsAt == DevPassQuotaProvider.pinnedMonthlyRenewal)
        #expect(snapshot.row1?.resetText == "Renews Oct 1, 2026 09:10 GMT+10")
    }

    @Test("decimal strings are parsed exactly, not through binary floating point")
    func decimalStrings() async throws {
        let snapshot = try await withStubbedHTTP(
            host: StubHost.devpass, body: devPassBody(creditsUsed: "\"0.10\"", creditsLimit: "\"0.30\"", remaining: "\"0.20\"")
        ) {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_x").fetchSnapshot(now: devPassFixedNow)
        }
        // Asserted on the digits, not the currency symbol: the symbol is the
        // reader's locale's business, and pinning it here would fail on a CI
        // runner in a different region for no defect.
        let badge = try #require(snapshot.badgeText)
        #expect(badge.contains("0.20"))
        #expect(!badge.contains("0.19") && !badge.contains("0.21"))
    }

    @Test("a quoted decimal survives decoding without floating-point drift")
    func decimalExactness() throws {
        struct Wrapper: Decodable { let v: DevPassQuotaProvider.DecimalString }
        let decoded = try JSONDecoder().decode(Wrapper.self, from: Data(#"{"v":"0.20"}"#.utf8))
        #expect(decoded.v.decimalValue == Decimal(string: "0.20"))
    }

    @Test("an unquoted number still decodes, so a future response shape does not go blank")
    func bareNumbers() async throws {
        let snapshot = try await withStubbedHTTP(
            host: StubHost.devpass, body: devPassBody(creditsUsed: "79.5", creditsLimit: "237", remaining: "157.5")
        ) {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_x").fetchSnapshot(now: devPassFixedNow)
        }
        #expect(abs(try #require(snapshot.consumptionFraction) - 79.5 / 237.0) < 0.0001)
    }

    @Test("a key with no DevPass plan reports its spend rather than an empty plan gauge")
    func noPlan() async throws {
        let snapshot = try await withStubbedHTTP(host: StubHost.devpass, body: devPassBody(plan: "none")) {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_x").fetchSnapshot(now: devPassFixedNow)
        }
        #expect(snapshot.planName == nil)
        #expect(snapshot.status.confidence == .unavailable)
        #expect(snapshot.row1?.label == "SP")
        #expect(snapshot.row1?.primaryFraction == nil)
    }

    @Test("a key spend cap does produce a gauge")
    func keyLimit() async throws {
        let body = devPassBody(plan: "none")
            .replacingOccurrences(of: "\"limit\":null", with: "\"limit\":\"500.00\"")
        let snapshot = try await withStubbedHTTP(host: StubHost.devpass, body: body) {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_x").fetchSnapshot(now: devPassFixedNow)
        }
        #expect(snapshot.status.confidence == .measured)
        #expect(snapshot.currencyBasis == .keySpendCap)
        #expect(abs(try #require(snapshot.row1?.primaryFraction) - 412.3 / 500.0) < 0.0001)
    }

    @Test("a rejected key is reported as such")
    func rejectedKey() async throws {
        let snapshot = try await withStubbedHTTP(host: StubHost.devpass, status: 403, body: "{}") {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_bad").fetchSnapshot()
        }
        #expect(snapshot.status == .unavailable(.credentialRejected))
    }

    @Test("no key at all is 'not configured'")
    func noKey() async throws {
        let snapshot = try await DevPassQuotaProvider(apiKey: "").fetchSnapshot()
        #expect(snapshot.status == .unavailable(.notConfigured))
    }

    /// The exact body `/v1/key` returned for a freshly created Lite plan.
    /// Two things a hand-written fixture would have missed: the weekly reset is
    /// `null` until the first premium call, and `usage`/`limit` are "0"/null.
    @Test("a brand-new Lite plan still reads cleanly and draws no premium bar")
    func freshLitePlan() async throws {
        let body = """
        {"data":{"label":"Dev Plan API Key","usage":"0","limit":null,"devPlan":"lite",
          "devPlanCreditsUsed":"0","devPlanCreditsLimit":"87","devPlanCreditsRemaining":"87.00",
          "devPlanPremiumWeeklyLimit":"10.44","devPlanPremiumCreditsUsed":"0.00",
          "devPlanPremiumWeekResetsAt":null}}
        """
        let snapshot = try await withStubbedHTTP(host: StubHost.devpass, body: body) {
            try await DevPassQuotaProvider(apiKey: "llmgtwy_x").fetchSnapshot(now: devPassFixedNow)
        }

        #expect(snapshot.status == .measured(.none))
        #expect(snapshot.planName == "DevPass Lite")
        #expect(snapshot.consumptionFraction == 0)
        #expect(snapshot.row1?.label == "MO")
        #expect(snapshot.row1?.primaryFraction == 0)
        #expect(snapshot.resetsAt == DevPassQuotaProvider.pinnedMonthlyRenewal)
        #expect(snapshot.row1?.resetsAt == DevPassQuotaProvider.pinnedMonthlyRenewal)
    }

    @Test("plan tiers map to their marketed names", arguments: [
        ("lite", "DevPass Lite"), ("pro", "DevPass Pro"), ("max", "DevPass Max"),
    ])
    func planNames(raw: String, expected: String) {
        #expect(DevPassQuotaProvider.planDisplayName(raw) == expected)
    }

    @Test("'none' is a real answer, not a plan name")
    func noneIsNotAPlan() {
        #expect(DevPassQuotaProvider.planDisplayName("none") == nil)
        #expect(DevPassQuotaProvider.planDisplayName(nil) == nil)
    }
}

// MARK: - OpenCode Go

/// The regression this pins: a fully rate-limited account (every window
/// blocked, no window publishing a percent) used to fall through the
/// `measured.max()` guard to `.unavailable(.unsupported(...))` — rendering the
/// generic "No usage API" message and never letting the blocked-placeholder
/// rows this provider deliberately builds get drawn.
@Suite("OpenCodeGoProvider", .serialized)
struct OpenCodeGoProviderTests {

    @Test("the current API product controls the plan, including fully blocked subscriptions",
          arguments: ["go", "go-plus"], [false, true])
    func currentProduct(product: String, blocked: Bool) async throws {
        let window = blocked ? #"{"status":"rate-limited"}"# : #"{"status":"ok","percent":40}"#
        let renewal = product == "go-plus" ? "go" : "go-plus"
        let (snapshot, requests) = try await withRoutedHTTP(host: StubHost.opencode, routes: [
            "/zen/go/v1/usage": "{\"usage\":{\"monthly\":\(window)}}",
            "/console/api/go/status": "{\"product\":\"\(product)\",\"renewalProduct\":\"\(renewal)\"}"
        ]) {
            let snapshot = try await OpenCodeGoProvider(apiKey: "fixture-key").fetchSnapshot()
            return (snapshot, NewProviderStub.requests(host: StubHost.opencode))
        }
        let tier = product == "go-plus" ? "Go Plus" : "Go"
        #expect(snapshot.planName == "OpenCode \(tier)")
        #expect(snapshot.metric == .subscription(tierName: tier, renewalDate: nil))
        #expect(snapshot.row3?.isBlocked == blocked)
        #expect(snapshot.row3?.primaryFraction == (blocked ? nil : 0.4))
        #expect(snapshot.status.confidence == .measured)
        #expect(Set(requests.compactMap { $0.url?.path }) == ["/zen/go/v1/usage", "/console/api/go/status"])
        #expect(requests.count == 2)
        for request in requests {
            #expect(request.httpMethod == "GET")
            #expect(request.value(forHTTPHeaderField: "Authorization") == "Bearer fixture-key")
            #expect(request.url?.query == nil)
        }
    }

    @Test("a plan change is read on every fetch, with no remembered Plus assignment")
    func planChanges() async throws {
        let provider = OpenCodeGoProvider(apiKey: "fixture-key")
        for product in ["go-plus", "go", "go-plus"] {
            let snapshot = try await withRoutedHTTP(host: StubHost.opencode, routes: [
                "/zen/go/v1/usage": #"{"usage":{"weekly":{"percent":25}}}"#,
                "/console/api/go/status": "{\"product\":\"\(product)\"}"
            ]) { try await provider.fetchSnapshot() }
            #expect(snapshot.planName == (product == "go-plus" ? "OpenCode Go Plus" : "OpenCode Go"))
            #expect(snapshot.row2?.primaryFraction == 0.25)
        }
    }

    @Test("an unknown or failed plan lookup keeps the quota and publishes no plan",
          arguments: [
            (200, "{}"), (200, #"{"renewalProduct":"go-plus"}"#),
            (200, #"{"product":"future-plan"}"#), (200, #"{"product":null}"#),
            (200, #"{"product":42}"#),
            (200, "not JSON"), (401, #"{"product":"go-plus"}"#),
            (403, #"{"product":"go-plus"}"#), (429, #"{"product":"go-plus"}"#),
            (500, #"{"product":"go-plus"}"#)
          ])
    func unavailablePlan(testCase: (Int, String)) async throws {
        let (status, body) = testCase
        NewProviderStub.install(host: StubHost.opencode) { request in
            if request.url?.path == "/console/api/go/status" {
                return NewProviderStub.Stubbed(status: status, body: Data(body.utf8))
            }
            return NewProviderStub.Stubbed(status: 200,
                body: Data(#"{"usage":{"weekly":{"percent":25}}}"#.utf8))
        }
        defer { NewProviderStub.remove(host: StubHost.opencode) }
        let snapshot = try await QuotaHTTP.$session.withValue(NewProviderStub.makeSession()) {
            try await OpenCodeGoProvider(apiKey: "fixture-key").fetchSnapshot()
        }
        #expect(snapshot.planName == nil)
        #expect(snapshot.metric == .subscription(tierName: nil, renewalDate: nil))
        #expect(snapshot.status.confidence == .measured)
        #expect(snapshot.row2?.primaryFraction == 0.25)
        #expect(NewProviderStub.requests(host: StubHost.opencode).count == 2)
    }

    @Test("a successful Plus lookup cannot turn a failed quota response into a reading",
          arguments: [401, 403, 429, 500])
    func planCannotMaskQuotaFailure(status: Int) async throws {
        NewProviderStub.install(host: StubHost.opencode) { request in
            let isPlan = request.url?.path == "/console/api/go/status"
            return NewProviderStub.Stubbed(status: isPlan ? 200 : status,
                body: Data((isPlan ? #"{"product":"go-plus"}"#
                            : #"{"usage":{"weekly":{"percent":25}}}"#).utf8))
        }
        defer { NewProviderStub.remove(host: StubHost.opencode) }
        let snapshot = try await QuotaHTTP.$session.withValue(NewProviderStub.makeSession()) {
            try await OpenCodeGoProvider(apiKey: "fixture-key").fetchSnapshot()
        }
        #expect(snapshot.status.confidence == .unavailable)
        #expect(snapshot.consumptionFraction == nil)
        #expect(snapshot.planName == nil)
    }

    @Test("a fully rate-limited account renders blocked placeholders, not 'unsupported'")
    func fullyRateLimited() async throws {
        let body = #"""
        {"usage":{"rolling":{"status":"rate-limited"},
                  "weekly":{"status":"rate-limited"},
                  "monthly":{"status":"rate-limited"}}}
        """#
        let snapshot = try await withStubbedHTTP(host: StubHost.opencode, body: body) {
            try await OpenCodeGoProvider(apiKey: "k").fetchSnapshot()
        }

        // The reading is *measured*, never the generic unsupported path — a
        // blocked window is meaningful, not "OpenCode published nothing".
        #expect(snapshot.status.confidence == .measured)
        #expect(snapshot.status.urgency == .critical)
        // Each row is a blocked placeholder: flagged, with no invented percent.
        #expect(snapshot.row1?.isBlocked == true)
        #expect(snapshot.row1?.primaryFraction == nil)
        #expect(snapshot.row2?.isBlocked == true)
        #expect(snapshot.row2?.primaryFraction == nil)
        #expect(snapshot.row3?.isBlocked == true)
        #expect(snapshot.row3?.primaryFraction == nil)
        // The stub was actually exercised.
        #expect(NewProviderStub.lastRequest(host: StubHost.opencode) != nil)
    }
}

// MARK: - Command Code

@Suite("CommandCodeQuotaProvider", .serialized)
struct CommandCodeQuotaProviderTests {

    /// A fixed instant so no assertion depends on the wall clock. Its two
    /// window resets land exactly five hours and seven days later, which makes
    /// the pro-rata pace marker exactly zero for a freshly-opened window.
    private static let now = Date(timeIntervalSince1970: 1_767_225_600)

    /// The credits body as `cmd`'s `/usage` reads it. Every field is a
    /// parameter so a test can move one thing at a time. The default balance is
    /// 60 of Pro's documented $80, i.e. 25% used — the same as either window,
    /// so no test has to reason about two different numbers at once.
    private static func body(
        fiveHourUsed: String = "1.25", fiveHourCap: String = "5",
        weeklyUsed: String = "5", weeklyCap: String = "20",
        limited: String = "false", planId: String = "individual-pro-v1",
        monthly: String = "60", purchased: String = "0", free: String = "0",
        fiveHourReset: String = "1767243600000", weeklyReset: String = "1767830400000"
    ) -> String {
        """
        {
          "success": true,
          "credits": { "planId": "\(planId)", "monthlyCredits": \(monthly),
                       "purchasedCredits": \(purchased), "freeCredits": \(free) },
          "windowLimits": {
            "limited": \(limited),
            "fiveHour": { "used": \(fiveHourUsed), "cap": \(fiveHourCap), "resetAt": \(fiveHourReset) },
            "weekly":   { "used": \(weeklyUsed),  "cap": \(weeklyCap),  "resetAt": \(weeklyReset) }
          }
        }
        """
    }

    /// Parses a credits body and builds the snapshot at the fixed instant.
    private func snapshot(_ json: String) throws -> QuotaSnapshot {
        let response = try #require(
            CommandCodeQuotaProvider.decode(
                CommandCodeQuotaProvider.CreditsResponse.self, from: Data(json.utf8)))
        return CommandCodeQuotaProvider.snapshot(
            from: response, provider: CommandCodeQuotaProvider(), now: Self.now)
    }

    /// Routes `whoami` and `billing/credits` separately, so a test can fail one
    /// without the other.
    private func withCommandCode<T: Sendable>(
        creditsBody: String,
        creditsStatus: Int = 200,
        whoamiStatus: Int = 200,
        whoamiBody: String = #"{"org":{"id":"org-1"},"user":{"userName":"alice"}}"#,
        whoamiDelay: TimeInterval = 0,
        subscriptions: NewProviderStub.Stubbed = .init(status: 404, body: Data()),
        _ operation: @Sendable () async throws -> T
    ) async throws -> T {
        NewProviderStub.install(host: StubHost.commandcode) { request in
            let path = request.url?.path ?? ""
            if path.hasSuffix("/whoami") {
                if whoamiDelay > 0 { Thread.sleep(forTimeInterval: whoamiDelay) }
                return NewProviderStub.Stubbed(status: whoamiStatus, body: Data(whoamiBody.utf8))
            }
            if path.hasSuffix("/subscriptions") { return subscriptions }
            return NewProviderStub.Stubbed(status: creditsStatus, body: Data(creditsBody.utf8))
        }
        defer { NewProviderStub.remove(host: StubHost.commandcode) }
        let session = NewProviderStub.makeSession()
        defer { session.invalidateAndCancel() }
        return try await QuotaHTTP.$session.withValue(session) {
            try await operation()
        }
    }

    // MARK: Windows

    @Test("the two rolling windows are real, vendor-published measurements")
    func windows() throws {
        let snap = try snapshot(Self.body())

        #expect(snap.status.confidence == .measured)
        #expect(snap.row1?.label == "5H")
        #expect(snap.row1?.windowLength == QuotaWindow.fiveHours)
        #expect(abs(try #require(snap.row1?.primaryFraction) - 0.25) < 0.0001)
        #expect(snap.row1?.resetsAt == Date(timeIntervalSince1970: 1_767_243_600))

        #expect(snap.row2?.label == "WK")
        #expect(snap.row2?.windowLength == QuotaWindow.week)
        #expect(abs(try #require(snap.row2?.primaryFraction) - 0.25) < 0.0001)
        #expect(snap.row2?.resetsAt == Date(timeIntervalSince1970: 1_767_830_400))

        // Both windows opened at `now`, so no time has elapsed: pace at zero.
        #expect(snap.row1?.expectedPaceFraction == 0)
        #expect(snap.row2?.expectedPaceFraction == 0)
        // The longest window supplies the snapshot's turnover.
        #expect(snap.resetsAt == Date(timeIntervalSince1970: 1_767_830_400))
    }

    /// The credit gauge's denominator is the allowance Command Code publishes,
    /// not one we chose. Its numerator is the plan pool actually drawn down.
    @Test("the credit gauge uses the plan allowance Command Code publishes")
    func creditGaugeUsesPublishedAllowance() throws {
        let credits = try #require(try snapshot(Self.body()).row3)

        #expect(credits.label == "MO")
        // 60 left of Pro's documented $80 → 20 used.
        #expect(abs(try #require(credits.primaryFraction) - 0.25) < 0.0001)
        #expect(credits.usedText?.contains("20.00") == true)
        #expect(credits.usedText?.contains("80.00") == true)
    }

    @Test("documented plan allowances")
    func planAllowances() {
        #expect(CommandCodeQuotaProvider.planAllowance("individual-go") == 10)
        #expect(CommandCodeQuotaProvider.planAllowance("individual-goat") == 70)
        #expect(CommandCodeQuotaProvider.planAllowance("individual-pro") == 30)
        #expect(CommandCodeQuotaProvider.planAllowance("individual-pro-v1") == 80)
        #expect(CommandCodeQuotaProvider.planAllowance("individual-max") == 150)
        #expect(CommandCodeQuotaProvider.planAllowance("individual-ultra") == 300)
        #expect(CommandCodeQuotaProvider.planAllowance("Teams_Pro") == 40)
        #expect(CommandCodeQuotaProvider.planAllowance("mystery-tier") == nil)
        #expect(CommandCodeQuotaProvider.planAllowance(nil) == nil)
    }

    @Test("a half-spent GOAT plan reads 50% from its $70 allowance")
    func goatAllowance() throws {
        let credits = try #require(
            try snapshot(Self.body(planId: "individual-goat", monthly: "35")).row3)
        #expect(abs(try #require(credits.primaryFraction) - 0.5) < 0.0001)
    }

    /// The rule this provider must never break: an id we cannot price gets the
    /// balance and nothing else. If someone later widens the table carelessly,
    /// this is the test that has to stay honest.
    @Test("an unknown plan gets no gauge, only the balance — never a guessed denominator")
    func unknownPlanHasNoGauge() throws {
        let credits = try #require(
            try snapshot(Self.body(planId: "mystery-tier", monthly: "12.5")).row3)

        #expect(credits.primaryFraction == nil)
        #expect(credits.usedText?.contains("12.50") == true)
        #expect(credits.balanceCaption == nil)
        #expect(credits.balanceText == nil)
        #expect(credits.quantityUnit == "credits")
        // A text-only row must not count as spent.
        #expect(credits.primaryFractionForWorstBarRanking == -1)
    }

    @Test("a plan with no monthly credits is not given one")
    func providerPlanHasNoAllowance() throws {
        // Provider is pay-as-you-go — a real answer, not an unreadable id.
        #expect(CommandCodeQuotaProvider.planAllowance("individual-provider") == nil)
        let credits = try #require(try snapshot(Self.body(planId: "individual-provider")).row3)
        #expect(credits.primaryFraction == nil)
        #expect(credits.balanceCaption == nil)
    }

    @Test("purchased and free credits widen the denominator")
    func extrasWidenTheGauge() throws {
        // The plan pool is spent (monthly 0) but $50 of top-up credits remain
        // and are spendable: the gauge must not read as exhausted.
        let snap = try snapshot(Self.body(monthly: "0", purchased: "50"))
        let credits = try #require(snap.row3)

        #expect(abs(try #require(credits.primaryFraction) - 80.0 / 130.0) < 0.0001)
        #expect(snap.status == .measured(.none))
    }

    @Test("a window over its cap reads as fully spent, not as a negative or a crash")
    func overCap() throws {
        let snap = try snapshot(Self.body(weeklyUsed: "21", weeklyCap: "20"))

        #expect(snap.row2?.primaryFraction == 1.0)
        #expect(snap.status == .measured(.critical))
        #expect(snap.badgeText == "Exhausted")
    }

    /// Regression: 7 Dec 2026, "Blocked" on every Command Code window while the
    /// router served ~570 requests in three hours with no failure. The `cmd` CLI
    /// reads `windowLimits.limited` only to decide whether to draw its window
    /// meters (command-code 1.95.0); it is not a block verdict. Reading it as
    /// "a request would be declined now" made a usable account Blocked.
    @Test("'limited' is a meter-display flag: with calm windows it changes nothing")
    func limitedIsNotABlock() throws {
        let plain = try snapshot(Self.body())
        let limited = try snapshot(Self.body(limited: "true"))

        #expect(limited.status == .measured(.none))
        #expect(limited.badgeText == "75% left")
        #expect(!limited.isAccountBlocked)
        #expect(limited.accountBlockDatedByBarLabel == nil)
        #expect(limited.status == plain.status)
        #expect(limited.badgeText == plain.badgeText)
        #expect(limited.row1?.primaryFraction == plain.row1?.primaryFraction)
        #expect(limited.row2?.primaryFraction == plain.row2?.primaryFraction)
        #expect(limited.row3?.primaryFraction == plain.row3?.primaryFraction)
        #expect(limited.bars.allSatisfy { !$0.isBlocked })
    }

    @Test("a window that is really at its cap still reads as spent, with or without 'limited'")
    func spentWindowStaysSpent() throws {
        for flag in ["false", "true"] {
            let snap = try snapshot(Self.body(weeklyUsed: "20", weeklyCap: "20", limited: flag))
            #expect(snap.row2?.primaryFraction == 1.0)
            #expect(snap.status == .measured(.critical))
            #expect(snap.badgeText == "Exhausted")
            #expect(!snap.isAccountBlocked)
        }
    }

    @Test("'limited' alone, with no usage or credit rows, is not a reading")
    func limitedWithoutRows() throws {
        // The flag says nothing about what is spent: with no
        // figure behind it there is nothing to draw, and it must not render as
        // a healthy provider either.
        let response = try #require(
            CommandCodeQuotaProvider.decode(
                CommandCodeQuotaProvider.CreditsResponse.self,
                from: Data(#"{"windowLimits":{"limited":true}}"#.utf8)))
        let snap = CommandCodeQuotaProvider.snapshot(
            from: response, provider: CommandCodeQuotaProvider(), now: Self.now)

        #expect(snap.status == .unavailable(.badResponse))
        #expect(snap.row1 == nil && snap.row2 == nil && snap.row3 == nil)
    }

    @Test("a window with no positive cap draws no bar")
    func zeroCap() throws {
        let snap = try snapshot(Self.body(fiveHourCap: "0"))

        #expect(snap.row1 == nil)
        #expect(snap.row2 != nil)
        #expect(snap.status.confidence == .measured)
    }

    @Test("a window with a cap but no usage figure is skipped, not read as 0% used")
    func missingUsed() throws {
        // A published cap with no usage is an absent reading: drawing 0% would
        // claim "plenty left" for a window we know nothing about.
        let json = """
        {"windowLimits":{"fiveHour":{"cap":40,"resetAt":1767243600000},
                         "weekly":{"used":5,"cap":20,"resetAt":1767830400000}}}
        """
        let snap = try snapshot(json)

        #expect(snap.row1 == nil)
        #expect(snap.row2 != nil)
        #expect(snap.status.confidence == .measured)
    }

    @Test("urgency crosses at 80% and 95%")
    func urgencyThresholds() throws {
        func urgency(used: String, cap: String) throws -> Urgency {
            try snapshot(Self.body(weeklyUsed: used, weeklyCap: cap)).status.urgency
        }
        #expect(try urgency(used: "5", cap: "20") == .none)
        #expect(try urgency(used: "17", cap: "20") == .warning)
        #expect(try urgency(used: "19.5", cap: "20") == .critical)
    }

    // MARK: Parsing tolerance

    @Test("resetAt parses as epoch milliseconds, epoch seconds, or ISO 8601")
    func resetForms() throws {
        func reset(_ value: String) throws -> Date? {
            let json = #"{"windowLimits":{"fiveHour":{"used":1,"cap":2,"resetAt":\#(value)}}}"#
            return try snapshot(json).row1?.resetsAt
        }
        let expected = Date(timeIntervalSince1970: 1_767_243_600)
        #expect(try reset("1767243600000") == expected)                    // milliseconds
        #expect(try reset("1767243600") == expected)                       // seconds
        #expect(try reset("\"2026-01-01T05:00:00Z\"") == expected)         // ISO 8601
        // Fractional seconds survive, but `Date` is a Double: compare with a
        // tolerance rather than asserting bit-exact equality.
        let fractional = try #require(try reset("\"2026-01-01T05:00:00.189Z\""))
        #expect(abs(fractional.timeIntervalSince(expected) - 0.189) < 0.0001)
    }

    @Test("numeric-string fields decode the same as bare numbers")
    func numericStrings() throws {
        let snap = try snapshot(
            Self.body(fiveHourUsed: "\"1.25\"", fiveHourCap: "\"5\"",
                      monthly: "\"12.5\"", purchased: "\"4\"", free: "\"0.5\""))

        #expect(abs(try #require(snap.row1?.primaryFraction) - 0.25) < 0.0001)
        // 67.5 used of 84.5 (Pro's $80 plus $4 purchased and $0.50 free).
        #expect(abs(try #require(snap.row3?.primaryFraction) - 67.5 / 84.5) < 0.0001)
        #expect(snap.row3?.usedText?.contains("67.50") == true)
        #expect(snap.row3?.usedText?.contains("84.50") == true)
    }

    @Test("a data envelope is unwrapped")
    func envelope() throws {
        let snap = try snapshot("{ \"data\": \(Self.body()) }")

        #expect(snap.row2 != nil)
        #expect(snap.row3 != nil)
        #expect(snap.status.confidence == .measured)
    }

    @Test("a pay-as-you-go account with no windows still reports its balance")
    func creditsOnly() throws {
        let snap = try snapshot(#"{"credits":{"monthlyCredits":3,"purchasedCredits":0,"freeCredits":0}}"#)

        #expect(snap.status.confidence == .measured)
        #expect(snap.row1 == nil)
        #expect(snap.row2 == nil)
        #expect(snap.row3?.primaryFraction == nil)
        #expect(snap.row3?.usedText?.contains("3.00") == true)
        #expect(snap.row3?.balanceCaption == nil)
        #expect(snap.row3?.quantityUnit == "credits")
    }

    @Test("a zero remaining balance has detail without a visible currency caption")
    func creditsOnlyAtZero() throws {
        let snap = try snapshot(#"{"credits":{"monthlyCredits":0,"purchasedCredits":0,"freeCredits":0}}"#)
        #expect(snap.row3?.usedText == "No credits left")
        #expect(snap.row3?.balanceCaption == nil)
        #expect(snap.row3?.primaryFraction == nil)
    }

    @Test("a payload publishing no figure at all is not rendered as healthy")
    func emptyPayload() throws {
        let snap = try snapshot("{}")

        #expect(snap.status == .unavailable(.badResponse))
        #expect(snap.row1 == nil && snap.row2 == nil && snap.row3 == nil)
    }

    @Test("plan ids map to marketed names, longest prefix first")
    func planNames() {
        #expect(CommandCodeQuotaProvider.planDisplayName("individual-provider") == "Provider")
        #expect(CommandCodeQuotaProvider.planDisplayName("individual-pro-v1") == "Pro")
        #expect(CommandCodeQuotaProvider.planDisplayName("individual-pro") == "Pro")
        #expect(CommandCodeQuotaProvider.planDisplayName("individual-goat") == "GOAT")
        #expect(CommandCodeQuotaProvider.planDisplayName("individual-go") == "Go")
        #expect(CommandCodeQuotaProvider.planDisplayName("Teams_Pro") == "Team Pro")
    }

    @Test("an unknown or absent plan id is given no name")
    func unknownPlan() throws {
        #expect(CommandCodeQuotaProvider.planDisplayName("mystery-tier") == nil)
        #expect(CommandCodeQuotaProvider.planDisplayName(nil) == nil)
        #expect(CommandCodeQuotaProvider.planDisplayName("  ") == nil)
        #expect(try snapshot(Self.body(planId: "mystery-tier")).planName == nil)
        #expect(try snapshot(Self.body(planId: "mystery-tier")).metric == .subscription(tierName: nil, renewalDate: nil))
        #expect(try snapshot(Self.body(planId: "individual-go")).planName == "Go")
        #expect(try snapshot(Self.body(planId: "individual-go")).metric == .subscription(tierName: "Go", renewalDate: nil))
    }

    // MARK: HTTP plumbing

    @Test("a 401 is a rejected credential with no rows")
    func rejected() async throws {
        let snap = try await withCommandCode(creditsBody: "{}", creditsStatus: 401) {
            try await CommandCodeQuotaProvider(apiKey: "user_bad").fetchSnapshot()
        }

        #expect(snap.status == .unavailable(.credentialRejected))
        #expect(snap.row1 == nil && snap.row2 == nil && snap.row3 == nil)
    }

    @Test("a 403 is also reported as a rejected credential")
    func forbidden() async throws {
        let snap = try await withCommandCode(creditsBody: "{}", creditsStatus: 403) {
            try await CommandCodeQuotaProvider(apiKey: "user_bad").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.credentialRejected))
    }

    @Test("a 429 is a rate limit, not a fabricated calm reading")
    func throttled() async throws {
        let snap = try await withCommandCode(creditsBody: "{}", creditsStatus: 429) {
            try await CommandCodeQuotaProvider(apiKey: "user_ok").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.rateLimited(retryAfter: nil)))
    }

    @Test("a 2xx body that is not a JSON object is a bad response")
    func notJSON() async throws {
        let snap = try await withCommandCode(creditsBody: "not json") {
            try await CommandCodeQuotaProvider(apiKey: "user_ok").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.badResponse))
    }

    @Test("whoami failing costs the org refinement, never the reading")
    func whoamiFailure() async throws {
        let snap = try await withCommandCode(creditsBody: Self.body(), whoamiStatus: 500) {
            try await CommandCodeQuotaProvider(apiKey: "user_ok").fetchSnapshot()
        }

        #expect(snap.status.confidence == .measured)
        #expect(snap.row1 != nil)
    }

    @Test("the org id from whoami reaches the credits call, with the key in a header")
    func orgIdForwarded() async throws {
        let request = try await withCommandCode(creditsBody: Self.body()) {
            _ = try await CommandCodeQuotaProvider(apiKey: "user_ok").fetchSnapshot()
            return try #require(NewProviderStub.requests(host: StubHost.commandcode)
                .first { $0.url?.path.hasSuffix("/alpha/billing/credits") == true })
        }

        #expect(request.url?.path.hasSuffix("/alpha/billing/credits") == true)
        #expect(request.url?.query == "orgId=org-1")
        // The credential rides in the header, never the URL.
        #expect(request.value(forHTTPHeaderField: "Authorization") == "Bearer user_ok")
        #expect(request.url?.query?.contains("user_ok") != true)
    }

    private static func subscriptions(_ planID: String, status: String = "active") -> Data {
        Data(#"{"data":{"planId":"\#(planID)","status":"\#(status)","currentPeriodStart":"2099-11-04T23:22:43.000Z","currentPeriodEnd":"2099-12-04T23:22:43.000Z"}}"#.utf8)
    }

    @Test("the GOAT subscription supplies the plan, fraction and reset when the credits omit a plan")
    func subscriptionSuppliesGoat() async throws {
        try await withCommandCode(
            creditsBody: #"{"credits":{"monthlyCredits":0.0506,"purchasedCredits":0,"freeCredits":0}}"#,
            subscriptions: .init(status: 200, body: Self.subscriptions("individual-goat"))
        ) {
            let snap = try await CommandCodeQuotaProvider(apiKey: "user_ok").fetchSnapshot()
            let month = try #require(snap.row3)
            #expect(snap.planName == "GOAT")
            #expect(abs(try #require(month.primaryFraction) - 0.9992771428571429) < 1e-9)
            #expect(month.resetsAt == ISO8601DateFormatter().date(from: "2099-12-04T23:22:43Z"))
            #expect(month.windowLength == TimeInterval(30 * 86_400))
            let request = try #require(NewProviderStub.requests(host: StubHost.commandcode)
                .first { $0.url?.path.hasSuffix("/subscriptions") == true })
            #expect(request.url?.query == "orgId=org-1")
            #expect(request.value(forHTTPHeaderField: "Authorization") == "Bearer user_ok")
        }
    }

    @Test(arguments: [
        #"{"monthlyCredits":1,"purchasedCredits":5,"freeCredits":0}"#,
        #"{"monthlyCredits":1,"purchasedCredits":0}"#,
        #"{"planId":"individual-pro","monthlyCredits":1,"purchasedCredits":0,"freeCredits":0}"#,
    ])
    func subscriptionResetRequiresMatchingPlanAndExplicitZeroTopUps(credits: String) async throws {
        try await withCommandCode(creditsBody: #"{"credits":\#(credits)}"#,
            subscriptions: .init(status: 200, body: Self.subscriptions("individual-goat"))
        ) {
            let snap = try await CommandCodeQuotaProvider(apiKey: "user_ok").fetchSnapshot()
            #expect(snap.planName == (credits.contains("planId") ? "Pro" : "GOAT"))
            let month = try #require(snap.row3)
            #expect(month.primaryFraction != nil)
            #expect(month.resetsAt == nil)
            #expect(month.windowLength == nil)
            #expect(month.expectedPaceFraction == nil)
        }
    }

    @Test(arguments: [401, 500, 200, 0])
    func subscriptionFailureKeepsCredits(status: Int) async throws {
        try await withCommandCode(creditsBody: #"{"credits":{"monthlyCredits":12.5}}"#,
            whoamiDelay: status == 0 ? 0.55 : 0,
            subscriptions: .init(status: status == 0 ? 200 : status, body: Data("not json".utf8),
                                 hangs: status == 0)
        ) {
            let manager = QuotaManager(cachePolicy: CachePolicy(cacheTTL: 0, backgroundRefreshInterval: 120,
                perProviderTimeout: 1, minPollInterval: 0),
                providerFactory: { [CommandCodeQuotaProvider(apiKey: "user_ok")] },
                displayPreferences: { ProviderDisplayPreferences() })
            let snap = try #require(await manager.forceRefresh()["commandcode"])
            #expect(snap.status.confidence == .measured)
            #expect(snap.planName == nil)
            #expect(snap.row3?.usedText?.contains("12.50") == true)
            #expect(NewProviderStub.requests(host: StubHost.commandcode)
                .contains { $0.url?.path.hasSuffix("/subscriptions") == true })
        }
    }

    @Test("a spent credit pool is a measured MO bar with its cycle reset, never an account block")
    func spentCreditPoolIsMeasuredNotBlocked() async throws {
        // GOAT with 0.0506 of its $70 left, the figure observed live. The pool
        // is spent and the bar says so with the published cycle end; `limited`
        // adds nothing and the account is not "Blocked".
        try await withCommandCode(
            creditsBody: Self.body(limited: "true", planId: "individual-goat", monthly: "0.0506"),
            subscriptions: .init(status: 200, body: Self.subscriptions("individual-goat"))
        ) {
            let snap = try await CommandCodeQuotaProvider(apiKey: "user_ok").fetchSnapshot()
            #expect(!snap.isAccountBlocked)
            #expect(snap.accountBlockDatedByBarLabel == nil)
            let month = try #require(snap.row3)
            #expect(try #require(month.primaryFraction) >= QuotaSnapshot.exhaustionThreshold)
            #expect(!month.isBlocked)
            #expect(month.resetsAt == ISO8601DateFormatter().date(from: "2099-12-04T23:22:43Z"))
        }
    }

    @Test("a live-shaped payload with 'limited' true and credits to spare is healthy end to end")
    func limitedWithCreditsToSpareIsHealthyEndToEnd() async throws {
        try await withCommandCode(
            creditsBody: Self.body(limited: "true", planId: "individual-goat", monthly: "35"),
            subscriptions: .init(status: 200, body: Self.subscriptions("individual-goat"))
        ) {
            let snap = try await CommandCodeQuotaProvider(apiKey: "user_ok").fetchSnapshot()
            #expect(snap.status == .measured(.none))
            #expect(!snap.isAccountBlocked)
            #expect(snap.bars.allSatisfy { !$0.isBlocked })
            #expect(snap.row3?.resetsAt != nil)
        }
    }

    @Test("one credential caches plans separately for two request scopes")
    func subscriptionCacheIsScoped() async throws {
        let provider = CommandCodeQuotaProvider(apiKey: "user_ok")
        let credits = #"{"credits":{"monthlyCredits":12.5}}"#
        try await withCommandCode(creditsBody: credits,
            subscriptions: .init(status: 200, body: Self.subscriptions("individual-goat"))
        ) {
            let snapshot = try await provider.fetchSnapshot()
            #expect(snapshot.planName == "GOAT")
        }
        try await withCommandCode(creditsBody: credits, whoamiBody: #"{"org":{"id":"org-2"}}"#,
            subscriptions: .init(status: 200, body: Self.subscriptions("individual-pro", status: "trialing"))
        ) {
            let snapshot = try await provider.fetchSnapshot()
            #expect(snapshot.planName == "Pro")
            #expect(NewProviderStub.requests(host: StubHost.commandcode).contains {
                $0.url?.path.hasSuffix("/subscriptions") == true && $0.url?.query == "orgId=org-2"
            })
        }
        try await withCommandCode(creditsBody: credits) {
            let snapshot = try await provider.fetchSnapshot()
            #expect(snapshot.planName == "GOAT")
            #expect(!NewProviderStub.requests(host: StubHost.commandcode)
                .contains { $0.url?.path.hasSuffix("/subscriptions") == true })
        }
    }

    @Test("no credential at all is 'not configured'")
    func noCredential() async throws {
        let snap = try await CommandCodeQuotaProvider(apiKey: "").fetchSnapshot()
        #expect(snap.status == .unavailable(.notConfigured))
    }
}

// MARK: - DeepSeek

/// The balance body `GET /user/balance` returns. Both balances are quoted
/// strings in the real API; the helper keeps them that way by default so the
/// tests exercise the string path unless one deliberately stops quoting them.
private func deepSeekBody(
    isAvailable: Bool = true,
    currency: String = "USD",
    total: String = "110.00",
    granted: String? = "10.00",
    toppedUp: String? = "100.00"
) -> String {
    var fields = ["\"currency\":\"\(currency)\"", "\"total_balance\":\"\(total)\""]
    if let granted { fields.append("\"granted_balance\":\"\(granted)\"") }
    if let toppedUp { fields.append("\"topped_up_balance\":\"\(toppedUp)\"") }
    return "{\"is_available\":\(isAvailable),\"balance_infos\":[{\(fields.joined(separator: ","))}]}"
}

@Suite("DeepSeekProvider", .serialized)
struct DeepSeekProviderTests {

    private static let fixedNow = Date(timeIntervalSince1970: 1_700_000_000)

    /// Parses a body and builds the snapshot at a fixed instant, so no
    /// assertion depends on the wall clock.
    private func snapshot(_ body: String) throws -> QuotaSnapshot {
        let response = try #require(DeepSeekProvider.parse(Data(body.utf8)))
        return DeepSeekProvider.snapshot(
            from: response, provider: DeepSeekProvider(), now: Self.fixedNow)
    }

    @Test("the balance body is a measured account-credit reading with no gauge")
    func liveBody() throws {
        let snap = try snapshot(deepSeekBody())

        #expect(snap.status.confidence == .measured)
        #expect(snap.status.urgency == .none)
        #expect(snap.currencyBasis == .accountCredit)
        // A balance has no denominator: no reset, no bars, no spend windows.
        #expect(snap.resetsAt == nil)
        #expect(snap.row1 == nil && snap.row2 == nil && snap.row3 == nil)
        #expect(snap.apiCredits.isEmpty)

        guard case .currency(let balance, let limit, let spent, let code) = snap.metric else {
            Issue.record("expected .currency, got \(snap.metric)")
            return
        }
        #expect(balance == Decimal(110))
        #expect(limit == nil)
        // DeepSeek publishes no spend figure: nil, never 0.
        #expect(spent == nil)
        #expect(code == "USD")
        #expect(snap.badgeText?.contains("110.00") == true)
        #expect(snap.auxiliaryInfo?.contains("granted") == true)
        #expect(snap.auxiliaryInfo?.contains("topped up") == true)
    }

    @Test("the account's own currency is carried verbatim")
    func cnyCurrency() throws {
        let snap = try snapshot(deepSeekBody(currency: "CNY", total: "88.00"))
        guard case .currency(_, _, _, let code) = snap.metric else {
            Issue.record("expected .currency, got \(snap.metric)")
            return
        }
        #expect(code == "CNY")
    }

    @Test("is_available false is critical, whatever the balance")
    func insufficientBalance() throws {
        let snap = try snapshot(deepSeekBody(isAvailable: false, total: "0.00"))
        #expect(snap.status == .measured(.critical))
        #expect(snap.badgeText == "Insufficient balance")
    }

    @Test("low USD balances cross into warning and critical")
    func usdBands() throws {
        #expect(try snapshot(deepSeekBody(total: "50.00")).status.urgency == .none)
        #expect(try snapshot(deepSeekBody(total: "3.00")).status.urgency == .warning)
        #expect(try snapshot(deepSeekBody(total: "0.50")).status.urgency == .critical)
    }

    @Test("CNY balances use their own floors, not the dollar ones")
    func cnyBands() throws {
        #expect(try snapshot(deepSeekBody(currency: "CNY", total: "88.00")).status.urgency == .none)
        #expect(try snapshot(deepSeekBody(currency: "CNY", total: "20.00")).status.urgency == .warning)
        #expect(try snapshot(deepSeekBody(currency: "CNY", total: "5.00")).status.urgency == .critical)
    }

    /// The invariant: a currency we have no band for is not judged against a
    /// guessed dollar threshold. Only the vendor's own flag may say "critical".
    @Test("an unknown currency is judged by is_available alone, never a guessed threshold")
    func unknownCurrency() throws {
        #expect(try snapshot(deepSeekBody(currency: "EUR", total: "0.01")).status.urgency == .none)
        let unavailable = try snapshot(deepSeekBody(isAvailable: false, currency: "EUR", total: "0.01"))
        #expect(unavailable.status == .measured(.critical))
    }

    @Test("a bare JSON number decodes like a quoted decimal string")
    func bareNumbers() throws {
        let body = #"{"is_available":true,"balance_infos":[{"currency":"USD","total_balance":12.5}]}"#
        let snap = try snapshot(body)
        guard case .currency(let balance, _, _, _) = snap.metric else {
            Issue.record("expected .currency, got \(snap.metric)")
            return
        }
        #expect(balance == Decimal(12.5))
    }

    /// A normal account carries one entry, but a multi-currency body must not
    /// be merged into a single figure: the row is single-currency by design, so
    /// it takes the first entry verbatim. Pinned so that choice stays
    /// deliberate rather than an incidental `.first`.
    @Test("with more than one currency entry the first is used, never merged")
    func multipleCurrencyEntries() throws {
        let body = #"{"is_available":true,"balance_infos":[{"currency":"USD","total_balance":"42.00"},{"currency":"CNY","total_balance":"300.00"}]}"#
        guard case .currency(let balance, _, _, let code) = try snapshot(body).metric else {
            Issue.record("expected .currency")
            return
        }
        #expect(balance == Decimal(42))
        #expect(code == "USD")
    }

    @Test("an empty balance list is not rendered as a healthy zero")
    func emptyBalanceInfos() throws {
        #expect(try snapshot(#"{"is_available":false,"balance_infos":[]}"#)
            .status == .unavailable(.badResponse))
    }

    @Test("a missing currency or total is a bad response, not a blank row")
    func missingFields() throws {
        #expect(try snapshot(#"{"is_available":true,"balance_infos":[{"total_balance":"5.00"}]}"#)
            .status == .unavailable(.badResponse))
        #expect(try snapshot(#"{"is_available":true,"balance_infos":[{"currency":"USD"}]}"#)
            .status == .unavailable(.badResponse))
    }

    /// The critical band rests entirely on the vendor's own `is_available`
    /// flag, so an absent flag is a bad response — never silently defaulted to
    /// "available", which would publish health the vendor never stated.
    @Test("a body without is_available is not an assumed-healthy reading")
    func missingAvailabilityFlag() throws {
        #expect(try snapshot(#"{"balance_infos":[{"currency":"USD","total_balance":"500.00"}]}"#)
            .status == .unavailable(.badResponse))
        #expect(try snapshot(#"{"is_available":null,"balance_infos":[{"currency":"USD","total_balance":"500.00"}]}"#)
            .status == .unavailable(.badResponse))
    }

    @Test("a non-JSON body does not decode")
    func notJSON() {
        #expect(DeepSeekProvider.parse(Data("not json".utf8)) == nil)
    }

    // MARK: HTTP plumbing

    @Test("a 401 is a rejected credential")
    func rejected() async throws {
        let snap = try await withStubbedHTTP(host: StubHost.deepseek, status: 401, body: "{}") {
            try await DeepSeekProvider(apiKey: "sk-bad").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.credentialRejected))
    }

    @Test("a 429 is a rate limit, never a fabricated calm reading")
    func throttled() async throws {
        let snap = try await withStubbedHTTP(host: StubHost.deepseek, status: 429, body: "{}") {
            try await DeepSeekProvider(apiKey: "sk").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.rateLimited(retryAfter: nil)))
    }

    @Test("with no key the provider is 'not configured' and never hits the network")
    func noKey() async throws {
        let snap = try await DeepSeekProvider(apiKey: "").fetchSnapshot()
        #expect(snap.status == .unavailable(.notConfigured))
    }

    @Test("the key rides in the Authorization header, never the URL")
    func credentialInHeader() async throws {
        _ = try await withStubbedHTTP(host: StubHost.deepseek, body: deepSeekBody()) {
            try await DeepSeekProvider(apiKey: "sk-secret").fetchSnapshot()
        }
        let request = try #require(NewProviderStub.lastRequest(host: StubHost.deepseek))
        #expect(request.url?.path.hasSuffix("/user/balance") == true)
        #expect(request.value(forHTTPHeaderField: "Authorization") == "Bearer sk-secret")
        #expect(request.url?.absoluteString.contains("sk-secret") != true)
    }
}

// MARK: - Muse

/// The instant every Muse assertion is taken at, so none depends on the wall
/// clock. The body's reset times are expressed as offsets from it.
private let museNow = Date(timeIntervalSince1970: 1_700_000_000)

/// The body `POST /muse-code/key` returns, trimmed to the fields the provider
/// reads. `used_percent` is an integer percentage and `resets_at` is epoch
/// **seconds** in the real response — the CLI normalises it to milliseconds
/// for its own wire schema, so the provider must not assume milliseconds.
private func museBody(
    isActive: Bool = true,
    requirePayment: Bool = false,
    tierName: String = "Muse Code Power Usage",
    windowPercent: Int = 26,
    windowMins: Int = 300,
    windowReset: TimeInterval = 2.5 * 3600,
    weeklyPercent: Int = 8,
    weeklyReset: TimeInterval = 3 * 24 * 3600
) -> String {
    let windowResetsAt = Int(museNow.addingTimeInterval(windowReset).timeIntervalSince1970)
    let weeklyResetsAt = Int(museNow.addingTimeInterval(weeklyReset).timeIntervalSince1970)
    return """
    {"is_subs_active":\(isActive),"require_payment":\(requirePayment),\
    "subs_tier_name":"\(tierName)",\
    "subs_usage":{"tier":"27681631238169137",\
    "window":{"used_percent":\(windowPercent),"window_duration_mins":\(windowMins),"resets_at":\(windowResetsAt)},\
    "weekly":{"used_percent":\(weeklyPercent),"resets_at":\(weeklyResetsAt)}}}
    """
}

@Suite("MuseQuotaProvider", .serialized)
struct MuseQuotaProviderTests {

    private static let fixedNow = museNow

    /// Parses a body and builds the snapshot at a fixed instant.
    private func snapshot(_ body: String) throws -> QuotaSnapshot {
        let response = try #require(MuseQuotaProvider.parse(Data(body.utf8)))
        return MuseQuotaProvider.snapshot(
            from: response, provider: MuseQuotaProvider(), now: Self.fixedNow)
    }

    @Test("the mint body is a measured subscription with a 5H and a WK bar")
    func liveBody() throws {
        let snap = try snapshot(museBody())

        #expect(snap.status.confidence == .measured)
        #expect(snap.status.urgency == .none)
        #expect(snap.category == .aiSubscriptions)
        // The vendor's own tier label, verbatim.
        #expect(snap.planName == "Muse Code Power Usage")
        #expect(snap.row1?.label == "5H")
        #expect(snap.row2?.label == "WK")
        #expect(snap.row1?.primaryFraction == 0.26)
        #expect(snap.row2?.primaryFraction == 0.08)
        #expect(snap.badgeText == "74% left")
        // The reading is a snapshot of the account at fetch time.
        #expect(snap.resetsAt == snap.row2?.resetsAt)
    }

    /// `used_percent` is verbatim and may exceed 100: over quota stays over
    /// quota in the text, and the fill only reaches the end of the track.
    @Test("an over-quota window reads Exhausted, never a clamped, calm 100")
    func overCap() throws {
        let snap = try snapshot(museBody(windowPercent: 120))
        #expect(snap.row1?.primaryFraction == 1.0)
        #expect(snap.row1?.usedText == "120% used")
        #expect(snap.status == .measured(.critical))
        #expect(snap.badgeText == "Exhausted")
    }

    @Test("urgency bands follow the worst window")
    func urgencyBands() throws {
        #expect(try snapshot(museBody(windowPercent: 79, weeklyPercent: 10)).status.urgency == .none)
        #expect(try snapshot(museBody(windowPercent: 80, weeklyPercent: 10)).status.urgency == .warning)
        #expect(try snapshot(museBody(windowPercent: 95, weeklyPercent: 10)).status.urgency == .critical)
    }

    /// The vendor's own length drives the pace tick. Its absence draws no
    /// marker rather than assuming a five-hour window.
    @Test("the vendor's window length drives the pace marker")
    func windowDurationDrivesPace() throws {
        let paced = try snapshot(museBody(windowMins: 300, windowReset: 2.5 * 3600))
        #expect(paced.row1?.windowLength == QuotaWindow.fiveHours)
        #expect(paced.row1?.expectedPaceFraction == 0.5)

        let unpaced = try snapshot("""
        {"is_subs_active":true,"subs_usage":{"window":{"used_percent":26,"resets_at":1700009000}}}
        """)
        #expect(unpaced.row1?.windowLength == nil)
        #expect(unpaced.row1?.expectedPaceFraction == nil)
    }

    /// Epoch **seconds**, unlike the CLI's own millisecond schema. Both units
    /// must land on the same instant, or a countdown reads centuries out.
    @Test("reset seconds and milliseconds resolve to the same instant")
    func resetUnits() throws {
        let seconds = try snapshot(
            #"{"is_subs_active":true,"subs_usage":{"window":{"used_percent":10,"resets_at":1767243600}}}"#)
        #expect(seconds.row1?.resetsAt == Date(timeIntervalSince1970: 1_767_243_600))

        let millis = try snapshot(
            #"{"is_subs_active":true,"subs_usage":{"window":{"used_percent":10,"resets_at":1767243600000}}}"#)
        #expect(millis.row1?.resetsAt == Date(timeIntervalSince1970: 1_767_243_600))
    }

    /// A block with no percentage is omitted, never drawn at 0% — an empty bar
    /// reads as "plenty left" when the vendor published nothing at all.
    @Test("a window without a percentage is omitted, not drawn as empty")
    func missingPercent() throws {
        let snap = try snapshot("""
        {"is_subs_active":true,"subs_usage":{"weekly":{"used_percent":8,"resets_at":1700259200}}}
        """)
        #expect(snap.status.confidence == .measured)
        // The 5H block carried no figure, so nothing is drawn for it; the WK
        // row keeps its own position in the grid (matching CommandCode and
        // ClinePass, which leave the same gap).
        #expect(snap.row1 == nil)
        #expect(snap.row2?.label == "WK")
    }

    @Test("a body with no window at all is unsupported, never a healthy row")
    func noWindows() throws {
        #expect(try snapshot(#"{"is_subs_active":true,"subs_usage":{"tier":"1"}}"#)
            .status == .unavailable(.unsupported("Muse reported no usage window")))
    }

    @Test("a body with no usage payload is unsupported, not measured")
    func noUsage() throws {
        #expect(try snapshot(#"{"is_subs_active":true}"#)
            .status == .unavailable(.unsupported(MuseQuotaProvider.missingUsageMessage)))
    }

    @Test("an active live-schema mint without subs_usage publishes no quota")
    func activeMintWithoutUsage() async throws {
        // Allowlisted fields from the live response on 23 October 2026.
        // A plan and a minted key do not establish a quota percentage.
        let body = #"{"is_subs_active":true,"require_payment":false,"subs_tier_name":"Muse Code Power Usage"}"#
        let snap = try await withStubbedHTTP(host: StubHost.muse, body: body) {
            try await MuseQuotaProvider(apiKey: "test-oauth").fetchSnapshot()
        }
        #expect(NewProviderStub.lastRequest(host: StubHost.muse) != nil)
        #expect(snap.status == .unavailable(.unsupported(MuseQuotaProvider.missingUsageMessage)))
        #expect(snap.planName == "Muse Code Power Usage")
        #expect(snap.row1 == nil && snap.row2 == nil)
        #expect(snap.consumptionFraction == nil)
    }

    @Test("the missing live mint uses matching portal windows; a present mint stays primary")
    func missingMintUsesPortal() async throws {
        let missing = #"{"is_subs_active":true,"require_payment":false,"subs_tier_name":"Muse Code Power Usage","user_email":"person@example.com"}"#
        let portal = #"""
        {"email":"person@example.com","teams":[{"id":"42","name":"Chosen team"}],
        "subscription_quota":{"tier":"Muse Code Power Usage",
        "weekly_weighted_used":"35","weekly_weighted_limit":"100","weekly_resets_at":64000000000}}
        """#
        let snap = try await withStubbedHTTP(host: StubHost.muse, body: missing) {
            try await MuseQuotaProvider(apiKey: "test-oauth", portalRead: { email, plan, now in
                #expect(email == "person@example.com")
                #expect(plan == "Muse Code Power Usage")
                return try! JSONDecoder().decode(MusePortalPayload.self, from: Data(portal.utf8))
                    .read(email: email, plan: plan, teamID: "42", now: now)
            }).fetchSnapshot()
        }
        #expect(NewProviderStub.lastRequest(host: StubHost.muse) != nil)
        #expect(snap.status == .measured(.none))
        #expect(snap.row1 == nil)
        #expect(snap.row2?.primaryFraction == 0.35)
        #expect(snap.planName == "Muse Code Power Usage")
        #expect(snap.cliSource == "Muse CLI + selected portal team")

        for body in [museBody(), missing.replacingOccurrences(of: "true", with: "false"),
                     missing.replacingOccurrences(of: "\"require_payment\":false", with: "\"require_payment\":true")] {
            _ = try await withStubbedHTTP(host: StubHost.muse, body: body) {
                try await MuseQuotaProvider(apiKey: "test-oauth", portalRead: { _, _, _ in
                    Issue.record("Portal must not override a present mint or a disabled subscription")
                    return .unavailable("test")
                }).fetchSnapshot()
            }
            #expect(NewProviderStub.lastRequest(host: StubHost.muse) != nil)
        }
    }

    @Test("portal failures retain status, retry instant and published plan")
    func portalFailureKeepsItsReason() async throws {
        let missing = #"{"is_subs_active":true,"require_payment":false,"subs_tier_name":"Muse Code Power Usage","user_email":"person@example.com"}"#
        let retry = Date(timeIntervalSince1970: 1_800_000_030)
        for reason in [UnavailableReason.rateLimited(retryAfter: retry), .timedOut, .badResponse] {
            let snap = try await withStubbedHTTP(host: StubHost.muse, body: missing) {
                try await MuseQuotaProvider(apiKey: "test-oauth", portalRead: { _, _, _ in
                    .failure(reason)
                }).fetchSnapshot()
            }
            #expect(NewProviderStub.lastRequest(host: StubHost.muse) != nil)
            #expect(snap.status == .unavailable(reason))
            #expect(snap.planName == "Muse Code Power Usage")
            #expect(snap.row1 == nil && snap.row2 == nil && snap.consumptionFraction == nil)
        }
    }

    /// An inactive subscription must not render as a healthy 0%-used row: the
    /// vendor stated it cannot serve.
    @Test("a published payment requirement wins over active, inactive or absent activity flags",
          arguments: [#"{"is_subs_active":false,"require_payment":true}"#,
                      #"{"is_subs_active":true,"require_payment":true}"#,
                      #"{"require_payment":true}"#])
    func paymentRequired(body: String) throws {
        let snap = try snapshot(body)
        #expect(snap.status == .measured(.critical))
        #expect(snap.badgeText == "Payment required")
        #expect(snap.row1 == nil && snap.row2 == nil)
    }

    @Test("an inactive subscription without a payment flag is unsupported")
    func inactiveNoPayment() throws {
        #expect(try snapshot(#"{"is_subs_active":false,"require_payment":false}"#)
            .status == .unavailable(.unsupported("Muse reported no active subscription")))
    }

    /// An absent `is_subs_active` is unknown, not "active" — but it is not a
    /// reason to discard a usage payload the vendor did send.
    @Test("an absent activity flag does not by itself discard the reading")
    func absentActivityFlag() throws {
        let snap = try snapshot(museBody().replacingOccurrences(of: "\"is_subs_active\":true,", with: ""))
        #expect(snap.status.confidence == .measured)
    }

    @Test("a non-JSON body does not decode")
    func notJSON() {
        #expect(MuseQuotaProvider.parse(Data("not json".utf8)) == nil)
    }

    // MARK: HTTP plumbing

    @Test("the mint is a JSON POST carrying the token in a header, never the URL")
    func requestShape() async throws {
        _ = try await withStubbedHTTP(host: StubHost.muse, body: museBody()) {
            try await MuseQuotaProvider(apiKey: "dca-secret").fetchSnapshot()
        }
        // The stub was actually hit.
        let request = try #require(NewProviderStub.lastRequest(host: StubHost.muse))
        #expect(request.httpMethod == "POST")
        #expect(request.url?.path.hasSuffix("/muse-code/key") == true)
        #expect(request.value(forHTTPHeaderField: "Authorization") == "Bearer dca-secret")
        #expect(request.value(forHTTPHeaderField: "Content-Type") == "application/json")
        #expect(request.value(forHTTPHeaderField: "x-api-version") == "1.0.0")
        #expect(request.url?.absoluteString.contains("dca-secret") != true)
    }

    /// The endpoint requires a JSON body — an empty one is a 400 upstream. The
    /// stub answers 400 to an empty body, so a provider that stopped sending
    /// `{}` fails here as a bad read rather than passing silently.
    @Test("{} must go out, because an empty body is a 400 upstream")
    func bodyIsRequired() async throws {
        NewProviderStub.install(host: StubHost.muse) { request in
            let host = request.url?.host ?? ""
            let empty = (NewProviderStub.lastBody(host: host) ?? Data()).isEmpty
            return NewProviderStub.Stubbed(
                status: empty ? 400 : 200,
                body: Data((empty ? "{}" : museBody()).utf8))
        }
        defer { NewProviderStub.remove(host: StubHost.muse) }

        let snap = try await QuotaHTTP.$session.withValue(NewProviderStub.makeSession()) {
            try await MuseQuotaProvider(apiKey: "dca").fetchSnapshot()
        }
        #expect(snap.status.confidence == .measured)
        #expect(NewProviderStub.lastBody(host: StubHost.muse) == Data("{}".utf8))
    }

    @Test("a 401 is a rejected credential")
    func rejected() async throws {
        let snap = try await withStubbedHTTP(host: StubHost.muse, status: 401, body: "{}") {
            try await MuseQuotaProvider(apiKey: "dca-bad").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.credentialRejected))
    }

    /// A 429 keeps the vendor's own backoff: that instruction is what holds
    /// back the next automatic poll, so dropping it would poll straight back.
    @Test("a 429 keeps the vendor's Retry-After")
    func throttled() async throws {
        NewProviderStub.install(host: StubHost.muse) { _ in
            NewProviderStub.Stubbed(
                status: 429, body: Data("{}".utf8), headers: ["Retry-After": "30"])
        }
        defer { NewProviderStub.remove(host: StubHost.muse) }

        let snap = try await QuotaHTTP.$session.withValue(NewProviderStub.makeSession()) {
            try await MuseQuotaProvider(apiKey: "dca").fetchSnapshot()
        }
        guard case .rateLimited(let retryAfter) = snap.status.unavailableReason else {
            Issue.record("expected .rateLimited, got \(String(describing: snap.status.unavailableReason))")
            return
        }
        let date = try #require(retryAfter)
        #expect(abs(date.timeIntervalSinceNow - 30) < 10)
    }

    /// A 429 with no `Retry-After` is still a rate limit, with no instant.
    @Test("a 429 without a Retry-After carries no backoff")
    func throttledWithoutHeader() async throws {
        let snap = try await withStubbedHTTP(host: StubHost.muse, status: 429, body: "{}") {
            try await MuseQuotaProvider(apiKey: "dca").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.rateLimited(retryAfter: nil)))
    }

    @Test("a 400 is a bad response, not a fabricated calm reading")
    func emptyBody400() async throws {
        let snap = try await withStubbedHTTP(host: StubHost.muse, status: 400, body: "{}") {
            try await MuseQuotaProvider(apiKey: "dca").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.badResponse))
    }

    @Test("an unparseable 200 is a bad response, never a blank healthy row")
    func unparseableBody() async throws {
        let snap = try await withStubbedHTTP(host: StubHost.muse, body: "not json") {
            try await MuseQuotaProvider(apiKey: "dca").fetchSnapshot()
        }
        #expect(snap.status == .unavailable(.badResponse))
    }

    @Test("with no credential the provider is 'not configured' and never hits the network")
    func noKey() async throws {
        let snap = try await MuseQuotaProvider(apiKey: "").fetchSnapshot()
        #expect(snap.status == .unavailable(.notConfigured))
    }

    /// The only credential that can read this endpoint is the OAuth session
    /// token; the minted api_key in the same blob is rejected with 401.
    @Test("only the access_token field of the CLI blob is a credential")
    func accessTokenExtraction() {
        let blob = Data(#"{"secret_schema_version":1,"access_token":"dca:abc","api_key":"LLM|xyz"}"#.utf8)
        #expect(MuseQuotaProvider.accessToken(from: blob) == "dca:abc")
        #expect(MuseQuotaProvider.accessToken(from: Data(#"{"secret_schema_version":1,"api_key":"LLM|xyz"}"#.utf8)) == nil)
        #expect(MuseQuotaProvider.accessToken(from: Data(#"{"access_token":""}"#.utf8)) == nil)
        #expect(MuseQuotaProvider.accessToken(from: nil) == nil)
        #expect(MuseQuotaProvider.accessToken(from: Data("not json".utf8)) == nil)
    }
}
