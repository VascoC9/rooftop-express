import UIKit
import Capacitor
import AuthenticationServices
import CryptoKit
import StoreKit

class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
        guard let windowScene = scene as? UIWindowScene else { return }

        window = UIWindow(windowScene: windowScene)
        window?.rootViewController = GameViewController()
        window?.makeKeyAndVisible()

        SceneDelegateProxy.shared.scene(scene, willConnectTo: session, options: connectionOptions)
    }

    /// Às vezes o iPhone deixa a página convencida de que está escondida e ela para de desenhar e de tocar: volta a pô-la no ecrã.
    func sceneDidBecomeActive(_ scene: UIScene) {
        for t in [0.8, 3.0] {
            DispatchQueue.main.asyncAfter(deadline: .now() + t) { [weak self] in
                guard scene.activationState == .foregroundActive, let w = self?.window, let vc = w.rootViewController as? CAPBridgeViewController, vc.presentedViewController == nil else { return }
                vc.webView?.evaluateJavaScript("document.hidden") { r, _ in
                    guard r as? Bool == true, w.rootViewController === vc, vc.presentedViewController == nil else { return }
                    w.rootViewController = nil
                    w.rootViewController = vc
                }
            }
        }
    }

    func scene(_ scene: UIScene, openURLContexts URLContexts: Set<UIOpenURLContext>) {
        SceneDelegateProxy.shared.scene(scene, openURLContexts: URLContexts)
    }

    func scene(_ scene: UIScene, continue userActivity: NSUserActivity) {
        SceneDelegateProxy.shared.scene(scene, continue: userActivity)
    }
}

/// Ecrã do jogo: junta o login (Google numa janela segura do sistema, Apple com o botão nativo).
class GameViewController: CAPBridgeViewController {
    /// Se já houver uma versão mais nova do jogo guardada, abre essa.
    override func instanceDescriptor() -> InstanceDescriptor {
        #if DEBUG
        if let a = ProcessInfo.processInfo.arguments.first(where: { $0.hasPrefix("site:") }), let u = URL(string: String(a.dropFirst(5))) { Novidades.site = u }
        #endif
        let d = super.instanceDescriptor()
        if let p = Novidades.pasta() { d.appLocation = p }
        return d
    }

    override func capacitorDidLoad() {
        bridge?.registerPluginInstance(EntrarPlugin())
        bridge?.registerPluginInstance(ComprasPlugin())
        bridge?.registerPluginInstance(NovidadesPlugin())
        #if DEBUG
        verifica()
        #endif
    }

    /// iPad e ecrãs grandes: diz à página o tamanho real, para ela aumentar os menus (função VP, no jogo).
    override func viewDidLayoutSubviews() {
        super.viewDidLayoutSubviews()
        let b = view.bounds.size
        guard b.width > 0, b.height > 0 else { return }
        webView?.evaluateJavaScript("self.VP&&VP(\(Int(b.width)),\(Int(b.height)))")
    }

    #if DEBUG
    /// Só para as fotografias automáticas no GitHub: corre os passos dados no arranque.
    private func verifica() {
        if #available(iOS 16.0, *), ProcessInfo.processInfo.arguments.contains("deitar") {
            DispatchQueue.main.asyncAfter(deadline: .now() + 45) { [weak self] in
                self?.view.window?.windowScene?.requestGeometryUpdate(.iOS(interfaceOrientations: .landscapeRight)) { print("VERIFICA rodar", $0) }
            }
        }
        for (i, js) in ProcessInfo.processInfo.arguments.enumerated() where js.hasPrefix("js:") {
            DispatchQueue.main.asyncAfter(deadline: .now() + 12 + Double(i) * 5) { [weak self] in
                self?.bridge?.webView?.evaluateJavaScript(String(js.dropFirst(3))) { r, e in
                    print("VERIFICA", i, r ?? "-", (e as NSError?)?.userInfo["WKJavaScriptExceptionMessage"] ?? "")
                }
            }
        }
    }
    #endif
}

