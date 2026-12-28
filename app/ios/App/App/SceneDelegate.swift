import UIKit
import Capacitor
import AuthenticationServices
import CryptoKit

class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
        guard let windowScene = scene as? UIWindowScene else { return }

        window = UIWindow(windowScene: windowScene)
        window?.rootViewController = GameViewController()
        window?.makeKeyAndVisible()

        SceneDelegateProxy.shared.scene(scene, willConnectTo: session, options: connectionOptions)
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
    override func capacitorDidLoad() {
        bridge?.registerPluginInstance(EntrarPlugin())
        #if DEBUG
        verifica()
        #endif
    }

    #if DEBUG
    /// Só para as fotografias automáticas no GitHub: corre os passos dados no arranque.
    private func verifica() {
        for (i, js) in ProcessInfo.processInfo.arguments.enumerated() where js.hasPrefix("js:") {
            DispatchQueue.main.asyncAfter(deadline: .now() + 12 + Double(i) * 4) { [weak self] in
                self?.bridge?.webView?.evaluateJavaScript(String(js.dropFirst(3))) { r, e in
                    print("VERIFICA", i, r ?? "-", e?.localizedDescription ?? "")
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
