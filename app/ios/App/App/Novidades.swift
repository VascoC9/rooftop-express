import Capacitor
import CryptoKit
import Foundation

/// Versões novas do jogo sem passar por uma build: a app vai buscá-las ao site do jogo e usa-as na abertura seguinte.
/// Se uma versão nova não arrancar bem, volta sozinha à anterior.
enum Novidades {
    /// Sobe quando a página passar a precisar de alguma coisa nova na parte do iPhone.
    static let api = 1
    static var site = URL(string: "https://rooftop-express-2o4.pages.dev/app/")!
    private static let d = UserDefaults.standard
    /// Só a versão enviada para a App Store leva Loja=true (anúncios verdadeiros e o canal de todos).
    static var loja: Bool { Bundle.main.object(forInfoDictionaryKey: "Loja") as? Bool ?? false }
    static let base: URL = FileManager.default.urls(for: .libraryDirectory, in: .userDomainMask)[0].appendingPathComponent("NoCloud/jogo", isDirectory: true)
    static let deFabrica: Int = {
        guard let u = Bundle.main.url(forResource: "jogo", withExtension: "json", subdirectory: "public"), let b = try? Data(contentsOf: u),
              let j = try? JSONSerialization.jsonObject(with: b) as? [String: Any] else { return 0 }
        return j["n"] as? Int ?? 0
    }()
    /// Versão em uso; escolhida uma vez por abertura.
    static var emUso = deFabrica

    /// Pasta a usar nesta abertura, ou nil para a que veio com a app.
    static func pasta() -> URL? {
        let n = d.integer(forKey: "jogo.n"), p = base.appendingPathComponent(String(n), isDirectory: true)
        guard n > deFabrica, FileManager.default.fileExists(atPath: p.appendingPathComponent("index.html").path) else { return nil }
        if !d.bool(forKey: "jogo.ok") {
            let t = d.integer(forKey: "jogo.tent")
            if t >= 2 { d.set(n, forKey: "jogo.mau"); d.set(0, forKey: "jogo.n"); return nil }
            d.set(t + 1, forKey: "jogo.tent")
        }
        emUso = n
        return p
    }

    /// O jogo arrancou bem com esta versão.
    static func pronto() { if emUso != deFabrica { d.set(true, forKey: "jogo.ok") } }

    static func procurar() async -> Int? {
        do {
            let s = URLSession(configuration: .ephemeral)
            let (m, r) = try await s.data(from: site.appendingPathComponent("versao-\(loja ? "todos" : "teste").json"))
            guard certo(r), let j = try JSONSerialization.jsonObject(with: m) as? [String: Any], let n = j["n"] as? Int, let a = j["api"] as? Int,
                  let f = j["ficheiro"] as? String, let h = j["sha256"] as? String, f == "jogo-\(n).html",
                  a <= api, n > max(deFabrica, d.integer(forKey: "jogo.n")), n != d.integer(forKey: "jogo.mau") else { return nil }
            let (b, q) = try await s.data(from: site.appendingPathComponent(f))
            guard certo(q), b.count < 8_000_000, SHA256.hash(data: b).map({ String(format: "%02x", $0) }).joined() == h else { return nil }
            let p = base.appendingPathComponent(String(n), isDirectory: true), fm = FileManager.default
            try? fm.removeItem(at: p)
            try fm.createDirectory(at: p, withIntermediateDirectories: true)
            try b.write(to: p.appendingPathComponent("index.html"), options: .atomic)
            d.set(false, forKey: "jogo.ok"); d.set(0, forKey: "jogo.tent"); d.set(n, forKey: "jogo.n")
            for x in (try? fm.contentsOfDirectory(atPath: base.path)) ?? [] where x != String(n) && x != String(emUso) { try? fm.removeItem(at: base.appendingPathComponent(x)) }
            return n
        } catch { return nil }
    }

    /// Só aceita respostas vindas mesmo do site do jogo.
    private static func certo(_ r: URLResponse) -> Bool {
        if site.isFileURL { return true }
        return (r as? HTTPURLResponse)?.statusCode == 200 && r.url?.host == site.host && r.url?.scheme == "https"
    }
}

@objc(NovidadesPlugin)
class NovidadesPlugin: CAPPlugin, CAPBridgedPlugin {
    let identifier = "NovidadesPlugin"
    let jsName = "Novidades"
    let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "estado", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "pronto", returnType: CAPPluginReturnPromise)
    ]
    @objc func estado(_ call: CAPPluginCall) {
        call.resolve(["loja": Novidades.loja, "n": Novidades.emUso, "build": Bundle.main.object(forInfoDictionaryKey: "CFBundleVersion") as? String ?? ""])
    }
    /// O jogo diz que está a correr; a seguir procura-se uma versão nova para a próxima vez.
    @objc func pronto(_ call: CAPPluginCall) {
        Novidades.pronto()
        Task { let n = await Novidades.procurar(); call.resolve(["nova": n ?? 0]) }
    }
}
