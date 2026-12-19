#import <Metal/Metal.h>
#include <simd/simd.h>
#include <vector>
#include <cmath>
#include <cstdio>
#include <algorithm>
using namespace std;
using namespace simd;
using V=float3;
const V X={1,0,0},Y={0,1,0},Z={0,0,1};
#define pi shipPi
const float pi=M_PI;
float sat(float x){return std::clamp(x,0.f,1.f);}
float smooth(float a,float b,float x){x=sat((x-a)/(b-a));return x*x*(3-2*x);}
struct Uniform {V eye,right,up,fwd,sun,sx,sy; float time,open,fov,aspect,jx,jy,scale,unused;};
struct Vert {V p,n; uint32_t color; float mat,part,anim;};
struct Chunk{int start,count; V lo,hi;};
vector<Vert> vs;
vector<Chunk> chunks;
int start=0;
void splitShell(){
 // Split triangles which straddle the two sliding facade assemblies.
 size_t end=vs.size();
 for(size_t i=0;i<end;i+=3){
 if(vs[i].part==0)continue;
 float l=std::min({vs[i].p.x,vs[i+1].p.x,vs[i+2].p.x});
 float r=std::max({vs[i].p.x,vs[i+1].p.x,vs[i+2].p.x});
 if(l<0&&r>0){
 for(int k=0;k<3;k++){Vert v=vs[i+k];v.part=-1;vs.push_back(v);}
 }else if(r<=0)for(int k=0;k<3;k++)vs[i+k].part=-1;
 }
}
void flush(){
 int end=vs.size(); if(start==end)return;
 V lo=vs[start].p,hi=lo;
 for(int i=start;i<end;i++){lo=simd_min(lo,vs[i].p);hi=simd_max(hi,vs[i].p);}
 chunks.push_back({start,end-start,lo,hi});start=end;
}
struct Paint {unsigned c;float m;Paint(unsigned v,float t=0):c(v),m(t){}};
Paint white(0xfaf9f4),navy(0x102741,2),glass(0x1b4762,2),aqua(0x458899,2),gold(0xd39a50,3),steel(0x9eacb3,3),black(0x172330),teak(0xc99060,1),walnut(0x814631,1),marble(0xe7d9c5,4),warm(0xffcc80,5),led(0xe5faff,5),pool(0x0dd6e1,6),leather(0x137875,7),cream(0xf4e4cc,7),red(0xe24628),orange(0xff7419),yellow(0xffb415),engine(0x188b85,3);
float part=0,anim=0;
unsigned seed=73;
float rnd(){seed=seed*1664525+1013904223;return (seed>>8)/16777216.f;}
V dir(float a){return X*cosf(a)+Z*sinf(a);}
void pt(V p,V n,Paint c){vs.push_back({p,n,c.c,c.m,part,anim});}
void quad(V a,V b,V c,V d,Paint m,V n,V o,V p,V q){
 pt(a,n,m);pt(b,o,m);pt(c,p,m);pt(a,n,m);pt(c,p,m);pt(d,q,m);
}
void face(V a,V b,V c,V d,Paint m){
 V n=normalize(cross(b-a,d-a));quad(a,b,c,d,m,n,n,n,n);
}
void rect(V p,V u,V v,Paint c){face(p-u-v,p+u-v,p+u+v,p-u+v,c);}
void block(V p,V u,V v,V w,Paint c){
 u*=.5;v*=.5;w*=.5;
 rect(p+w,u,v,c);rect(p-w,v,u,c);rect(p+v,w,u,c);rect(p-v,u,w,c);rect(p+u,v,w,c);rect(p-u,w,v,c);
}
void box(float x,float y,float z,float a,float b,float d,Paint c){block(V{x,y,z},X*a,Y*b,Z*d,c);}
void rod(V a,V b,float r,Paint c,int k=10,float r2=-1){
 if(r2<0)r2=r;
 V n=normalize(b-a),u=normalize(cross(n,fabs(n.y)>.94?X:Y)),v=cross(n,u);
 V h=u;for(int i=1;i<=k;i++){
 float t=i*2*pi/k;V g=u*cosf(t)+v*sinf(t);
 quad(a+r*h,a+r*g,b+r2*g,b+r2*h,c,h,g,g,h);
 pt(a,-n,c);pt(a+g*r,-n,c);pt(a+h*r,-n,c);
 pt(b,n,c);pt(b+h*r2,n,c);pt(b+g*r2,n,c);h=g;}
}
void cyl(float x,float y,float z,float r,float h,Paint c,int k=16,float top=-1){rod(V{x,y,z},V{x,y+h,z},r,c,k,top);}
void oval(V p,V s,Paint c,int k=12,float power=1){
 auto f=[&](int i,int j){float b=pi*(float(j)/k-.5);V d=dir(i*pi/k)*cosf(b)+Y*sinf(b);
 V a=simd_abs(d),sign=simd_sign(d);
 auto pow3=[&](float e){return sign*V{powf(a.x,e),powf(a.y,e),powf(a.z,e)};};
 pt(p+s*pow3(power),normalize(pow3(2-power)/s),c);};
 for(int j=0;j<k;j++)for(int i=0;i<2*k;i++){f(i,j);f(i,j+1);f(i+1,j);f(i+1,j);f(i,j+1);f(i+1,j+1);}
}
void rail(float a,float b,float y,float z,Paint c=white){
 for(int i=0;i<4;i++) box((a+b)/2,y+.24+i*.265,z,b-a,i==3?.074:.032,.05,i==3?teak:c);
 int k=ceil((b-a)/1.55);for(int i=0;i<=k;i++)box(a+(b-a)*i/k,y+.52,z,.052,1.04,.052,c);
}
#include "interior.h"
#include "ship.h"
#include "camera.h"
#ifndef EXPORT_ONLY
#include "render.h"
#endif
