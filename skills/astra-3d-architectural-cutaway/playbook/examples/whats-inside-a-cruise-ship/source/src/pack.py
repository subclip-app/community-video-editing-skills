"""Pack indexed primitives into a self-contained glTF 2 exchange model."""
import sys, struct, json
src=sys.stdin.buffer
data=bytearray()
views,acc,materials,meshes,nodes=[],[],[],[],[]
mat_ids={}
names={}
def part(n, kind, target, stride=None):
    assert len(data)%4==0
    views.append(dict(buffer=0,byteOffset=len(data),byteLength=n,target=target))
    if stride: views[-1]['byteStride']=stride
    data.extend(src.read(n))
    return len(views)-1
def accessor(view,count,typ,offset=0,**extra):
    acc.append(dict(bufferView=view,byteOffset=offset,count=count,type=typ,
        componentType=5126 if typ=='VEC3' else 5125,**extra))
    return len(acc)-1
while line:=src.readline():
    name,col,m,n,k,*bbox=line.decode().strip().split(',')
    col,m,n,k=map(int,(col,m,n,k))
    if name not in names:
        names[name]=len(meshes)
        nodes.append(dict(name=name,mesh=len(meshes)))
        meshes.append(dict(name=name,primitives=[]))
    if (col,m) not in mat_ids:
        mat_ids[col,m]=len(materials)
        rgb=[((col>>j&255)/255)**2.2 for j in (16,8,0)]
        pbr=dict(baseColorFactor=rgb+[1],metallicFactor=.68 if m==3 else .08,
                 roughnessFactor=.21 if m in (2,3,4,6) else .63)
        materials.append(dict(name=f'{m}-{col:06X}',pbrMetallicRoughness=pbr,
                              doubleSided=True,emissiveFactor=rgb if m==5 else [0,0,0]))
    v=part(n*24,'vertex',34962,24)
    b=list(map(float,bbox))
    pos=accessor(v,n,'VEC3',min=b[:3],max=b[3:])
    norm=accessor(v,n,'VEC3',12)
    ix=accessor(part(k*4,'index',34963),k,'SCALAR')
    meshes[names[name]]['primitives'].append(dict(attributes=dict(POSITION=pos,NORMAL=norm),
        indices=ix,material=mat_ids[col,m]))
doc=dict(asset=dict(version='2.0',generator='Voyage'),scene=0,scenes=[dict(nodes=list(range(len(nodes))))],
         nodes=nodes,meshes=meshes,materials=materials,accessors=acc,bufferViews=views,buffers=[dict(byteLength=len(data))])
j=json.dumps(doc,allow_nan=False,separators=(',',':')).encode()
j+=b' '*(-len(j)%4)
assert nodes and len(data)%4==0
with open('scene/Voyage.glb','wb') as f:
    f.write(struct.pack('<4sIII4s',b'glTF',2,28+len(j)+len(data),len(j),b'JSON'))
    f.write(j)
    f.write(struct.pack('<I4s',len(data),b'BIN\0'))
    f.write(data)
print(len(nodes),'groups,',len(materials),'materials,',len(data),'bytes')
