#include <metal_stdlib>
using namespace metal;
typedef float3 V;
typedef float2 P;
struct U {V eye,right,up,fwd,sun,sx,sy; float time,open,fov,aspect,jx,jy,scale,unused;};
struct Vert {V p,n; uint color; float mat,part,anim;};
struct F {float4 pos [[position]]; V p,n,c;float m,remove;};
struct FS {float4 pos [[position]]; P uv;};
vertex FS full(uint i[[vertex_id]]){
 P p=P((i&1)*4,(i&2)*2)-1;return {float4(p,1,1),p};}
float hash(P p){
 float3 a=fract(p.xyx*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float noise(P p){
 P i=floor(p),f=fract(p);f=f*f*(3-2*f);
 return mix(mix(hash(i),hash(i+P(1,0)),f.x),mix(hash(i+P(0,1)),hash(i+1),f.x),f.y);}
float fb(P p){
 float a=0,b=.52;
 for(int i=0;i<5;i++){a+=noise(p)*b;p=P(1.67*p.x-1.23*p.y,1.23*p.x+1.67*p.y);b*=.49;}return a;}
V sky(V r){
 float h=max(0.,r.y);
 V c=mix(V(.75,.96,1.23),V(.045,.287,.76),sqrt(saturate(1.7*h)));
 float f=fb(r.xz*2.9/(h+.04));
 return mix(c,V(1.33,1.32,1.25)*(.68+.54*f),smoothstep(.53,.76,f)*smoothstep(.015,.145,h));}
V shadowUV(V p,constant U &u){
 p.y-=24;return V(dot(p,u.sx)/216+.5,.5-dot(p,u.sy)/216,.5-dot(p,u.sun)/280);}
F make(Vert v,constant U &u){
 F o;V p=v.p;
 if(v.anim!=0)p.y+=4.88+v.anim*4.36*sin(u.time*1.14-10);
 p.x+=v.part*u.open*82.;
 p.z+=abs(v.part)*.42*sin(u.open*3.141593);
 o.p=p;o.n=v.n;o.m=v.mat;o.remove=v.part;
 uint c=v.color;o.c=V(c>>16,(c>>8)&255,c&255)/255;
 return o;}
vertex F vs(device Vert *buf[[buffer(0)]],constant U &u[[buffer(1)]],uint i[[vertex_id]]){
 F o=make(buf[i],u);V p=o.p-u.eye;float d=dot(p,u.fwd);
 o.pos=float4(P(dot(p,u.right)/u.aspect,dot(p,u.up))/u.fov+d*P(u.jx,u.jy),d-.25,d);return o;}
vertex F sunVS(device Vert *buf[[buffer(0)]],constant U &u[[buffer(1)]],uint i[[vertex_id]]){
 F o=make(buf[i],u);V s=shadowUV(o.p,u);o.pos=float4(2*s.x-1,1-2*s.y,s.z,1);return o;}
void section(F f,constant U &u){
 if(abs(f.remove)>.5&&(f.p.x*f.remove<u.open*82.||abs(f.p.x)>80.14))discard_fragment();}
fragment void cut(F f[[stage_in]],constant U &u[[buffer(1)]]){section(f,u);}
float vis(V p,V n,constant U &u,depth2d<float> map){
 constexpr sampler s(coord::normalized,filter::linear,address::clamp_to_edge,compare_func::less_equal);
 V v=shadowUV(p+n*.065,u);float sum=0;
 for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)sum+=map.sample_compare(s,v.xy+P(i,j)/4096.,v.z-.00021);
 return sum/9;}
float square(float f){return f*f;}
fragment float4 shade(F f[[stage_in]],constant U &u[[buffer(1)]],depth2d<float> map[[texture(0)]]){
 section(f,u);
 V p=f.p,n=normalize(f.n),v=normalize(u.eye-p);if(dot(n,v)<0)n=-n;
 float dist=length(u.eye-p);
 V r=reflect(-v,n);int m=int(f.m+.5);V c=f.c*f.c;
 P uv=abs(n.y)>.55?p.xz:abs(n.x)>.6?p.zy:p.xy;
 float lux=smoothstep(16.8,17.1,p.y);
 float inside=(1-smoothstep(5.81,6.26,p.z))*smoothstep(-16.,-13.,p.z)*(1-smoothstep(43.7,44.2,p.y))*(1-smoothstep(81.,85.,abs(p.x)));
 if(m==8){
 float line=p.y-2.51-5.6*smoothstep(56.,122.,p.x)-2.*smoothstep(73.,119.,-p.x);
 if(line<0.)c=V(.009,.043,.083);
 else if(line<.29)c=V(.86,.51,.135);
 }
 if(m==1){
 P q=uv*P(.32,6.1);q.x+=hash(P(floor(q.y),2));float l=noise(uv*P(1.9,92));
 c*=.53+.38*hash(floor(q))+.23*l+.12*noise(uv*P(.91,28));
 c*=1-.29*(1-smoothstep(.008,.05,fract(q.y)))*(1-smoothstep(18.,60.,dist));}
 if(m==4){float k=fb(uv*1.35);c*=.9+.24*k-.18*exp(-abs(k-.47)*83.);
 P a=fract(uv*.68);c*=.76+.24*smoothstep(.0,.013,min(a.x,a.y));}
 if(m==7)c*=.83+.3*noise(uv*131);
 float sun=max(dot(n,u.sun),0.)*vis(p,n,u,map);
 V tone=mix(V(.68,.9,1.15),V(1.45,.87,.48),lux);
 float light=.5+.5*cos(p.x*1.49)*cos(p.z*1.56);
 float hemi=n.y*.5+.5;
 V diffuse=mix(mix(V(.19,.235,.273),V(.43,.56,.71),hemi),tone*(.125+.305*hemi+.36*light*light),inside);
 diffuse+=V(1.31,1.16,.94)*sun;
 float fres=pow(1-saturate(dot(n,v)),4.);
 if(p.y>17&&p.y<44&&abs(p.z)>13){
 float y=fract((p.y-17)/3.4);
 diffuse*=.71+.29*smoothstep(.09,.77,y);}
 V col=c*diffuse;
 float spec=max(0.,dot(r,u.sun));
 if(m==2){
 float a=noise(r.xz*4+p.xy*.18);
 col=c*.33+mix(V(.011,.065,.092),V(.19,.42,.64),smoothstep(-.14,.32,r.y+a*.11))*(.38+.57*fres);
 if(abs(p.z)>12&&p.y>17){
 float cabin=hash(floor(p.xy/P(3.26,3.4)));
 col*=.41+.64*cabin;
 col+=V(.21,.089,.012)*smoothstep(.91,1.,cabin);}
 col+=V(.32,.16,.052)*inside*smoothstep(.56,.77,a);
 col+=pow(spec,155.)*sun*3.;
 }else if(m==3||m==4){
 float h=r.y+noise(uv*25)*.031+.086*sin(p.x*1.4+p.z*1.7);
 float stripe=.5+.5*cos(13*h+r.z*3+sin(6*r.x));
 V env=mix(V(.27,.36,.54),tone,inside)*(.15+.68*stripe*stripe+1.7*pow(stripe,23.)+.41*hemi);
 if(m==3)col=col*.49+c*env*(.65+fres);
 else col+=env*(.08+fres*.32);
 col+=pow(spec,88.)*sun*2.4;}
 else if(m==5)col=c*3.15;
 else if(m==6){
 P q=uv*2.3;float t=u.time;
 float k=fb(q+t*.5),l=fb(q*.9-t*.44);
 col=mix(V(.008,.23,.37),V(.023,.84,.85),k)*(.84+sun*.68);
 col+=.58*exp(-abs(k-l)*29.)+pow(l,7.)*2.+fres*.35;}
 else col+=.16*pow(spec,36.)*sun;
 float fog=1-exp(-max(0.,dist-24)*.00027);
 float mirror=0;
 if(n.y>.99&&inside>.5&&abs(p.x)<29.){
 if(abs(p.y-23.8)<.025||abs(p.y-30.6)<.064)mirror=.24;
 if(abs(p.y-10.2)<.025||abs(p.y)<.025)mirror=.13;}
 return float4(mix(col,V(.66,.82,.99),fog),mirror);}
float height(P p,float t){
 float m=noise(p*.057+t*.09),s=noise(p*.142-t*.11);
 P q=p+P(m,s)*2.35;
 return .54*(m-.5)+.57*(s-.5)+.37*(noise(q*P(.21,.45)+t*.37)-.5)+.14*(noise(q*.91-t*.29)-.5)+.081*(noise(p*1.72+t*.47)-.5)+.039*(noise(p*4.85-t*.53)-.5)+.018*(noise(p*11.7+t*.56)-.5);}
fragment float4 sea(FS f[[stage_in]],constant U &u[[buffer(1)]]){
 V d=normalize(u.fwd+u.fov*(u.right*u.aspect*f.uv.x+u.up*f.uv.y));
 if(d.y>-.002)return float4(sky(d),0);
 float t=u.time;float dist=-u.eye.y/d.y;
 P p=u.eye.xz+dist*d.xz;
 P move=P(t*7.8,0);float dy=height(p+move,t);
 dist-=dy/min(d.y,-.25);p=u.eye.xz+dist*d.xz;
 P q=p+move;
 float h=height(q,t),e=clamp(dist*.00039,.047,.26);
 V n=normalize(V(h-height(q+P(e,0),t),e,h-height(q+P(0,e),t)));
 V r=reflect(d,n);
 float fres=pow(1-saturate(dot(n,-d)),4.);
 float swell=fb(q*.044);
 float w=abs(p.y);
 float bow=19*(1-pow(saturate((p.x-73)/41),2.25));
 float x=114-p.x;
 float wake=w-max(bow,x*.275);
 float noise1=fb(q*P(.46,.91)+swell*3);
 float white=exp(-abs(wake+7*noise1-3.6)/(1.64+max(0.,x)*.008))*exp(-abs(x)*.008);
 white+=.7*exp(-abs(w-bow)/3.5)*smoothstep(-126.,-113.,p.x);
 white+=.88*exp(-abs(w-bow-1.-noise1*3.)/2.6)*smoothstep(53.,112.,p.x);
 white*=smoothstep(-4.,4.,x);
 float aft=smoothstep(98.,133.,-p.x)*exp(-w*w/(343+abs(p.x)*2.1));
 float stream=aft*1.31+white*1.63;
 float bubbles=fb(p*P(.144,.24)+P(.85*t,0)+noise1*1.6);
 float foam=smoothstep(.41,.83,noise1*.8+stream*.44+noise(q*4.56)*.26-.21+(bubbles-.5)*1.83)*saturate(stream*1.6);
 V water=mix(V(.001,.021,.064),V(.001,.227,.262),saturate(swell*.84+h*.39+n.x*.19+stream*.4));
 water+=V(.003,.13,.12)*stream;
 water*=.86+.28*n.z;
 water+=mix(V(.44,.74,1.),V(.075,.31,.64),saturate(r.y))*(.035+.78*fres);
 water+=V(1.4,1.25,.96)*(pow(saturate(dot(r,u.sun)),210.)*5.+pow(saturate(dot(r,u.sun)),28.)*.17);
 float nearHull=(1-smoothstep(0.,16.,w-bow+noise1*5))*smoothstep(-127.,-115.,p.x)*(1-smoothstep(112.,118.,p.x));
 water*=1-.67*nearHull;
 float ref=saturate(1.-abs(w-bow)/(6.+28.*abs(r.z)))*smoothstep(-125.,-101.,p.x)*(1.-smoothstep(97.,116.,p.x));
 water+=V(.11,.14,.14)*ref*smoothstep(.34,.81,noise1+.21*n.z);
 water=mix(water,V(.88,1.08,1.14)*(noise1+.43),foam);
 return float4(mix(water,V(.62,.81,.97),1-exp(-dist*.00029)),0);}
fragment float4 grade(FS f[[stage_in]],constant U &u[[buffer(1)]],texture2d<float> col[[texture(0)]],depth2d<float> dep[[texture(1)]]){
 constexpr sampler s(coord::normalized,filter::linear,address::clamp_to_edge);
 P uv=f.uv*P(.5,-.5)+.5;
 V c=col.sample(s,uv).rgb;
 float z=.25/max(.000001,1-dep.sample(s,uv));
 float mirror=col.sample(s,uv).a;
 if(mirror>.02&&z<36){
 V ray=u.fwd+u.fov*(u.right*u.aspect*f.uv.x+u.up*f.uv.y);
 V reflectRay=ray*V(1,-1,1);
 for(int i=1;i<=26;i++){
 float step=.024*i*i;
 V rel=z*ray+step*reflectRay;
 float depth=dot(rel,u.fwd);
 P v=.5+.5*P(dot(rel,u.right)/u.aspect,-dot(rel,u.up))/(u.fov*depth);
 if(any(v<0)||any(v>1))break;
 float dz=depth-.25/max(.000001,1-dep.sample(s,v));
 if(dz>0&&dz<1.4){
 V reflected=col.sample(s,v).rgb;
 c=mix(c,reflected,mirror*(1.-smoothstep(6.,16.,step)));break;}
 }}
 float ao=0; V glow=0;
 float a=hash(f.pos.xy+u.jx*1531.)*6.28;
 P dir=P(cos(a),sin(a));
 for(int j=0;j<20;j++){
 float k=(j+.5)/20;
 dir=P(.737*dir.x-.675*dir.y,.675*dir.x+.737*dir.y);
 P off=dir*P(1/u.aspect,1);
 float sz=min(.052,.52/z)*(.04+k*k);
 float zn=.25/max(.000001,1-dep.sample(s,uv+off*sz));
 float diff=z-zn;
 ao+=smoothstep(.003,.022,diff)*exp(-abs(diff)*2.4)*saturate(diff/(sz*z)-.19);
 V q=col.sample(s,uv+off*(.001+k*k*.037)).rgb;
 glow+=max(q-.96,0.);}
 c=c*exp(-ao*.108)+glow*.011;
 c*=1.09-.125*dot(f.uv,f.uv);
 c=max(c-.009,0.);
 c=(c*(2.04*c+.21))/(c*(2.04*c+.94)+.27);
 c=pow(saturate(c),V(.47));
 return float4(c+.011*(hash(f.pos.xy+u.time)-.5),1);}
