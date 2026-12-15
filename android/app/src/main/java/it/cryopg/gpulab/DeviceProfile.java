package it.cryopg.gpulab;
import java.util.Locale;
final class DeviceProfile {
    static String identify(String manufacturer, String model) {
        String m=model.trim().toLowerCase(Locale.ROOT);
        String vendor=manufacturer.trim().toLowerCase(Locale.ROOT);
        if (!vendor.equals("xiaomi") && !vendor.equals("redmi")) return "Unknown / OEM only";
        if (m.equals("redmi note 12 pro 5g")) return "Redmi Note 12 Pro 5G — expected Mali-G68 MC4; PanVK research only";
        if (m.equals("xiaomi pad 7")) return "Xiaomi Pad 7 — expected Adreno 732; Turnip research only";
        return "Unknown / OEM only (verify exact model, SoC and GPU)";
    }
}
