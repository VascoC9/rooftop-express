package com.vascocanica.rooftopexpress;

import android.content.Context;
import android.content.SharedPreferences;
import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.nio.charset.StandardCharsets;
import java.security.MessageDigest;
import org.json.JSONObject;

/**
 * Versões novas do jogo sem passar por uma build: a app vai buscá-las ao site do jogo e usa-as na abertura seguinte.
 * Se uma versão nova não arrancar bem, volta sozinha à anterior.
 */
final class Novidades {

    /** Sobe quando a página passar a precisar de alguma coisa nova na parte do Android. */
    static final int API = 1;
    static final String CASA = "rooftop-express-2o4.pages.dev", SITE = "https://" + CASA + "/app/";
    /** Versão em uso; escolhida uma vez por abertura. */
    static long emUso = 0;
    private static long fabrica = -1;

    private Novidades() {}

    private static SharedPreferences d(Context c) { return c.getSharedPreferences("novidades", Context.MODE_PRIVATE); }

    static File base(Context c) { return new File(c.getNoBackupFilesDir(), "jogo"); }

    static long deFabrica(Context c) {
        if (fabrica < 0) try (InputStream i = c.getAssets().open("public/jogo.json")) {
            fabrica = new JSONObject(new String(tudo(i, 10_000), StandardCharsets.UTF_8)).getLong("n");
        } catch (Exception e) { fabrica = 0; }
        return fabrica;
    }

    /** Pasta a usar nesta abertura, ou null para a que veio com a app. */
    static File pasta(Context c) {
        SharedPreferences d = d(c);
        emUso = deFabrica(c);
        long n = d.getLong("n", 0);
        File p = new File(base(c), String.valueOf(n));
        if (n <= emUso || !new File(p, "index.html").isFile()) return null;
        if (!d.getBoolean("ok", false)) {
            int t = d.getInt("tent", 0);
            if (t >= 2) { d.edit().putLong("mau", n).putLong("n", 0).commit(); return null; }
            d.edit().putInt("tent", t + 1).commit();
        }
        emUso = n;
        return p;
    }

    /** O jogo arrancou bem com esta versão. */
    static void pronto(Context c) { if (emUso != deFabrica(c) && d(c).getLong("n", 0) == emUso) d(c).edit().putBoolean("ok", true).apply(); }

    static synchronized long procurar(Context c) {
        try {
            SharedPreferences d = d(c);
            JSONObject j = new JSONObject(new String(busca("versao-" + (BuildConfig.LOJA ? "todos" : "teste") + ".json", 10_000), StandardCharsets.UTF_8));
            long n = j.getLong("n");
            String f = j.getString("ficheiro");
            if (!f.equals("jogo-" + n + ".html") || j.getInt("api") > API || n <= Math.max(deFabrica(c), d.getLong("n", 0)) || n == d.getLong("mau", 0)) return 0;
            byte[] b = busca(f, 8_000_000);
            if (!hex(MessageDigest.getInstance("SHA-256").digest(b)).equals(j.getString("sha256"))) return 0;
            File p = new File(base(c), String.valueOf(n));
            apaga(p);
            if (!p.mkdirs()) return 0;
            File t = new File(p, "novo");
            try (FileOutputStream o = new FileOutputStream(t)) { o.write(b); o.getFD().sync(); }
            if (!t.renameTo(new File(p, "index.html"))) return 0;
            d.edit().putBoolean("ok", false).putInt("tent", 0).putLong("n", n).commit();
            File[] l = base(c).listFiles();
            if (l != null) for (File x : l) if (!x.getName().equals(String.valueOf(n)) && !x.getName().equals(String.valueOf(emUso))) apaga(x);
            return n;
        } catch (Exception e) { return 0; }
    }

    /** Só aceita respostas vindas mesmo do site do jogo. */
    private static byte[] busca(String f, int max) throws IOException {
        HttpURLConnection h = (HttpURLConnection) new URL(SITE + f).openConnection();
        h.setConnectTimeout(15000);
        h.setReadTimeout(30000);
        h.setUseCaches(false);
        try {
            if (h.getResponseCode() != 200 || !CASA.equals(h.getURL().getHost()) || !"https".equals(h.getURL().getProtocol())) throw new IOException("resposta");
            try (InputStream i = h.getInputStream()) { return tudo(i, max); }
        } finally { h.disconnect(); }
    }

    private static byte[] tudo(InputStream i, int max) throws IOException {
        ByteArrayOutputStream o = new ByteArrayOutputStream();
        byte[] b = new byte[16384];
        for (int k; (k = i.read(b)) > 0; ) { o.write(b, 0, k); if (o.size() > max) throw new IOException("grande"); }
        return o.toByteArray();
    }

    private static void apaga(File f) {
        File[] l = f.listFiles();
        if (l != null) for (File x : l) apaga(x);
        f.delete();
    }

    static String hex(byte[] b) {
        StringBuilder s = new StringBuilder();
        for (byte x : b) s.append(String.format("%02x", x));
        return s.toString();
    }
}
