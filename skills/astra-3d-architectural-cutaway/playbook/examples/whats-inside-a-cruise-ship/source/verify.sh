#!/bin/bash
set -euo pipefail
for file in film/*.mp4; do
  ffprobe -v error -show_entries stream=codec_name,width,height,pix_fmt,avg_frame_rate,duration,nb_frames,channels,sample_rate "$file"
  ffmpeg -xerror -v error -i "$file" -map 0:v -map 0:a -f null -
done
ffmpeg -v error -i film/Voyage.mp4 -vf 'scale=180:320,tblend=all_mode=difference,signalstats,metadata=print:key=lavfi.signalstats.YAVG:file=review/final-motion.txt' -f null -
python3 - <<'PY'
import json,struct,math
frames=[float(i.split('=')[1]) for i in open('review/final-motion.txt') if '=' in i]
assert len(frames)==719 and min(frames)>0
print(len(frames),'frame pairs, mean luma change range',min(frames),max(frames))
data=open('scene/Voyage.glb','rb').read()
magic,v,l,n,j=struct.unpack_from('<4sIII4s',data)
assert (magic,v,l,j)==(b'glTF',2,len(data),b'JSON')
g=json.loads(data[20:20+n])
assert len(data)==28+n+g['buffers'][0]['byteLength']
count=0
for mesh in g['meshes']:
    for prim in mesh['primitives']:
        pos=g['accessors'][prim['attributes']['POSITION']]
        ix=g['accessors'][prim['indices']]
        view=g['bufferViews'][ix['bufferView']]
        off=28+n+view['byteOffset']
        indices=memoryview(data)[off:off+view['byteLength']].cast('I')
        assert len(indices)==ix['count'] and max(indices)<pos['count']
        count+=len(indices)//3
        view=g['bufferViews'][pos['bufferView']]
        off=28+n+view['byteOffset']
        buf=memoryview(data)[off:off+view['byteLength']].cast('f')
        assert len(buf)==pos['count']*6 and all(map(math.isfinite,buf))
print(count,'triangles in',len(g['nodes']),'groups')
PY
