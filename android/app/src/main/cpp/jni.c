#include <jni.h>
#include "probe.h"
typedef struct {JNIEnv *env; jobject activity; jmethodID check;} CancelContext;
static int cancelled(void *opaque){
    CancelContext *c=opaque;
    jboolean value=(*c->env)->CallBooleanMethod(c->env,c->activity,c->check);
    if((*c->env)->ExceptionCheck(c->env)){(*c->env)->ExceptionClear(c->env);return 1;}
    return value==JNI_TRUE;
}
JNIEXPORT jstring JNICALL Java_it_cryopg_gpulab_MainActivity_nativeProbe(JNIEnv *env,jobject activity) {
    jclass cls=(*env)->GetObjectClass(env,activity);
    if(!cls)return NULL;
    jmethodID check=(*env)->GetMethodID(env,cls,"shouldCancelNative","()Z");
    (*env)->DeleteLocalRef(env,cls);
    if(!check)return NULL;
    CancelContext context={env,activity,check};char out[32768];cryo_probe_cancel(out,sizeof out,cancelled,&context);
    /* JNI NewStringUTF expects modified UTF-8; sanitize arbitrary driver-provided bytes. */
    for(char *p=out;*p;p++) if((unsigned char)*p>127) *p='?';
    return (*env)->NewStringUTF(env,out);
}
