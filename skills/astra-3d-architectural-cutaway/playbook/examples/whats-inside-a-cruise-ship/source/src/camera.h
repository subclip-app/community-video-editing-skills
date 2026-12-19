// time, focus point, range, yaw and elevation in degrees, vertical field of view
struct Key{float t,x,y,z,d,a,b,f;};
Key keys[]={
 {0,33,22,0,217,75,36,61},
 {1.7,33,22,0,225,69,31,61},
 {3,27,21,0,211,58,24,61},
 {4.7,12,21,0,170,31,13,61},
 {5.8,4,22,0,138,19,9,61},
 {6.36,0,26,0,115,13,10,61},
 {7.35,-1,43,-1,38,24,32,65},
 {7.98,0,45,-1,18,33,31,68},
 {8.48,1,44,0,16,26,17,69},
 {9.32,0,37,0,15,5,4,70},
 {10.04,-.7,36,0,13,-13,2,70},
 {10.66,-2,31,1,12,-20,3,70},
 {11.28,-3.86,26,1,10,-15,4,70},
 {11.94,-2.79,25.65,1,9,4,3,70},
 {12.6,2.8,22.5,2,9,14,3,68},
 {13.39,5,19,2,8.5,8,6,68},
 {13.95,5,18.4,2,8,-6,4,68},
 {14.82,3.5,13.2,2,9,-17,5,70},
 {15.6,1,12.78,2,9.4,-8,4,70},
 {16.45,-1,10.1,2,10,10,7,70},
 {17.32,-3,5.2,2,13,21,6,69},
 {18.55,0,4.8,2,12,-7,5,69},
 {19.25,2,5.5,2,16,-19,5,68},
 {20,1,16,0,69,-29,7,62},
 {20.87,-22,22,0,285,-55,15,60},
 {21.65,-24,22,0,295,-58,20,60},
 {22.64,-24,21,0,262,-63,26,60},
 {24,-35,21,0,221,-74,35,61}};
Uniform camera(float t){
 int k=0,n=sizeof(keys)/sizeof(Key);while(k<n-2&&keys[k+1].t<t)k++;
 Key a=keys[std::max(0,k-1)],b=keys[k],c=keys[k+1],d=keys[std::min(n-1,k+2)],q={};
 float dt=c.t-b.t,u=(t-b.t)/dt;
 float qq[8]={}; for(int j=1;j<8;j++){
 auto g=[&](Key p){float val[8];memcpy(val,&p,sizeof(p));float x=val[j];return j==4?logf(x):x;};
 float l=g(b),r=g(c),m=(r-g(a))*dt/(c.t-a.t),h=(g(d)-l)*dt/(d.t-b.t);
 float v=l+(r-l)*u*u*(3-2*u)+u*(1-u)*(m*(1-u)-h*u);
 qq[j]=j==4?expf(v):v;}
 memcpy(&q,qq,sizeof(q));Uniform U={};U.time=t;U.open=smooth(3,5.28,t)*(1-smooth(21.49,23.55,t));
 float angle=q.b*pi/180;
 U.fwd=-dir(pi/2-q.a*pi/180)*cosf(angle)-Y*sinf(angle);
 U.eye=V{q.x,q.y,q.z}-U.fwd*q.d;U.right=normalize(cross(U.fwd,Y));U.up=cross(U.right,U.fwd);
 U.sun=normalize(V{.63,.89,.53});U.sx=normalize(cross(U.sun,Y));U.sy=cross(U.sun,U.sx);
 U.fov=tanf(q.f*pi/360);U.aspect=9.f/16;return U;
}
