void lounger(float x,float y,float z,float a){
 V d=dir(a),w=cross(d,Y),p={x,y,z};
 block(p+.31*Y,w*.71,Y*.09,d*1.97,walnut);
 block(p+.413*Y-.329*d,w*.69,Y*.123,d*1.32,cream);
 block(p+.612*Y+.61*d,w*.69,Y*.124-.085*d,d*.622+Y*.43,cream);
 block(p+.477*Y-.527*d,w*.698,Y*.027,d*.365,leather);
 for(int s:{-1,1})block(p+.14*Y+d*(s*.79),w*.648,Y*.28,d*.068,walnut);
}
#include "refine.h"
void lido(float x,float y,float z,float scale){
 float a=8.8*scale,b=3.76*scale;
 box(x,y+.164,z,a*2+.8,.328,b*2+.8,white);
 box(x,y+.34,z,a*2,.04,b*2,pool);
 for(int s:{-1,1}){
 for(int i=-7;i<=7;i++)lounger(x+i*1.24,y,z+s*(b+1.92),s*pi*.5);
 for(int k=0;k<4;k++){
 float h=x-7.56+k*5.1,t=z+s*(b+3.45);
 cyl(h,y,t,.047,2.64,walnut);
 for(int j=0;j<12;j++){
 V d=dir(j*pi/6),e=dir((j+1)*pi/6),p={h,y+2.85f,t};
 V l=p+1.56*d-.49*Y,r=p+1.56*e-.49*Y;
 quad(p,l,r,p,j%2?white:leather,Y,Y,Y,Y);
 face(l,r,r-.13*Y,l-.13*Y,j%2?white:leather);}
 }
 for(int j:{-1,1}){
 V p={x+s*(a+.16f),y+.36f,z+j*.38f};rod(p,p+.68*Y,.041,steel);rod(p+.68*Y,p+.68*Y-X*(s*.77),.041,steel);rod(p+.68*Y-X*(s*.77),p-X*(s*.77),.041,steel);}
 tree(x+s*(a+2.41),y,z+3.4,1.31);
 }
 flush();
}
void hull(){
 // Loft the bow from the waterline to the forecastle.
 for(int s:{-1,1})for(int i=0;i<84;i++){
 auto hullPoint=[&](int n,float h){
 float t=n/84.f;float u=sat(h/17);
 float x= -117+ t*239 + (11*u-9)*powf(t,5);
 float w=19*(1-powf(sat((x-73)/(40+11*u)),2.25))*(.81+.19*smooth(-117,-102,x));
 float y=h+3*powf(t,12)*u;
 return V{x,y,s*w};};
 for(int k=0;k<6;k++){
 float h[]={-4,.62,1.19,3.5,3.81,16.63,17};
 V a=hullPoint(i,h[k]),b=hullPoint(i+1,h[k]),c=hullPoint(i+1,h[k+1]),d=hullPoint(i,h[k+1]);
 part=s>0&&i>=13&&i<69?1:0;
 V m=normalize(cross(b-a,d-a))*float(s),n=normalize(cross(c-b,a-b))*float(s);
 Paint mat=k==0?navy:k==1?gold:k==3?navy:Paint(0xffffff,8);
 quad(a,b,c,d,mat,m,n,n,m);
 if(k==5){
 if(part==0||s<0){
 V e=c,f=d;e.z=f.z=0;quad(d,c,e,f,teak,Y,Y,Y,Y);}
 rod(d,d+Y,.053,white,6);for(int j=1;j<=3;j++)rod(d+Y*(j*.34),c+Y*(j*.34),.043,white,6);
 }
 if(k==4&&i<80){
 for(float j:{.151f,.39f,.68f}){
 V p=a+(d-a)*j+(b-a)*.5;
 rod(p-m*.07,p+m*.08,.47,navy,12);
 }}
 }
 }
 part=0;box(-117,7,0,.08,20,30.8,white);
 for(int s:{-1,1}){
 part=s==1?1:0;
 box(0,16.75,s*12.5,162,.49,13,white);
 box(0,12.3,s*18.99,165,1.88,.12,glass);
 for(int i=-82;i<=82;i+=2) box(i,12.3,s*19.08,.19,2,.17,white);
 for(int i=-6;i<=6;i++){
 float x=i*11.7;
 for(int k:{-1,1}){
 box(x+k*4.34,15.28,s*19.44,.26,3.57,1.6,white);}
 oval(V{x,14.47f,s*19.65f},V{5.31,1.23,1.69},orange,8,.66);
 oval(V{x,14.72f,s*19.65f},V{4.88,.69,1.76},white,8,.58);
 box(x,14.95,s*21.35,7.79,.51,.108,navy);
 for(int j=-4;j<=4;j++)box(x+j*.80,14.95,s*21.42,.079,.55,.08,white);
 }
 }
 part=0;flush();
}
void ship(){
 interior();hull();extras();stern();engineering();
 for(int j=0;j<8;j++){
 float y=17+3.4*j,a=-113+j*2.5,b=99-j*1.75,w=16.55-.12*j;
 for(int s:{-1,1}){
 for(int k=-1;k<=1;k++){
 float l=k==-1?a:k==0?-80:80,r=k==-1?-80:k==0?80:b;
 float x=(l+r)*.5,d=r-l;
 part=(s>0&&k==0)?1:0;
 if(s<0&&k==0&&(j==2||j==3)){
 for(int side:{-1,1})box(side*54,y+1.59,-15,52,3.4,2.37,glass);
 continue;}
 box(x,y+1.68,s*(w-1.36),d,3.36,.26,glass);
 box(x,y+3.18,s*w,d,.48,3.87,white);
 box(x,y+3.45,s*w,d,.091,3.42,teak);
 box(x,y+.45,s*(w+1.65),d,.89,.083,glass);
 box(x,y+2.81,s*(w+1.49),d,.18,.24,navy);
 box(x,y+.97,s*(w+1.65),d,.099,.11,white);
 for(float h=l+.23;h<r;h+=3.26){
 box(h,y+1.54,s*w,.135,3.01,3.21,white);
 box(h+1.61,y+1.55,s*(w-1.162),.094,3.12,.12,steel);
 box(h+.17,y+1.56,s*(w-1.19),.39,3,.15,cream);
 box(h+1.06,y+2.87,s*(w-.54),.34,.054,.31,rnd()>.72?warm:white);
 }
 if(k!=0)box(x,y+1.67,s*(w-1.83)*.5,d,3.36,w-1.81,white);
 else if(s==1)box(x,y+1.67,10,d,3.36,8,white);
 if(j==7)rail(l,r,44.3,s*(w+1.65));
 flush();
 }}
 part=0;
 for(int k:{-1,1}){
 float x=k>0?b:a;
 for(int l=-9;l<=9;l++){
 float z=l*(2*w+3)/19, h=x+k*(2.75-.0077*z*z);
 block(V{h,y+1.67f,z},X*.33,Y*2.94,Z*((2*w+3)/19+.04)-X*(k*.028*z),glass);
 box(h+k*.19,y+1.64,z,.24,3.02,.12,white);}
 box(x+k*1.48,y+3.18,0,3.28,.46,2*w+3.8,white);
 box(x+k*1.38,y+3.456,0,3.18,.085,2*w+3.55,teak);
 box(x+k*.32,y+3.18,0,1.54,.46,2*w+3.83,white);
 
 }
 }
 part=0;box(-5,44.14,0,178,.28,12.14,teak);
 box(-5,44.16,-10.49,178,.29,9,teak);
 part=1;box(0,44.16,10.49,160,.29,9,teak);
 rail(-80,80,44.35,15.6);part=0;
 // Prow navigation bridge and flying wings
 for(int i=0;i<2;i++){
 float h=41.1+3.32*i;
 box(79,h+1.55,0,17.7,3.1,34-i*4,navy);
 box(79,h+3.09,0,20.81,.49,38-i*5,white);
 for(int k=-11;k<=11;k++)box(87.92,h+1.64,k*1.38,.21,3,.116,white);
 }
 for(int s:{-1,1}){
 box(83,41,18*s,9,1.12,7,white);
 box(83,42.52,18*s,8.54,2.11,7.12,glass);
 box(83,43.86,18*s,9.52,.55,8,white);
 }
 lido(0,44.32,-2.34,1);
 lido(34,44.32,-2.34,1.23);
 for(int s:{-1,1}){
 part=s==1?1:0;
 for(int i=-16;i<=16;i++)lounger(i*3.15,44.35,s*13.6,s*pi/2);
 for(int i=-4;i<=4;i++){
 box(i*11.3,46.03,s*14.42,.34,3.42,.44,white);}
 for(int i=-80;i<=80;i++)box(i*.61,47.84,s*14.42,.36,.18,3.61,white);
 for(int i:{-1,1})box(0,47.67,s*14.42+i*1.54,98,.28,.18,white);
 }
 part=0;
 for(float x:{-76.f,-58.f,57.f,68.f}){
 box(x,46,0,13.71,3.36,26,glass);
 box(x,47.7,0,14.01,.36,27,white);
 for(int s:{-1,1}){
 cyl(x,47.86,s*8,1.61,1.51,white);
 oval(V{x,51,s*8.f},V{2.72,2.9,2.72},white,14);}
 }
 for(float x:{-38.f,-28.f}){
 V p={x,44.36,0};V n={-.33,1,0};
 for(int j=0;j<4;j++){
 float h[]={0,6,7,11,12};
 block(p+n*((h[j]+h[j+1])*.5),X*7.92,n*(h[j+1]-h[j]),Z*11.4,j==0?white:j==1?gold:navy);}
 for(int k=-2;k<=2;k++)cyl(x-4.15,56,k*2,1,1.54,black);
 for(int s:{-1,1})for(int k=-4;k<=4;k++)box(x-3,53+.39*k,s*5.77,6.69,.106,.22,steel);
 }
 cyl(77,47,0,.83,12,white,12,.17);
 for(int j=0;j<4;j++)box(77,50+2.4*j,0,.45,.28,13-j*3,white);
 for(int i=-3;i<=3;i++)cyl(77,50,i*1.82,.057,4,white);
 flush();
}
