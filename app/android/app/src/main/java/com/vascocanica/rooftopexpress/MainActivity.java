package com.vascocanica.rooftopexpress;

import android.content.pm.ActivityInfo;
import android.content.res.Configuration;
import android.os.Bundle;
import androidx.activity.OnBackPressedCallback;
import com.getcapacitor.BridgeActivity;
import com.getcapacitor.ServerPath;
import java.io.File;

/** Ecrã do jogo. */
public class MainActivity extends BridgeActivity {

    @Override
    protected void onCreate(Bundle state) {
        registerPlugin(EntrarPlugin.class);
        registerPlugin(ComprasPlugin.class);
        registerPlugin(NovidadesPlugin.class);
        // se já houver uma versão mais nova do jogo guardada, abre essa
        File p = Novidades.pasta(this);
        if (p != null) bridgeBuilder.setServerPath(new ServerPath(ServerPath.PathType.BASE_PATH, p.getAbsolutePath()));
        super.onCreate(state);
        // telemóveis sempre de pé; tablets rodam
        if (getResources().getConfiguration().smallestScreenWidthDp < 600) setRequestedOrientation(ActivityInfo.SCREEN_ORIENTATION_PORTRAIT);
        // botão de voltar: o jogo decide; no menu principal, sai para o ecrã do telemóvel
        getOnBackPressedDispatcher().addCallback(this, new OnBackPressedCallback(true) {
            @Override
            public void handleOnBackPressed() {
                if (bridge == null || bridge.getWebView() == null) { moveTaskToBack(true); return; }
                bridge.getWebView().evaluateJavascript("!!(self.VOLTAR&&VOLTAR())", r -> { if (!"true".equals(r)) moveTaskToBack(true); });
            }
        });
        if (bridge != null) bridge.getWebView().addOnLayoutChangeListener((v, l, t, r, b, ol, ot, or, ob) -> { if (r - l != or - ol || b - t != ob - ot) tamanho(); });
    }

    @Override
    public void onConfigurationChanged(Configuration c) {
        super.onConfigurationChanged(c);
        tamanho();
    }

    /** Tablets e ecrãs grandes: diz à página o tamanho real, para ela aumentar os menus (função VP, no jogo). */
    private void tamanho() {
        if (bridge == null || bridge.getWebView() == null) return;
        float d = getResources().getDisplayMetrics().density;
        int w = Math.round(bridge.getWebView().getWidth() / d), h = Math.round(bridge.getWebView().getHeight() / d);
        if (w > 0 && h > 0) bridge.getWebView().evaluateJavascript("self.VP&&VP(" + w + "," + h + ")", null);
    }
}
