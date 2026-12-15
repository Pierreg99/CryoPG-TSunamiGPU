package it.cryopg.gpulab;
import android.app.Activity;
import android.os.Bundle;
import android.os.Build;
import android.os.PowerManager;
import android.content.pm.FeatureInfo;
import android.widget.*;
import android.view.View;
import java.util.concurrent.Executors;
import java.util.concurrent.ExecutorService;
public final class MainActivity extends Activity {
    private native String nativeProbe();
    private boolean shouldCancelNative(){
        monitor.observe(thermalStatus());
        return closed || !foreground || !monitoring || monitor.shouldCancel() || Thread.currentThread().isInterrupted();
    }
    private final ExecutorService worker=Executors.newSingleThreadExecutor();
    private volatile boolean closed=false;
    private volatile boolean foreground=false;
    private final ThermalMonitor monitor=new ThermalMonitor();
    private PowerManager thermalManager;
    private PowerManager.OnThermalStatusChangedListener thermalListener;
    private volatile boolean monitoring=false;
    private int thermalStatus() {
        if(Build.VERSION.SDK_INT < 29) return -1;
        PowerManager manager=getSystemService(PowerManager.class);
        try { return manager==null ? -1 : manager.getCurrentThermalStatus(); }
        catch(RuntimeException e) { return -1; }
    }
    @Override public void onCreate(Bundle b) {
        super.onCreate(b);
        LinearLayout layout=new LinearLayout(this); layout.setOrientation(LinearLayout.VERTICAL); layout.setPadding(24,24,24,24);
        layout.setFitsSystemWindows(true);
        TextView heading=new TextView(this); heading.setTextSize(22); heading.setText("CRYO GPU / OEM Diagnostics"); layout.addView(heading);
        TextView report=new TextView(this); report.setTextIsSelectable(true); report.setTextSize(15);
        Button run=new Button(this); run.setText("Run Vulkan queue check"); layout.addView(run);
        ScrollView scroll=new ScrollView(this); scroll.addView(report); layout.addView(scroll,new LinearLayout.LayoutParams(-1,0,1)); setContentView(layout);
        StringBuilder meta=new StringBuilder("Manufacturer: "+Build.MANUFACTURER+"\nOS build: "+Build.DISPLAY+"\nModel: "+Build.MODEL+"\nDevice: "+Build.DEVICE+"\nAndroid: "+Build.VERSION.RELEASE+"\nProfile: "+DeviceProfile.identify(Build.MANUFACTURER,Build.MODEL)+"\n");
        for(FeatureInfo f:getPackageManager().getSystemAvailableFeatures()) if(f.name!=null && f.name.startsWith("android.hardware.vulkan.")) meta.append(f.name).append(" version=0x").append(Integer.toHexString(f.version)).append('\n');
        meta.append("No root, network, driver installation or system changes.\n"); final String base=meta.toString(); report.setText(base);
        if(Build.VERSION.SDK_INT>=29){
            thermalManager=getSystemService(PowerManager.class);
            if(thermalManager!=null)try{
                thermalListener=monitor::observe;
                thermalManager.addThermalStatusListener(getMainExecutor(),thermalListener);monitoring=true;
            }catch(RuntimeException ignored){thermalListener=null;}
        }
        run.setOnClickListener(v->{ run.setEnabled(false); report.setText(base+"\nRunning…"); worker.execute(()->{
            int before=thermalStatus();
            String result;
            if(!foreground || !monitoring || !monitor.start(before)) result="Diagnostic refused: thermal monitoring unavailable or unsafe status";
            else try {System.loadLibrary("cryoprobe"); result=nativeProbe();} catch (LinkageError | RuntimeException e) {result="Probe unavailable: "+e.getClass().getSimpleName();}
            int after=thermalStatus();
            String thermalReport=monitor.finish(after);
            final String output="Thermal monitor: "+thermalReport+"\nThermal before: "+ThermalPolicy.label(before)+"\n"+result+"\nThermal after: "+ThermalPolicy.label(after)+"\nThermal status is not a GPU temperature; no sustained workload. Cooperative cancellation between driver calls (including 10-second diagnostic deadline); a blocked driver call cannot be interrupted."; runOnUiThread(()->{if(!closed){report.setText(base+"\n"+output);run.setEnabled(true);}});
        }); });
    }
    @Override protected void onStart(){super.onStart();foreground=true;}
    @Override protected void onStop(){foreground=false;monitor.observe(-1);super.onStop();}
    @Override protected void onDestroy(){closed=true;monitoring=false;if(Build.VERSION.SDK_INT>=29 && thermalManager!=null && thermalListener!=null)thermalManager.removeThermalStatusListener(thermalListener);worker.shutdownNow();super.onDestroy();}
}
