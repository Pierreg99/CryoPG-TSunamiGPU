#include "probe.h"
#include <vulkan/vulkan.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdarg.h>
static void append(char *out, size_t cap, size_t *used, const char *fmt, ...) {
    if (*used >= cap-1) return;
    va_list ap; va_start(ap,fmt);
    int n=vsnprintf(out+*used,cap-*used,fmt,ap); va_end(ap);
    if(n>0) *used += (size_t)n < cap-*used ? (size_t)n : cap-*used-1;
}
static VkResult smoke(VkPhysicalDevice gpu) {
    uint32_t n=0; vkGetPhysicalDeviceQueueFamilyProperties(gpu,&n,NULL);
    if(!n || n>256) return VK_ERROR_INITIALIZATION_FAILED;
    VkQueueFamilyProperties *q=calloc(n,sizeof(*q));
    if(!q) return VK_ERROR_OUT_OF_HOST_MEMORY;
    vkGetPhysicalDeviceQueueFamilyProperties(gpu,&n,q);
    uint32_t idx=0; while(idx<n && (!q[idx].queueCount || !(q[idx].queueFlags & (VK_QUEUE_GRAPHICS_BIT|VK_QUEUE_COMPUTE_BIT)))) idx++;
    free(q); if(idx==n) return VK_ERROR_FEATURE_NOT_PRESENT;
    float priority=1.0f;
    VkDeviceQueueCreateInfo qi={.sType=VK_STRUCTURE_TYPE_DEVICE_QUEUE_CREATE_INFO,.queueFamilyIndex=idx,.queueCount=1,.pQueuePriorities=&priority};
    VkDeviceCreateInfo di={.sType=VK_STRUCTURE_TYPE_DEVICE_CREATE_INFO,.queueCreateInfoCount=1,.pQueueCreateInfos=&qi};
    VkDevice d; VkResult r=vkCreateDevice(gpu,&di,NULL,&d);
    if(r!=VK_SUCCESS) return r;
    /* Device and queue creation only: no dispatch, potentially unbounded wait, or rendering. */
    VkQueue queue=VK_NULL_HANDLE; vkGetDeviceQueue(d,idx,0,&queue);
    r=queue==VK_NULL_HANDLE?VK_ERROR_INITIALIZATION_FAILED:VK_SUCCESS;
    vkDestroyDevice(d,NULL); return r;
}
int cryo_probe_cancel(char *out,size_t cap,cryo_cancel_fn cancel,void *context) {
    if(!out || cap<2) return 4;
    out[0]=0; size_t used=0;
    if(cancel && cancel(context)){append(out,cap,&used,"CANCELLED before instance creation\n");return 6;}
    VkApplicationInfo app={.sType=VK_STRUCTURE_TYPE_APPLICATION_INFO,.pApplicationName="CryoPG probe",.apiVersion=VK_API_VERSION_1_0};
    VkInstanceCreateInfo ci={.sType=VK_STRUCTURE_TYPE_INSTANCE_CREATE_INFO,.pApplicationInfo=&app};
    VkInstance instance; VkResult r=vkCreateInstance(&ci,NULL,&instance);
    if(r!=VK_SUCCESS){append(out,cap,&used,"Instance failed: %d\n",r);return 2;}
    if(cancel && cancel(context)){append(out,cap,&used,"CANCELLED before enumeration\n");vkDestroyInstance(instance,NULL);return 6;}
    uint32_t n=0; r=vkEnumeratePhysicalDevices(instance,&n,NULL);
    if(r!=VK_SUCCESS || !n || n>256){append(out,cap,&used,"No usable device enumeration: %d count=%u\n",r,n);vkDestroyInstance(instance,NULL);return 3;}
    VkPhysicalDevice *devices=calloc(n,sizeof(*devices));
    if(!devices){vkDestroyInstance(instance,NULL);return 4;}
    r=vkEnumeratePhysicalDevices(instance,&n,devices); unsigned passed=0; int cancelled=0;
    if(r==VK_SUCCESS) for(uint32_t i=0;i<n;i++) {
        if(cancel && cancel(context)){cancelled=1;break;}
        VkPhysicalDeviceProperties p; vkGetPhysicalDeviceProperties(devices[i],&p);
        VkPhysicalDeviceMemoryProperties m; vkGetPhysicalDeviceMemoryProperties(devices[i],&m);
        if(cancel && cancel(context)){cancelled=1;break;}
        VkResult sr=smoke(devices[i]); passed+=sr==VK_SUCCESS;
        append(out,cap,&used,"vendor=%04x device=%04x type=%u api=%u.%u.%u driver=%u heaps=%u name=%.*s queue_create=%d\n",p.vendorID,p.deviceID,(unsigned)p.deviceType,VK_VERSION_MAJOR(p.apiVersion),VK_VERSION_MINOR(p.apiVersion),VK_VERSION_PATCH(p.apiVersion),p.driverVersion,m.memoryHeapCount,VK_MAX_PHYSICAL_DEVICE_NAME_SIZE,p.deviceName,sr);
    } else append(out,cap,&used,"Enumeration failed: %d\n",r);
    if(cancel && cancel(context))cancelled=1;
    if(cancelled)append(out,cap,&used,"CANCELLED at cooperative checkpoint; no diagnostic acceptance\n");
    append(out,cap,&used,"queue_creation_passed=%u/%u (not rendering or performance)\n",passed,n);
    free(devices);vkDestroyInstance(instance,NULL);return cancelled?6:passed?0:5;
}

int cryo_probe(char *out,size_t cap){return cryo_probe_cancel(out,cap,NULL,NULL);}
