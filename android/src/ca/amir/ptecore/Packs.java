package ca.amir.ptecore;

import java.io.ByteArrayOutputStream;
import java.io.File;
import java.io.FileInputStream;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.net.HttpURLConnection;
import java.net.URL;
import java.security.MessageDigest;
import java.util.zip.ZipEntry;
import java.util.zip.ZipInputStream;

/** Downloads audio packs from the project's GitHub repository and keeps them on the phone. Plain Java, no Android classes. */
class Packs {
    static final String BASE = "https://raw.githubusercontent.com/Amiri83/PTE-Core/packs/";
    private static final String PACK = "[a-z0-9-]{1,60}\\.zip";
    private static final String MEDIA = "[a-z0-9_]{1,40}\\.mp3";

    interface Progress { void at(long done); }

    private final File root;
    final File media;

    Packs(File root) {
        this.root = root;
        media = new File(root, "media");
        media.mkdirs();
    }

    /** Names of the packs on the phone, separated by commas. */
    synchronized String installed() {
        StringBuilder b = new StringBuilder();
        File[] all = root.listFiles();
        if (all != null) for (File f : all) if (f.getName().endsWith(".zip.ok")) {
            if (b.length() > 0) b.append(',');
            b.append(f.getName(), 0, f.getName().length() - 3);
        }
        return b.toString();
    }

    String savedData() throws IOException {
        File f = new File(root, "data.json");
        if (!f.exists()) return "";
        try (InputStream in = new FileInputStream(f)) {
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            copy(in, out, null, null);
            return out.toString("UTF-8");
        }
    }

    void fetchData() throws IOException {
        File tmp = new File(root, "data.tmp");
        get("data.json", tmp, null, null);
        rename(tmp, new File(root, "data.json"));
    }

    void install(String pack, String sha, Progress p) throws Exception {
        if (!pack.matches(PACK)) throw new IOException("bad pack name");
        File tmp = new File(root, "pack.tmp");
        try {
            MessageDigest md = MessageDigest.getInstance("SHA-256");
            get(pack, tmp, md, p);
            StringBuilder hex = new StringBuilder();
            for (byte x : md.digest()) hex.append(String.format("%02x", x));
            if (!hex.toString().equals(sha)) throw new IOException("the download was damaged");
            try (ZipInputStream z = new ZipInputStream(new FileInputStream(tmp))) {
                for (ZipEntry e; (e = z.getNextEntry()) != null; ) {
                    if (!e.getName().matches(MEDIA)) throw new IOException("bad file name");
                    File part = new File(media, e.getName() + ".part");
                    try (OutputStream out = new FileOutputStream(part)) { copy(z, out, null, null); }
                    rename(part, new File(media, e.getName()));
                }
            }
            new FileOutputStream(new File(root, pack + ".ok")).close();
        } finally {
            tmp.delete();
        }
    }

    /** Removes a pack; ids are the tests in it, separated by commas. */
    synchronized void remove(String pack, String ids) {
        if (!pack.matches(PACK)) return;
        new File(root, pack + ".ok").delete();
        File[] all = media.listFiles();
        if (all != null) for (File f : all) for (String id : ids.split(","))
            if (!id.isEmpty() && f.getName().startsWith(id + "_")) f.delete();
    }

    private static void get(String name, File to, MessageDigest md, Progress p) throws IOException {
        HttpURLConnection c = (HttpURLConnection) new URL(BASE + name).openConnection();
        c.setConnectTimeout(15000);
        c.setReadTimeout(20000);
        try {
            if (c.getResponseCode() != 200) throw new IOException("GitHub answered " + c.getResponseCode());
            try (InputStream in = c.getInputStream(); OutputStream out = new FileOutputStream(to)) { copy(in, out, md, p); }
        } finally {
            c.disconnect();
        }
    }

    /** Posts the progress to pc.py in the home network. Returns the status and the answer. */
    static String[] post(String address, String code, String body) throws IOException {
        if (!address.matches("[A-Za-z0-9_.-]{1,100}:[0-9]{2,5}") || !code.matches("[a-z0-9]{1,40}")) throw new IOException("bad address");
        HttpURLConnection c = (HttpURLConnection) new URL("http://" + address + "/api/sync").openConnection();
        c.setConnectTimeout(4000);
        c.setReadTimeout(20000);
        try {
            byte[] b = body.getBytes("UTF-8");
            c.setRequestMethod("POST");
            c.setDoOutput(true);
            c.setRequestProperty("X-Code", code);
            c.setRequestProperty("Content-Type", "application/json");
            c.setFixedLengthStreamingMode(b.length);
            try (OutputStream out = c.getOutputStream()) { out.write(b); }
            int status = c.getResponseCode();
            if (status != 200) return new String[]{String.valueOf(status), ""};
            ByteArrayOutputStream out = new ByteArrayOutputStream();
            try (InputStream in = c.getInputStream()) { copy(in, out, null, null); }
            return new String[]{"200", out.toString("UTF-8")};
        } finally {
            c.disconnect();
        }
    }

    private static void copy(InputStream in, OutputStream out, MessageDigest md, Progress p) throws IOException {
        byte[] b = new byte[65536];
        long done = 0, told = 0;
        for (int n; (n = in.read(b)) > 0; ) {
            out.write(b, 0, n);
            if (md != null) md.update(b, 0, n);
            done += n;
            if (p != null && done - told > 200000) { told = done; p.at(done); }
        }
    }

    private static void rename(File a, File b) throws IOException {
        if (!a.renameTo(b)) throw new IOException("could not save the file");
    }
}