@objc(EntrarPlugin)
class EntrarPlugin: CAPPlugin, CAPBridgedPlugin, ASWebAuthenticationPresentationContextProviding, ASAuthorizationControllerDelegate, ASAuthorizationControllerPresentationContextProviding {
    let identifier = "EntrarPlugin"
    let jsName = "Entrar"
    let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "chave", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "janela", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "apple", returnType: CAPPluginReturnPromise)
    ]
    private var session: ASWebAuthenticationSession?
    private var appleCall: CAPPluginCall?
    private var appleController: ASAuthorizationController?

    /// Segredo aleatório de uma só utilização e o respetivo resumo.
    @objc func chave(_ call: CAPPluginCall) {
        let raw = SymmetricKey(size: .init(bitCount: 384)).withUnsafeBytes { url(Data($0)) }
        let hash = SHA256.hash(data: Data(raw.utf8))
        call.resolve(["segredo": raw, "resumo": url(Data(hash)), "hex": hash.map { String(format: "%02x", $0) }.joined()])
    }

    private func url(_ d: Data) -> String {
        d.base64EncodedString().replacingOccurrences(of: "+", with: "-").replacingOccurrences(of: "/", with: "_").replacingOccurrences(of: "=", with: "")
    }

    @objc func janela(_ call: CAPPluginCall) {
        guard let s = call.getString("url"), let u = URL(string: s), u.scheme == "https" else { return call.reject("url") }
        DispatchQueue.main.async {
            let w = ASWebAuthenticationSession(url: u, callbackURLScheme: "rooftopexpress") { back, error in
                self.session = nil
                if let back = back { call.resolve(["url": back.absoluteString]) } else {
                    call.reject("fechado", (error as? ASWebAuthenticationSessionError)?.code == .canceledLogin ? "cancel" : "erro")
                }
            }
            w.presentationContextProvider = self
            self.session = w
            if !w.start() { self.session = nil; call.reject("não abriu", "erro") }
        }
    }

    @objc func apple(_ call: CAPPluginCall) {
        guard let nonce = call.getString("nonce") else { return call.reject("nonce") }
        DispatchQueue.main.async {
            guard self.appleCall == nil else { return call.reject("a decorrer", "cancel") }
            let request = ASAuthorizationAppleIDProvider().createRequest()
            request.requestedScopes = []
            request.nonce = nonce
            let c = ASAuthorizationController(authorizationRequests: [request])
            c.delegate = self
            c.presentationContextProvider = self
            self.appleCall = call
            self.appleController = c
            c.performRequests()
        }
    }

    func authorizationController(controller: ASAuthorizationController, didCompleteWithAuthorization authorization: ASAuthorization) {
        if let d = (authorization.credential as? ASAuthorizationAppleIDCredential)?.identityToken, let t = String(data: d, encoding: .utf8) {
            appleCall?.resolve(["token": t])
        } else { appleCall?.reject("sem token", "erro") }
        appleCall = nil; appleController = nil
    }

    func authorizationController(controller: ASAuthorizationController, didCompleteWithError error: Error) {
        appleCall?.reject("fechado", (error as? ASAuthorizationError)?.code == .canceled ? "cancel" : "erro")
        appleCall = nil; appleController = nil
    }

    private var anchor: ASPresentationAnchor { bridge?.viewController?.view.window ?? ASPresentationAnchor() }
    func presentationAnchor(for session: ASWebAuthenticationSession) -> ASPresentationAnchor { anchor }
    func presentationAnchor(for controller: ASAuthorizationController) -> ASPresentationAnchor { anchor }
}

/// Compra única para tirar os anúncios. Quem manda é a Apple: o estado vem sempre das compras da conta dela.
@objc(ComprasPlugin)
class ComprasPlugin: CAPPlugin, CAPBridgedPlugin {
    let identifier = "ComprasPlugin"
    let jsName = "Compras"
    let pluginMethods: [CAPPluginMethod] = [
        CAPPluginMethod(name: "estado", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "preco", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "comprar", returnType: CAPPluginReturnPromise),
        CAPPluginMethod(name: "restaurar", returnType: CAPPluginReturnPromise)
    ]
    private let id = "com.vascocanica.rooftopexpress.semanuncios"
    private var updates: Task<Void, Never>?

    override func load() {
        // compras aprovadas mais tarde (pelos pais, por exemplo) e reembolsos
        updates = Task { [weak self] in
            for await r in Transaction.updates {
                if case .verified(let t) = r { await t.finish() }
                guard let self = self else { return }
                let paid = await self.paid()
                self.notifyListeners("mudou", data: ["paid": paid])
            }
        }
    }

    deinit { updates?.cancel() }

    private func paid() async -> Bool {
        for await r in Transaction.currentEntitlements {
            if case .verified(let t) = r, t.productID == id, t.revocationDate == nil { return true }
        }
        return false
    }

    @objc func estado(_ call: CAPPluginCall) {
        Task { call.resolve(["paid": await self.paid()]) }
    }

    @objc func preco(_ call: CAPPluginCall) {
        Task {
            do {
                guard let p = try await Product.products(for: [self.id]).first else { return call.reject("sem produto", "vazio") }
                call.resolve(["preco": p.displayPrice])
            } catch { call.reject("sem ligação", "erro") }
        }
    }

    @objc func comprar(_ call: CAPPluginCall) {
        Task { @MainActor in
            do {
                guard let p = try await Product.products(for: [self.id]).first else { return call.reject("sem produto", "vazio") }
                switch try await p.purchase() {
                case .success(.verified(let t)):
                    await t.finish()
                    call.resolve(["fim": "ok"])
                case .pending: call.resolve(["fim": "espera"])
                case .userCancelled: call.resolve(["fim": "cancel"])
                default: call.reject("não confirmada", "erro")
                }
            } catch { call.reject("falhou", "erro") }
        }
    }

    @objc func restaurar(_ call: CAPPluginCall) {
        Task {
            do { try await AppStore.sync() } catch StoreKitError.userCancelled { return call.reject("fechado", "cancel") } catch { return call.reject("falhou", "erro") }
            call.resolve(["paid": await self.paid()])
        }
    }
}
