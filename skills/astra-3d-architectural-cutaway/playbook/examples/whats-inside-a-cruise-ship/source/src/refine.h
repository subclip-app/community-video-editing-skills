// Open-air spas, pool furniture and foredeck fittings
void extras(){
 for(int s:{-1,1}){
 float z=8.7*s;part=s==1?1:0;
 for(float x:{-65.f,-19.f,18.f,49.f}){
 float y=44.34;
 cyl(x,y,z,3.73,.17,teak,36);cyl(x,y+.17,z,3.1,.18,white,36);
 cyl(x,y+.35,z,2.77,.56,teak,36);cyl(x,y+.91,z,2.81,.19,white,36);
 cyl(x,y+1.1,z,2.51,.028,pool,36);
 for(int j=-10;j<=10;j++){
 V p=dir(j*.188)*3.39+V{x,y+.15f,z};
 rod(p,p+Y,.041,steel);rod(p+Y,p+Y+3.39*(dir((j+1)*.188)-dir(j*.188)),.049,white);}
 }
 part=0;for(int j=-5;j<=5;j++){
 float x=77+j*1.89;
 box(x,47.55,s*10,.64,.34,6.71,steel);}
 for(int j=-5;j<=5;j++){
 float x=-87+j*1.09;
 lounger(x,44.34,s*10,s*pi*.5);}
 for(int j=0;j<9;j++){
 float x=103+j*.73;
 cyl(x,17.14,s*6,.118,.84,white);
 }
 for(float x:{62.f,78.f})for(int i=0;i<6;i++){
 box(x-2.5+i,47.95,s*3,.73,.43,3.54,white);
 box(x-2.5+i,48.19,s*3,.54,.04,3.3,steel);}
 for(float x:{-37.f,-28.f})for(int j=0;j<3;j++){
 float h=46.62+1.11*j;
 rod(V{x-3.5f,h,5.78},V{x+1.28f,h+2.06f,5.78},.38,j==2?gold:navy);}
 }
 cyl(107,18,0,7.74,.64,white,60);
 cyl(107,18.64,0,7.36,.063,0x276263,60);
 cyl(107,18.72,0,6.44,.064,white,60);
 cyl(107,18.79,0,6.12,.05,0x276263,60);
 box(107,18.88,0,.78,.09,4.72,white);
 for(int s:{-1,1})box(107,18.88,s*2,5.28,.09,.83,white);
 cyl(120,19,0,.13,5.52,white);
 // Terrace on the upper stern
 for(int i=-3;i<=3;i++){
 box(-107,20.8,i*4,7.1,.36,3.75,teak);
 cyl(-106,21,i*4,.079,2.28,steel);
 cyl(-106,23.28,i*4,1.26,.55,white,16,.09);}
 flush();
}
void pantry(float x,float y,float z){
 box(x,y+.45,z,4.51,.82,1.43,steel);box(x,y+.91,z,4.71,.135,1.59,marble);
 for(int i=-2;i<=2;i++){
 float a=x+i*.89;
 box(a,y+.44,z+.72,.84,.8,.042,black);
 box(a,y+.48,z+.75,.72,.56,.035,navy);
 box(a,y+.71,z+.82,.63,.051,.089,steel);
 box(a,y+.21,z+.78,.16,.044,.054,led);
 for(int h=0;h<2;h++){
 float l=y+.98+h*.68;
 if(h)box(a,l-.04,z,.89,.08,.77,steel);
 if(i%2==0){
 int count=4+int(6*rnd());
 for(int k=0;k<count;k++)cyl(a,l+.034*k,z,.197,.031,white,16,.24);
 }else for(int k=-2;k<=2;k++){
 Paint c=k==1?gold:k==-1?red:leather;
 cyl(a+.14*k,l,z,.055,.22,c,10);cyl(a+.14*k,l+.22,z,.036,.083,c,10);cyl(a+.14*k,l+.303,z,.038,.046,black,10);}
 }}
 for(int s:{-1,1}){
 cyl(x+s*2.2,y+.98,z,.034,1.27,steel);
 box(x+s*2,y+3.52,z,.063,2.36,.063,steel);}
 box(x,y+2.24,z,4.58,.12,.86,steel);box(x,y+2.161,z+.36,4.5,.035,.062,led);
 box(x,y+4.77,z,4.74,.32,1.49,steel);box(x,y+4.59,z,4.57,.041,1.37,led);
}
void stern(){
 // Cascading aft terraces, observation salon, transom mooring station
 for(int j=0;j<8;j++){
 float y=17+j*3.4;
 for(int s:{-1,1}){
 float x=s>0?99-j*1.75:-113+j*2.5;
 float w=16.55-.12*j;
 if(j>0||s<0){
 for(int k=-13;k<=13;k++){
 float z=k*1.18,h=x+s*4.41;
 box(h,y+.51,z,.062,1.02,.054,white);
 for(int i=0;i<3;i++)box(h,y+.36+i*.32,z,.061,.052,1.2,i==2?white:steel);}
 }
 }}
 for(int j=0;j<3;j++){
 float y=5.54+3.67*j;
 box(-117.08,y,0,.37,2.36,27.6,navy);
 for(int k=-10;k<=10;k++)box(-117.34,y,k*1.32,.23,2.43,.136,white);
 box(-117.43,y+1.31,0,1.2,.26,29,white);
 box(-117.56,y-1.32,0,1.44,.3,29,white);
 for(int k=-13;k<=13;k++)box(-118.12,y-.676,k,.071,1,.058,white);
 box(-118.12,y-.19,0,.091,.072,26.04,teak);}
 box(-117.11,1.02,0,.28,2.54,30.75,navy);
 box(-117.13,2.45,0,.29,.29,30.76,gold);
 box(-117.1,16.32,0,.38,1.33,30.71,navy);
 for(int k=-3;k<=3;k++){
 box(-117.35,16.32,k*3.8,.19,.81,2.55,glass);
 box(-117.47,16.32,k*3.8,.083,.075,2.53,warm);}
 for(int k=-7;k<=7;k++){
 cyl(-95,44.56,k*1.61,.11,1.04,white);
 for(int j=0;j<3;j++)box(-95,44.78+.32*j,k*1.61,.053,.071,1.64,white);}
 for(float x:{-81.f,-70.f,-57.f}){
 box(x,47.95,0,5,.35,5,steel);
 for(int j=-5;j<=5;j++)box(x+.43*j,48.18,0,.2,.14,4.98,white);}
}
void engineering(){
 for(int i=-4;i<=4;i++){
 float x=i*6.12;
 for(float z:{3.83f,5.54f}){
 box(x+2.85,2.11,z,.14,4.23,.19,steel);
 for(int j:{-1,1})rod(V{x+2.85f,2.86,z},V{x+2.85f+j*.97f,4.28,z},.076,steel,6);}
 for(int j=0;j<3;j++){
 float y=6.12+j*.53,z=3.81-j*.53,r=.18+j*.024;
 Paint c=j==0?red:j==1?steel:yellow;
 pipe(V{x-3.06f,y,z},V{x+1.46f,y,z},r,c);
 for(int k=0;k<9;k++){
 float a=pi*k/18,b=pi*(k+1)/18;
 V p={x+1.46f,y+j*.31f+.71f,z};float s=.71+j*.31;
 rod(p+V{s*sinf(a),-s*cosf(a),0},p+V{s*sinf(b),-s*cosf(b),0},r,c,12);}
 pipe(V{x+2.17f+j*.31f,y+.71f+j*.31f,z},V{x+2.17f+j*.31f,10,z},r,c);
 }
 pipe(V{x+1.52f,.13,4.31},V{x+1.52f,4.16,4.31},.226,engine);
 for(int k:{-1,1}){
 float a=x+k*.64;
 V p={a,2.54,4.39};rod(p-Z*.71,p,.091,steel,12);
 for(int j=0;j<24;j++){
 float t=j*pi/12;
 V v={cosf(t),sinf(t),0},w={cosf(t+pi/12),sinf(t+pi/12),0};
 rod(p+v*.31,p+w*.31,.038,red,7);
 if(j%6==0)rod(p,p+v*.31,.019,red,6);}
 rod(p+.46*Y-.7*Z,p+.46*Y,.112,black,24);
 rod(p+.46*Y,p+.46*Y+.026*Z,.099,white,24);
 rod(p+.46*Y+.03*Z,p+.51*Y+.03*Z+.05*X,.011,black,6);}
 box(x-1.82,1.39,4.36,1.01,2.69,.69,steel);
 box(x-1.82,1.42,4.72,.93,2.48,.07,white);
 box(x-1.82,1.97,4.77,.71,.5,.05,navy);
 for(int j=0;j<4;j++){
 box(x-1.82,1.81+.079*j,4.803,.26+.079*j,.019,.02,led);
 for(int k=0;k<3;k++)rod(V{x-2.1f+.179f*j,1.58f-k*.154f,4.76},V{x-2.1f+.179f*j,1.58f-k*.154f,4.83},.047,k==0?(j==1?warm:Paint(0x27ff60,5)):black);}
 for(int j=0;j<7;j++)box(x-1.82,.41+.054*j,4.769,.73,.026,.018,black);
 for(int s:{-1,1}){
 box(x,.021,4.51+s*1.14,6.12,.027,.084,yellow);
 for(int j=0;j<6;j++)
 block(V{x-2.54f+j*1.02f,.041,5.86},X*.49,Y*.02,V{.11,0,.19},yellow);}
 flush();}
}
