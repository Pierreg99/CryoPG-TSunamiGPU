package it.cryopg.gpulab;
public final class ThermalTest {
    public static void main(String[] args) {
        for(int i=-1;i<=7;i++) if(ThermalPolicy.permitsDiagnostic(i)!=(i>=0 && i<3)) throw new AssertionError("thermal status "+i);
        if(!ThermalPolicy.label(3).equals("SEVERE") || !ThermalPolicy.label(-1).equals("UNKNOWN")) throw new AssertionError("labels");
        System.out.println("9 thermal gate cases + 2 label assertions passed");
    }
}
