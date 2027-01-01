package ca.amir.ptecore;

import android.Manifest;
import android.app.Activity;
import android.content.Intent;
import android.content.pm.PackageManager;
import android.media.AudioManager;
import android.net.Uri;
import android.os.Bundle;
import android.text.InputType;
import android.view.WindowManager;
import android.view.inputmethod.EditorInfo;
import android.view.inputmethod.InputConnection;
import android.content.Context;
import android.webkit.JavascriptInterface;
import android.webkit.PermissionRequest;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebSettings;
import android.webkit.WebView;
import java.io.OutputStream;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;
import org.json.JSONObject;

/** Hosts the bundled page (assets/index.html). The network is used only to download packs from GitHub. */
public class Main extends Activity {
    private WebView web;
    private Packs packs;
    private final ExecutorService worker = Executors.newSingleThreadExecutor();

    @Override
    protected void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().addFlags(WindowManager.LayoutParams.FLAG_KEEP_SCREEN_ON);
        setVolumeControlStream(AudioManager.STREAM_MUSIC);
        packs = new Packs(getNoBackupFilesDir());
        web = new PlainTyping(this);
        web.setBackgroundColor(0xffdfe6ec);
        WebSettings s = web.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setAllowFileAccess(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setTextZoom(100);
        web.addJavascriptInterface(new Bridge(), "Native");
        web.setWebChromeClient(new WebChromeClient() {
            @Override
            public void onPermissionRequest(final PermissionRequest r) {
                runOnUiThread(new Runnable() {
                    @Override
                    public void run() { askMicrophone(r); }
                });
            }
        });
        setContentView(web);
        web.loadUrl("file:///android_asset/index.html");
    }

    private String pending;

    @Override
    protected void onActivityResult(int request, int result, Intent data) {
        super.onActivityResult(request, result, data);
        if (request != 2) return;
        boolean ok = false;
        if (result == RESULT_OK && data != null && data.getData() != null && pending != null) {
            try (OutputStream out = getContentResolver().openOutputStream(data.getData())) { out.write(pending.getBytes("UTF-8")); ok = true; } catch (Exception e) { /* told below */ }
        }
        pending = null;
        tell("file", ok ? "done" : "failed", "");
    }

    private PermissionRequest waiting;
    private static final String[] MIC = {PermissionRequest.RESOURCE_AUDIO_CAPTURE};

    /** The page asks for the microphone when a speaking task starts. Nothing else is ever allowed. */
    private void askMicrophone(PermissionRequest r) {
        boolean audio = false;
        for (String x : r.getResources()) if (MIC[0].equals(x)) audio = true;
        if (!audio) { r.deny(); return; }
        if (checkSelfPermission(Manifest.permission.RECORD_AUDIO) == PackageManager.PERMISSION_GRANTED) { r.grant(MIC); return; }
        if (waiting != null) waiting.deny();
        waiting = r;
        requestPermissions(new String[]{Manifest.permission.RECORD_AUDIO}, 1);
    }

    @Override
    public void onRequestPermissionsResult(int code, String[] names, int[] results) {
        if (waiting == null) return;
        if (results.length > 0 && results[0] == PackageManager.PERMISSION_GRANTED) waiting.grant(MIC); else waiting.deny();
        waiting = null;
    }

    /** The exam has no autocorrect and no word suggestions, so the keyboard is asked not to use them here either. */
    private static class PlainTyping extends WebView {
        PlainTyping(Context c) { super(c); }

        @Override
        public InputConnection onCreateInputConnection(EditorInfo info) {
            InputConnection c = super.onCreateInputConnection(info);
            if ((info.inputType & InputType.TYPE_MASK_CLASS) == InputType.TYPE_CLASS_TEXT && (info.inputType & InputType.TYPE_MASK_VARIATION) != InputType.TYPE_TEXT_VARIATION_WEB_PASSWORD)
                info.inputType = InputType.TYPE_CLASS_TEXT | InputType.TYPE_TEXT_VARIATION_VISIBLE_PASSWORD | InputType.TYPE_TEXT_FLAG_NO_SUGGESTIONS | (info.inputType & InputType.TYPE_TEXT_FLAG_MULTI_LINE);
            return c;
        }
    }

    /** Tells the page how a job is going: state is "at", "done" or "failed". */
    private void tell(final String job, final String state, final Object value) {
        runOnUiThread(new Runnable() {
            @Override
            public void run() {
                if (!isDestroyed()) web.evaluateJavascript("onNative(" + JSONObject.quote(job) + "," + JSONObject.quote(state)
                        + "," + JSONObject.quote(String.valueOf(value)) + ")", null);
            }
        });
    }

    private class Bridge {
        @JavascriptInterface
        public String media() { return Uri.fromFile(packs.media) + "/"; }

        /** Opens a GitHub page in the phone's browser. */
        @JavascriptInterface
        public void open(String url) {
            if (!url.startsWith("https://github.com/")) return;
            try { startActivity(new Intent(Intent.ACTION_VIEW, Uri.parse(url)).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)); } catch (Exception e) { /* no browser */ }
        }

        /** Sends the progress to pc.py on the user's computer and gives the page its answer. */
        @JavascriptInterface
        public void pc(final String address, final String code, final String body) {
            worker.execute(new Runnable() {
                @Override
                public void run() {
                    try {
                        String[] r = Packs.post(address, code, body);
                        tell("pc", "done", new JSONObject().put("status", Integer.parseInt(r[0])).put("body", r[1]));
                    } catch (Exception e) { tell("pc", "failed", e.getMessage()); }
                }
            });
        }

        /** Asks where to save a text file. */
        @JavascriptInterface
        public void saveText(String name, String text) {
            pending = text;
            try {
                startActivityForResult(new Intent(Intent.ACTION_CREATE_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("text/plain").putExtra(Intent.EXTRA_TITLE, name), 2);
            } catch (Exception e) { tell("file", "failed", ""); }
        }

        @JavascriptInterface
        public String installed() { return packs.installed(); }

        @JavascriptInterface
        public String data() {
            try { return packs.savedData(); } catch (Exception e) { return ""; }
        }

        @JavascriptInterface
        public void refresh() {
            worker.execute(new Runnable() {
                @Override
                public void run() {
                    try { packs.fetchData(); tell("data", "done", ""); } catch (Exception e) { tell("data", "failed", e.getMessage()); }
                }
            });
        }

        @JavascriptInterface
        public void install(final String pack, final String sha) {
            worker.execute(new Runnable() {
                @Override
                public void run() {
                    try {
                        packs.install(pack, sha, new Packs.Progress() {
                            @Override
                            public void at(long done) { tell(pack, "at", done); }
                        });
                        tell(pack, "done", "");
                    } catch (Exception e) { tell(pack, "failed", e.getMessage()); }
                }
            });
        }

        @JavascriptInterface
        public void remove(String pack, String ids) { packs.remove(pack, ids); }
    }

    @Override
    protected void onPause() {
        web.evaluateJavascript("window.appPause&&appPause()", null);
        super.onPause();
    }

    @Override
    protected void onDestroy() {
        worker.shutdown();
        web.destroy();
        super.onDestroy();
    }

    @Override
    public void onBackPressed() {
        web.evaluateJavascript("window.appBack?appBack():false", new ValueCallback<String>() {
            @Override
            public void onReceiveValue(String handled) {
                if (!"true".equals(handled)) moveTaskToBack(true);
            }
        });
    }
}
