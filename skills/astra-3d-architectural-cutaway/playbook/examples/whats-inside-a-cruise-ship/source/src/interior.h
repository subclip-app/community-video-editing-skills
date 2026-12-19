// All dimensions in metres. The promenade cut is at z = 6.
void tree(float x,float y,float z,float s){
 cyl(x,y,z,.36*s,.73*s,white,16,.49*s);
 cyl(x,y+.68*s,z,.5*s,.05*s,gold);
 V p={x,y+1.85f*s,z};rod(V{x,y+.7f*s,z},p,.085*s,walnut);
 for(int i=0;i<25;i++){
 V h=dir(i*2.4f),w=cross(h,Y)*(.12*s);float a=rnd()*1.2;
 V last=p;for(int j=1;j<=6;j++){
 float t=j/6.f; V q=p+s*(h*t*(1.35-a*.48)+Y*((1.65+a)*t-1.86*t*t));
 V l=w*sinf((j-1)*pi/6),r=w*sinf(t*pi);
 Paint c=i%3==0?0x75a445:0x266039;
 quad(last-l,q-r,q+r,last+l,c,Y,Y,Y,Y);last=q;}
 }
}
void suite(float x,float y,bool hero){
 box(x,y+1.52,0,4.96,3.04,.16,walnut);
 box(x-2.48,y+1.55,2.04,.11,3.1,4.2,marble);
 box(x,y+1.08,.15,3.28,1.47,.15,leather);
 box(x,y+1.86,.17,3.34,.045,.09,warm);
 box(x,y+.29,1.46,2.04,.44,2.42,walnut);
 box(x,y+.017,1.8,3.25,.032,3,cream);
 oval(V{x,y+.59f,1.46},V{1.05,.20,1.22},white,5,.26);
 for(int i:{-1,1}){
 oval(V{x+i*.48f,y+.867f,.72},V{.45,.155,.33},cream,5,.51);
 box(x+i*1.41,y+.414,.6,.57,.62,.6,teak);
 cyl(x+i*1.41,y+.73,.6,.035,.45,gold,8);
 cyl(x+i*1.41,y+1.04,.6,.18,.32,warm,12,.14);
 }
 oval(V{x,y+.747f,1.78},V{1.07,.15,.92},cream,7,.32);
 box(x,y+.912,2.08,2.12,.045,.58,leather);
 for(int j:{-1,1}) oval(V{x+j*.36f,y+.99f,1.02},V{.32,.238,.111},leather,6,.58);
 box(x+2.05,y+.46,1.95,.64,.92,2.9,teak);
 if(!hero)return;
 for(int i=-7;i<=7;i++)box(x+.21*i,y+1.07,.232,.012,1.42,.018,gold);
 for(int i:{-1,1}){
 box(x+i*.54,y+2.42,.095,.82,.76,.08,gold);
 box(x+i*.54,y+2.42,.145,.77,.70,.038,cream);
 rod(V{x+i*.54f,y+2.42f,.175},V{x+i*.54f,y+2.42f,.185},.26,i==1?leather:teak,32);
 box(x+i*1.91,y+1.52,4.05,.22,3.04,.11,navy);
 for(int j=0;j<8;j++)cyl(x+i*(1.72+j*.089),y,3.9+.06*(j%2),.072,3.02,cream,8);
 }
 box(x+2.37,y+1.71,2.04,.05,.87,1.51,navy);
 rail(x-2.5,x+2.5,y,5.87,steel);
 oval(V{x-1.55f,y+.43f,4.94},V{.39,.13,.41},cream,6,.5);
 cyl(x-1.55,y,4.94,.24,.39,walnut);
 cyl(x-.66,y,5,.05,.56,gold);
 cyl(x-.66,y+.56,5,.31,.05,white);
}
void dinner(float x,float y,float z){
 cyl(x,y,z,.33,.052,gold);cyl(x,y,z,.084,.81,gold);
 cyl(x,y+.77,z,.95,.09,marble,32);
 for(int j=0;j<5;j++){
 V d=dir(j*2*pi/5+.4),w=cross(d,Y),p=V{x,y,z}+d*1.23;
 for(int i:{-1,1})for(int k:{-1,1}){
 V b=p+w*(i*.206)+d*(k*.18);rod(b,b+.45*Y,.022,gold,6);}
 block(p+.48*Y,w*.55,Y*.12,d*.5,leather);
 for(int k=-2;k<=2;k++){
 V u=dir(j*2*pi/5+.4+k*.38);block(p+.706*Y+.28*u,cross(u,Y)*.128,Y*.52,u*.07,leather);}
 V a=V{x,y+.869f,z}+d*.69;
 cyl(a.x,a.y,a.z,.152,.021,gold);
 cyl(a.x,a.y+.023,a.z,.138,.022,white);
 a+=w*.21-d*.18;
 cyl(a.x,a.y,a.z,.012,.12,steel,6);cyl(a.x,a.y+.12,a.z,.039,.089,aqua,8,.05);
 }
 cyl(x,y+.86,z,.086,.23,gold);oval(V{x,y+1.18f,z},V{.135,.139,.135},warm,6);
}
void dining(float y){
 for(int i=-7;i<=7;i++){
 float x=3.76*i;
 box(x,y+3.26,-16,.18,6.52,.35,gold);
 for(float z:{-12.f,-7.7f,-3.4f,.9f,4.f}){
 if(z>3 && i%2==0) continue;
 dinner(x,y,z);
 rod(V{x,y+6.49f,z},V{x,y+4.37f,z},.016,gold,6);
 cyl(x,y+4.26,z,.48,.44,gold,18,.09);
 cyl(x,y+4.24,z,.46,.035,warm);
 }
 if(i%2==0){cyl(x,y,3.9,.225,6.48,walnut);for(float a:{.1f,5.9f,6.32f})cyl(x,y+a,3.9,.246,.09,gold);
 tree(x+1.15,y,3.92,.83);}
 flush();
 }
 for(int i=-14;i<=14;i++)box(0,y+6.42,i*.73-5,56,.135,.115,teak);
 for(float z:{-14.f,-5.f,2.f,5.f})box(0,y+6.35,z,56,.04,.061,warm);
}
void atrium(float y){
 for(int j=1;j<=3;j++){
 float h=y+j*3.4;
 for(int i=0;i<48;i++){
 V a=dir(pi+pi*i/48),b=dir(pi+pi*(i+1)/48),p={0,h,-.6};
 V u=p+a*V{12,0,8},v=p+b*V{12,0,8};
 face(u,v,v+3*b,u+3*a,marble);
 face(u,v,v-.38*Y,u-.38*Y,walnut);
 rod(u-.12*Y,v-.12*Y,.045,warm,6);
 rod(u,u+Y,.028,gold,6);rod(u+Y,v+Y,.057,gold,6);
 rod(u+.28*Y,v+.28*Y,.022,gold,6);
 }
 for(int s:{-1,1}){
 box(21*s,h-.14,0,18,.28,12,marble);
 rail(s<0?-30:12,s<0?-12:30,h,5.88,gold);
 tree(s*13.1,h,3,.85);
 }
 }
 for(int i=-14;i<=14;i++){
 float x=i*1.92;box(x,y+6.65,-14,.38,13.3,.7,walnut);
 box(x,y+6.65,-13.6,.055,13,.075,warm);
 }
 for(int s:{-1,1}){
 for(float x:{5.7f,9.4f,14.3f}){
 cyl(s*x,y,-2,.33,13.3,walnut,20);
 for(int j=0;j<12;j++){V d=dir(j*pi/6)*.33;cyl(s*x+d.x,y,-2+d.z,.027,13.29,gold,6);}
 }
 // Gold-framed panoramic lift cars on twin guides
 for(int k:{-1,1}){
 float x=3.86*s+k*1.32;
 cyl(x,y,-4,.123,13.3,gold);cyl(x,y,-3.875,.039,13.3,warm);}
 anim=s;float x=3.86*s;
 cyl(x,y+.1,-4.1,1.27,2.74,glass,32);
 for(int i=0;i<9;i++){V d=dir(i*pi/8)*1.27;cyl(x+d.x,y,-4.1+d.z,.038,2.86,gold,6);}
 for(float h:{.05f,.25f,2.67f,2.87f})cyl(x,y+h,-4.1,1.33,.11,h==.25f||h==2.67f?warm:gold,32);
 anim=0;
 for(int i=0;i<34;i++){
 float x=s*(6.7+i*.157),h=y+.1*i,z=2.9-i*.16;
 box(x,h,z,2.32,.149,.336,marble);box(x,h-.04,z+.17,2.29,.042,.03,warm);
 for(int k:{-1,1}){
 V p={x+k*1.11f,h,z};rod(p,p+Y,.026,gold,6);rod(p+Y,p+Y+V{s*.157f,.1,-.16},.044,gold,6);}
 }
 tree(s*5.27,y,2.94,1.28);
 for(int j=0;j<9;j++){
 V d=dir(j*pi/8);V p={s*2.8f,y,2.5};p+=d*1.69;
 block(p+.32*Y,cross(d,Y)*.73,Y*.53,d*.83,leather);
 block(p+.68*Y+d*.34,cross(d,Y)*.79,Y*.62,d*.19,leather);}
 }
 for(int j=0;j<6;j++)cyl(0,y+.007*j,.43,5.5-.58*j,.011,j%2==0?gold:marble,64);
 // Suspended spiral of mouth-blown pendants
 for(int i=0;i<108;i++){
 float f=i/108.f;V p=dir(i*.269)*(2.39-1.77*f)+V{0,y+11.9f-f*8.41f,.41};
 rod(p,V{p.x,y+13.33f,p.z},.011,gold,5);
 oval(p,V{.134,.273,.134},i%4?warm:gold,6);}
 for(int i=0;i<4;i++)for(int j=0;j<64;j++){
 float r=2.84+i*.94; V p={0,y+13.16f,0};
 rod(p+dir(j*pi/32)*r,p+dir((j+1)*pi/32)*r,.065,i%2?gold:warm,6);}
 flush();
}
void pantry(float,float,float);
void galley(float y){
 for(int j=0;j<4;j++)for(int i=-4;i<=4;i++){
 float x=i*5.8,z=4-j*4.54;
 if((i+j)%2!=0){pantry(x,y,z);flush();continue;}
 box(x,y+.49,z,4.32,.88,1.45,steel);
 box(x,y+.97,z,4.5,.12,1.57,white);
 for(int k=-2;k<=2;k++){
 float a=x+k*.841;
 box(a,y+.455,z+.742,.803,.73,.065,steel);
 box(a,y+.72,z+.801,.49,.041,.07,black);
 cyl(a,y+1.03,z,.262,.059,black);
 if(k==1)continue;
 if(k==-2){
 cyl(a,y+1.09,z,.18,.102,black,18,.24);box(a+.32,y+1.17,z,.36,.048,.067,walnut);continue;}
 cyl(a,y+1.09,z,.21,.27,k==0?steel:Paint(0xc77f51,3),20,.24);
 cyl(a,y+1.36,z,.245,.045,steel,20,.11);
 cyl(a,y+1.4,z,.05,.054,black,10);
 box(a,y+1.27,z,.68,.04,.06,black);
 for(int s:{-1,1})rod(V{a+s*.18f,y+.89f,z+.77f},V{a+s*.18f,y+.89f,z+.835f},.054,s==1?red:black);
 }
 box(x,y+2.67,z,4.87,.48,2.05,steel);
 for(int j=-18;j<=18;j++)box(x+j*.12,y+2.67,z+1.04,.063,.279,.055,black);
 box(x,y+2.42,z+.87,4.58,.04,.08,led);
 box(x,y+2.91,z,4.66,.1,1.83,steel);
 box(x,y+4.55,z,2.3,3.18,1.13,steel);
 for(int k=0;k<12;k++)box(x,y+3.06+.253*k,z,2.36,.036,1.19,steel);
 for(float h:{5.49f,5.98f})rod(V{x-2.9f,y+h,z+1.4f},V{x+2.9f,y+h,z+1.4f},.15,h>5.6?red:steel);
 box(x,y+4.35,z+1.62,4.31,.09,.22,led);
 flush();
 }
}
void pipe(V a,V b,float r,Paint m){
 V d=normalize(b-a);
 rod(a,b,r,m,16);
 int k=ceil(distance(a,b)/2.5);
 for(int i=0;i<=k;i++){
 V p=a+(b-a)*(float(i)/k);rod(p-.06*d,p+.06*d,r*1.21,steel,16);}
}
void works(float y){
 for(int i=-4;i<=4;i++){
 float x=i*6.12;
 for(float z:{-9.f,1.36f}){
 box(x,y+.6,z,5.87,1.2,4.44,black);
 box(x,y+1.9,z,5.64,1.73,4.16,engine);
 for(int k=-2;k<=2;k++){
 float a=x+k*1.09;
 box(a,y+3.23,z,1.02,1.93,3.8,engine);
 for(int j:{-1,1}){cyl(a,y+4.17,z+j*1.25,.48,.36,steel);cyl(a,y+4.53,z+j*1.25,.45,.16,engine);}
 pipe(V{a,y+4.32f,z},V{a,y+5.7f,z},.32,steel);
 rod(V{a,y+2.1f,z+2},V{a,y+2.1f,z+2.24f},.431,steel,20);
 rod(V{a,y+2.1f,z+2.24f},V{a,y+2.1f,z+2.28f},.327,engine,20);
 for(int j=0;j<8;j++){V d={cosf(j*pi/4)*.371f,sinf(j*pi/4)*.371f,0};
 V p=V{a,y+2.1f,z+2.25f}+d;rod(p,p+Z*.04,.035,black,6);}
 pipe(V{a,y+3.12f,z+1.94f},V{a,y+4.42f,z+1.94f},.085,yellow);
 }
 pipe(V{x-3.06f,y+5.58f,z},V{x+3.06f,y+5.58f,z},.48,steel);
 pipe(V{x-3.06f,y+3.46f,z+2.14f},V{x+3.06f,y+3.46f,z+2.14f},.115,red);
 for(int j=-3;j<=3;j++){
 float a=x+j*.71;
 pipe(V{a,y+7.32f,z-3},V{a,y+7.32f,z+3},.21,j%3?steel:red);
 oval(V{a,y+7.32f,z+3},V{.259,.259,.259},steel,6);
 pipe(V{a,y+7.32f,z+3},V{a,y+9.69f,z+3},.208,j%3?steel:red);
 }
 box(x,y+6.87,z+2,4.03,.12,.32,led);
 }
 box(x,y+4.19,4.91,6.12,.19,1.59,steel);
 box(x,y+4.11,5.72,6.12,.26,.064,yellow);
 for(int j=0;j<5;j++)cyl(x-3.06+j*1.224,y+4.28,5.61,.038,1.14,yellow,8);
 for(float h:{4.8f,5.4f})rod(V{x-3.06f,y+h,5.61},V{x+3.06f,y+h,5.61},.045,yellow,8);
 for(int j=0;j<3;j++){
 float a=x-2.82+j*.37;
 pipe(V{a,y,4.2},V{a,y+9,4.2},.141,j?steel:red);}
 for(int j=0;j<5;j++)pipe(V{x-3.06f,y+8.65f,4.8f-j*.89f},V{x+3.06f,y+8.65f,4.8f-j*.89f},.32,j==1?yellow:steel);
 box(x,y+7.67,5.35,4.28,.146,.25,led);
 flush();}
}
void interior(){
 for(int j:{0,3,5,6,7,9,13}){
 float y=3.4*j;
 box(0,y-.2,-5,60,.32,22,white);box(0,y-.045,-5,60,.09,22,j<=3?steel:j<7?teak:marble);
 box(0,y-.19,6,60,.34,.071,navy);
 box(0,y-.058,6.044,60,.035,.041,j<=5?led:warm);
 }
 for(int j=0;j<13;j++){
 float y=3.4*j;
 for(int s:{-1,1}){
 box(s*57,y-.17,-5,54,.34,22,white);
 box(s*57,y+1.48,-1,54,3.18,.17,j<5?steel:teak);
 box(s*30,y+1.5,-5,.24,3.4,22,white);
 for(int k=0;k<10;k++){
 float x=s*(32.5+5*k);
 if(j>=5)suite(x,y,false);
 else {box(x,y+1.41,2,3.37,2.82,2.93,steel);box(x,y+1.49,3.5,2.41,.53,.06,navy);}
 box(x,y+2.99,3,2.32,.07,.13,j<5?led:warm);
 }
 flush();
 }}
 for(int i=-6;i<=6;i++)for(float h:{17.f,20.4f}){suite(i*5,h,true);flush();}
 box(0,8.34,-16,60,17,.22,steel);
 box(0,37.14,-16,60,13.4,.22,teak);
 dining(23.8);atrium(30.6);galley(10.2);works(.17);
}
