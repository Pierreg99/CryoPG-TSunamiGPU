package it.cryopg.gpulab;
public final class ProfileTest {
    public static void main(String[] args) {
        if(!DeviceProfile.identify("Xiaomi","Redmi Note 12 Pro 5G").contains("Mali-G68")) throw new AssertionError("Redmi");
        if(!DeviceProfile.identify("Xiaomi","Xiaomi Pad 7").contains("Adreno 732")) throw new AssertionError("Pad");
        if(!DeviceProfile.identify("Xiaomi","Xiaomi Pad 7 Pro").startsWith("Unknown")) throw new AssertionError("wrong variant");
        if(!DeviceProfile.identify("Other","Xiaomi Pad 7").startsWith("Unknown")) throw new AssertionError("wrong vendor");
        System.out.println("4 device-profile assertions passed");
    }
}
