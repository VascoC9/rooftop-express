package com.vascocanica.rooftopexpress;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

@CapacitorPlugin(name = "Novidades")
public class NovidadesPlugin extends Plugin {

    @PluginMethod
    public void estado(PluginCall call) {
        JSObject o = new JSObject();
        o.put("loja", BuildConfig.LOJA);
        o.put("n", Novidades.emUso);
        o.put("build", "A" + BuildConfig.VERSION_CODE);
        call.resolve(o);
    }

    /** O jogo diz que está a correr; a seguir procura-se uma versão nova para a próxima vez. */
    @PluginMethod
    public void pronto(PluginCall call) {
        Novidades.pronto(getContext());
        new Thread(() -> { JSObject o = new JSObject(); o.put("nova", Novidades.procurar(getContext())); call.resolve(o); }).start();
    }
}
