package com.vascocanica.rooftopexpress;

import com.android.billingclient.api.AcknowledgePurchaseParams;
import com.android.billingclient.api.BillingClient;
import com.android.billingclient.api.BillingClient.BillingResponseCode;
import com.android.billingclient.api.BillingClientStateListener;
import com.android.billingclient.api.BillingFlowParams;
import com.android.billingclient.api.BillingResult;
import com.android.billingclient.api.PendingPurchasesParams;
import com.android.billingclient.api.ProductDetails;
import com.android.billingclient.api.Purchase;
import com.android.billingclient.api.PurchasesUpdatedListener;
import com.android.billingclient.api.QueryProductDetailsParams;
import com.android.billingclient.api.QueryPurchasesParams;
import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;
import java.util.Collections;
import java.util.List;

/** Compra única para tirar os anúncios. Quem manda é o Google Play: o estado vem sempre das compras da conta dele. */
@CapacitorPlugin(name = "Compras")
public class ComprasPlugin extends Plugin implements PurchasesUpdatedListener {

    private static final String ID = "com.vascocanica.rooftopexpress.semanuncios";
    private BillingClient loja;
    private PluginCall compra;

    private interface Fim { void fim(boolean ok); }
    private interface Tem { void tem(Boolean paga); }
    private interface Produto { void produto(ProductDetails p); }

    @Override
    public void load() {
        loja = BillingClient.newBuilder(getContext()).setListener(this)
            .enablePendingPurchases(PendingPurchasesParams.newBuilder().enableOneTimeProducts().build()).build();
    }

    @Override
    protected void handleOnDestroy() {
        loja.endConnection();
        super.handleOnDestroy();
    }

    /** Compras aprovadas mais tarde (pelos pais, por exemplo) aparecem quando se volta ao jogo. */
    @Override
    protected void handleOnResume() {
        super.handleOnResume();
        if (hasListeners("mudou")) ver(p -> { if (p != null) avisa(p); });
    }

    private void avisa(boolean paga) {
        JSObject o = new JSObject();
        o.put("paid", paga);
        notifyListeners("mudou", o);
    }

    private void ligar(Fim f) {
        if (loja.isReady()) { f.fim(true); return; }
        loja.startConnection(new BillingClientStateListener() {
            private boolean dito;
            @Override public void onBillingSetupFinished(BillingResult r) { if (!dito) { dito = true; f.fim(r.getResponseCode() == BillingResponseCode.OK); } }
            @Override public void onBillingServiceDisconnected() { if (!dito) { dito = true; f.fim(false); } }
        });
    }

    /** true ou false se o Google Play respondeu; null se não deu para saber. */
    private void ver(Tem t) {
        ligar(ok -> {
            if (!ok) { t.tem(null); return; }
            loja.queryPurchasesAsync(QueryPurchasesParams.newBuilder().setProductType(BillingClient.ProductType.INAPP).build(), (r, l) -> t.tem(r.getResponseCode() == BillingResponseCode.OK ? paga(l) : null));
        });
    }

    /** Sem confirmar a compra em 3 dias, a Google devolve o dinheiro sozinha. */
    private boolean paga(List<Purchase> l) {
        boolean sim = false;
        for (Purchase p : l) {
            if (!p.getProducts().contains(ID) || p.getPurchaseState() != Purchase.PurchaseState.PURCHASED) continue;
            sim = true;
            if (!p.isAcknowledged()) loja.acknowledgePurchase(AcknowledgePurchaseParams.newBuilder().setPurchaseToken(p.getPurchaseToken()).build(), r -> {});
        }
        return sim;
    }

    private void produto(Produto f) {
        ligar(ok -> {
            if (!ok) { f.produto(null); return; }
            QueryProductDetailsParams q = QueryProductDetailsParams.newBuilder().setProductList(Collections.singletonList(
                QueryProductDetailsParams.Product.newBuilder().setProductId(ID).setProductType(BillingClient.ProductType.INAPP).build())).build();
            loja.queryProductDetailsAsync(q, (r, z) -> {
                List<ProductDetails> l = z.getProductDetailsList();
                f.produto(r.getResponseCode() == BillingResponseCode.OK && !l.isEmpty() ? l.get(0) : null);
            });
        });
    }

    @PluginMethod
    public void estado(PluginCall call) {
        ver(p -> { if (p == null) { call.reject("sem ligação", "erro"); return; } JSObject o = new JSObject(); o.put("paid", p.booleanValue()); call.resolve(o); });
    }

    @PluginMethod
    public void restaurar(PluginCall call) { estado(call); }

    @PluginMethod
    public void preco(PluginCall call) {
        produto(p -> {
            ProductDetails.OneTimePurchaseOfferDetails o = p == null ? null : p.getOneTimePurchaseOfferDetails();
            if (o == null) { call.reject("sem produto", "vazio"); return; }
            JSObject j = new JSObject();
            j.put("preco", o.getFormattedPrice());
            call.resolve(j);
        });
    }

    @PluginMethod
    public void comprar(PluginCall call) {
        produto(p -> {
            if (p == null) { call.reject("sem produto", "vazio"); return; }
            getActivity().runOnUiThread(() -> {
                if (compra != null) { call.reject("a decorrer", "cancel"); return; }
                compra = call;
                BillingResult r = loja.launchBillingFlow(getActivity(), BillingFlowParams.newBuilder().setProductDetailsParamsList(Collections.singletonList(
                    BillingFlowParams.ProductDetailsParams.newBuilder().setProductDetails(p).build())).build());
                if (r.getResponseCode() != BillingResponseCode.OK && compra == call) onPurchasesUpdated(r, null);
            });
        });
    }

    @Override
    public void onPurchasesUpdated(BillingResult r, List<Purchase> l) {
        PluginCall c = compra;
        compra = null;
        int k = r.getResponseCode();
        if (k == BillingResponseCode.OK && l != null) {
            boolean sim = paga(l);
            if (c != null) fim(c, sim ? "ok" : "espera");
            else if (sim) avisa(true);
        } else if (c == null) return;
        else if (k == BillingResponseCode.USER_CANCELED) fim(c, "cancel");
        else if (k == BillingResponseCode.ITEM_ALREADY_OWNED) ver(p -> { if (p != null && p) fim(c, "ok"); else fim(c, "espera"); });
        else c.reject("falhou", "erro");
    }

    private static void fim(PluginCall c, String s) {
        JSObject o = new JSObject();
        o.put("fim", s);
        c.resolve(o);
    }
}
