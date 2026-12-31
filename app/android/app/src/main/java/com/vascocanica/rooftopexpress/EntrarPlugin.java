package com.vascocanica.rooftopexpress;

import android.content.Intent;
import android.net.Uri;
import android.os.Handler;
import android.os.Looper;
import android.util.Base64;
import androidx.browser.customtabs.CustomTabsIntent;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import java.security.SecureRandom;

/** Login com Google numa janela segura do browser do telemóvel. */
@CapacitorPlugin(name = "Entrar")
public class EntrarPlugin extends Plugin {

    private final Handler mao = new Handler(Looper.getMainLooper());
    private PluginCall espera;
    private boolean saiu;

    /** Segredo aleatório de uma só utilização e o respetivo resumo. */
    @PluginMethod
    public void chave(PluginCall call) {
        try {
            byte[] b = new byte[48];
            new SecureRandom().nextBytes(b);
            String s = url(b);
            byte[] h = MessageDigest.getInstance("SHA-256").digest(s.getBytes(StandardCharsets.UTF_8));
            JSObject o = new JSObject();
            o.put("segredo", s);
            o.put("resumo", url(h));
            o.put("hex", Novidades.hex(h));
            call.resolve(o);
        } catch (Exception e) {
            call.reject("chave", "erro");
        }
    }

    private static String url(byte[] b) {
        return Base64.encodeToString(b, Base64.URL_SAFE | Base64.NO_PADDING | Base64.NO_WRAP);
    }

    @PluginMethod
    public void janela(PluginCall call) {
        String s = call.getString("url");
        Uri u = s == null ? null : Uri.parse(s);
        if (u == null || !"https".equals(u.getScheme())) { call.reject("url", "erro"); return; }
        mao.post(() -> {
            if (espera != null) espera.reject("fechado", "cancel");
            espera = call;
            saiu = false;
            try {
                new CustomTabsIntent.Builder().setShowTitle(true).build().launchUrl(getActivity(), u);
            } catch (Exception e) {
                espera = null;
                call.reject("não abriu", "erro");
            }
        });
    }

    /** Folha de partilha do telemóvel, para o convite aos amigos. */
    @PluginMethod
    public void partilhar(PluginCall call) {
        Intent i = new Intent(Intent.ACTION_SEND).setType("text/plain").putExtra(Intent.EXTRA_TEXT, call.getString("texto", ""));
        getActivity().startActivity(Intent.createChooser(i, null));
        call.resolve();
    }

    @Override
    protected void handleOnNewIntent(Intent i) {
        super.handleOnNewIntent(i);
        Uri u = i.getData();
        if (u == null || !"rooftopexpress".equals(u.getScheme()) || espera == null) return;
        PluginCall c = espera;
        espera = null;
        JSObject o = new JSObject();
        o.put("url", u.toString());
        c.resolve(o);
    }

    @Override
    protected void handleOnPause() {
        super.handleOnPause();
        if (espera != null) saiu = true;
    }

    /** Voltou ao jogo sem acabar o login: a janela foi fechada. */
    @Override
    protected void handleOnResume() {
        super.handleOnResume();
        if (espera == null || !saiu) return;
        PluginCall c = espera;
        mao.postDelayed(() -> { if (espera == c) { espera = null; c.reject("fechado", "cancel"); } }, 1200);
    }
}
