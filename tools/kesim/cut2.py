import sys, numpy as np, cv2, onnxruntime as ort, time
o=ort.SessionOptions(); o.intra_op_num_threads=2; o.enable_cpu_mem_arena=False; o.enable_mem_pattern=False
s=ort.InferenceSession('/home/claude/ai/dl/isnet.onnx',o,providers=['CPUExecutionProvider'])
def maske(bgr):
    h,w=bgr.shape[:2]
    x=cv2.resize(bgr,(1024,1024),interpolation=cv2.INTER_AREA)[:,:,::-1].astype(np.float32)/255.-0.5
    y=np.squeeze(s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0]); y=(y-y.min())/(y.max()-y.min()+1e-6)
    return cv2.resize(y,(w,h),interpolation=cv2.INTER_CUBIC).clip(0,1)
