package it.cryopg.gpulab;
/** Tracks the worst observed Android status in a single diagnostic, not degrees Celsius. */
public final class ThermalMonitor {
    private boolean running, unsafe;
    private int peak;
    private long started;
    private final java.util.function.LongSupplier clock;
    private static final long LIMIT_NS=10_000_000_000L;
    public ThermalMonitor(){this(System::nanoTime);}
    ThermalMonitor(java.util.function.LongSupplier clock){this.clock=clock;}
    private boolean expired(){return clock.getAsLong()-started>=LIMIT_NS;}
    private void checkDeadline(){if(running && expired())unsafe=true;}

    public synchronized boolean start(int status) {
        if(running || !ThermalPolicy.permitsDiagnostic(status)) return false;
        running=true;unsafe=false;peak=status;started=clock.getAsLong();return true;
    }
    public synchronized void observe(int status) {
        if(!running)return;
        checkDeadline();
        if(!ThermalPolicy.permitsDiagnostic(status))unsafe=true;
        if(status>=0&&status<=6)peak=Math.max(peak,status);
    }
    public synchronized boolean shouldCancel(){checkDeadline();return !running || unsafe;}
    public synchronized String finish(int status) {
        if(!running)return "NOT_STARTED";
        observe(status);running=false;
        return (unsafe?"THERMAL_REVIEW_REQUIRED":"NO_UNSAFE_STATUS_OBSERVED")+"; peak="+ThermalPolicy.label(peak);
    }
}
