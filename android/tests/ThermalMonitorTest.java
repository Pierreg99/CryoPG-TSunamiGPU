package it.cryopg.gpulab;
public final class ThermalMonitorTest {
    private static void check(boolean value){if(!value)throw new AssertionError();}
    public static void main(String[] args){
        ThermalMonitor m=new ThermalMonitor();
        check(!m.start(-1));check(!m.start(3));check(m.start(0));check(!m.start(0));
        m.observe(3);m.observe(1);check(m.finish(1).equals("THERMAL_REVIEW_REQUIRED; peak=SEVERE"));
        check(m.start(1));m.observe(2);check(m.finish(0).equals("NO_UNSAFE_STATUS_OBSERVED; peak=MODERATE"));
        check(m.start(0));m.observe(-1);check(m.finish(0).startsWith("THERMAL_REVIEW_REQUIRED"));
        check(m.finish(0).equals("NOT_STARTED"));
        check(m.shouldCancel());check(m.start(0));check(!m.shouldCancel());m.observe(3);check(m.shouldCancel());m.observe(0);check(m.shouldCancel());m.finish(0);check(m.shouldCancel());
        java.util.concurrent.atomic.AtomicLong clock=new java.util.concurrent.atomic.AtomicLong(0);
        ThermalMonitor bounded=new ThermalMonitor(clock::get);
        check(bounded.start(0));clock.set(9_999_999_999L);check(!bounded.shouldCancel());
        clock.incrementAndGet();check(bounded.shouldCancel());bounded.observe(0);check(bounded.shouldCancel());
        check(bounded.finish(0).startsWith("THERMAL_REVIEW_REQUIRED"));
        check(bounded.start(0));check(!bounded.shouldCancel());bounded.finish(0);
        System.out.println("23 thermal monitor checks passed");
    }
}
