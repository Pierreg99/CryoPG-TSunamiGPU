package it.cryopg.gpulab;
/** Android thermal status 0-6; unknown or severe and above fail closed. */
public final class ThermalPolicy {
    private ThermalPolicy() {}
    public static boolean permitsDiagnostic(int status) { return status >= 0 && status < 3; }
    public static String label(int status) {
        switch(status) {
            case 0: return "NONE"; case 1: return "LIGHT"; case 2: return "MODERATE";
            case 3: return "SEVERE"; case 4: return "CRITICAL"; case 5: return "EMERGENCY";
            case 6: return "SHUTDOWN"; default: return "UNKNOWN";
        }
    }
}
