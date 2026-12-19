// Procedural stereo sound design, output interleaved f32le at 48 kHz.
#include <algorithm>
#include <cmath>
#include <cstdio>
#include <vector>
using namespace std;
constexpr int rate=48000,N=24*rate;
constexpr double tau=6.283185307179586;
double wave(double f){return sin(tau*f);}
double smooth(double x){x=clamp(x,0.,1.);return x*x*(3-2*x);}
double bump(double x){return exp(-x*x);}
struct Noise{
 unsigned seed;
 double sample(){seed=seed*1664525+1013904223;return seed/2147483648.-1;}
};
struct Low{
 double state=0;
 double run(double input,double hz){
 return state+=(input-state)*(1-exp(-tau*hz/rate));}
};
struct Echo{
 int idx=0;vector<double> v;double lp=0;
 Echo(int n):v(n){}
 double run(double x){
 double d=v[idx];lp+=.41*(d-lp);v[idx]=x+.72*lp;idx=(idx+1)%v.size();return d;}
};
struct Resonance{double start,hz,decay,amp,pan;};
Resonance rings[]={
 {3.06,148,.54,.013,-.5},{5.19,222,.7,.014,.66},
 {8.89,879,.75,.012,.27},{9.24,1319,.98,.009,-.45},
 {10.78,1771,.39,.007,-.6},{11.16,2431,.22,.007,.55},{11.21,3372,.13,.005,.38},
 {11.83,1549,.41,.008,-.23},{11.865,2044,.31,.006,-.2},
 {12.27,2991,.23,.006,-.7},{14.69,693,.19,.017,-.43},{14.77,534,.21,.013,-.5},
 {15.72,1076,.33,.009,.5},{16.23,313,.49,.014,.2},{17.01,172,.38,.012,.08},
 {21.56,164,.64,.014,.5},{23.37,110,.57,.024,-.28}};
int main(){
 vector<float> out(2*N);
 for(int channel=0;channel<2;channel++){
 int side=2*channel-1;
 Noise air{unsigned(492+channel)},spray{unsigned(2228-channel)},rumble{3377};
 Echo echoes[]={Echo(2131+167*channel),Echo(2879-channel*282),Echo(3371-channel*145),Echo(4019+channel*372)};
 Low l1,l2,l3,l4,l5,l6,l7,l8,hp;
 for(int i=0;i<N;i++){
 double t=double(i)/rate;
 auto window=[&](double a,double b,double r){return smooth((t-a)/r)*smooth((b-t)/r);};
 double sea=1-window(6.74,20.83,1.87),atrium=window(7.1,14.7,1.69);
 double galley=window(13.69,16.74,.69),engine=window(15.82,20.51,1.25);
 double rush=0,piston=0,impulse=0;
 for(double a:{4.14,7.24,8.77,10.62,12.46,14.41,16.54,19.98,22.45}){
 double width=(a==4.14||a==22.45)?.86:(a==19.98?.65:.38);
 double u=(t-a)/width;
 double emphasis=(a==4.14||a>19)?1.:.56;
 rush+=emphasis*bump(u-.07*side);
 if(width>.55){
 piston+=bump(u);
 impulse+=.044*bump((u-.4)*1.91)*wave(48*t+2.85*exp(-u*u));}}
 double x=air.sample(),s=spray.sample(),m=rumble.sample();
 double wind=l1.run(x,370)-l2.run(x,47);
 double gust=.53+.23*wave(t*.217+.087*side)+.12*wave(t*.535+.12*side)+.07*wave(t*1.26);
 double surf=l3.run(s,2650+1100*gust)-l4.run(s,726);
 double deep=l5.run(m,113)-l6.run(m,26);
 double steam=l7.run(x,7100)-l8.run(x,2820);
 double bed=wind*(.044+sea*.158+engine*.163+galley*.107)+deep*(.38+.34*sea+.42*engine);
 bed+=sea*(surf*(.025+.091*gust)+steam*.026*gust);
 bed+=rush*(deep*.59+wind*.281+surf*.032)+impulse;
 bed+=piston*(.021*wave(t*82.4+.6*wave(t*.45))+.011*wave(t*165));
 double motorPhase=28.93*t+.015*wave(t*.93);
 double motor=wave(motorPhase)*.046+wave(2*motorPhase+.32)*.031+wave(motorPhase*3+.17*side)*.019+wave(motorPhase*6)*.008;
 double beats=pow(.5+.5*wave(6.26*t),5.);
 bed+=engine*(1.16*motor+.145*wind*beats+.031*surf+.006*wave(231*t+.16*wave(t*4)));
 bed+=galley*(.042*steam*(.6+.35*wave(.9*t))+.07*surf+.009*wave(t*119.8));
 bed+=.016*wave(55*t+.11*wave(.18*t))+.011*wave(82.407*t+.07*side+.074*wave(.168*t));
 double room=atrium*(.012*wave(164.814*t+.06*wave(.48*t))+.009*wave(220*t+.09*side)+.006*wave(329.63*t+.12*side));
 for(auto r:rings){
 double u=t-r.start-.00021*side*r.pan;
 if(u>=0&&u<4*r.decay){
 double e=smooth(u/.004)*exp(-u/r.decay);
 room+=r.amp*(1+side*r.pan)*e*(wave(u*r.hz)+.31*wave(u*r.hz*2.024)+.26*s*exp(-u*68));}}
 double reflections=0;for(auto &delay:echoes)reflections+=delay.run(room+.2*impulse);
 double a=bed+room+reflections*.206;
 a-=hp.run(a,23);
 out[i*2+channel]=float(tanh(2.1*a)*window(0,24,.142));}}
 fwrite(out.data(),sizeof(float),out.size(),stdout);
}
