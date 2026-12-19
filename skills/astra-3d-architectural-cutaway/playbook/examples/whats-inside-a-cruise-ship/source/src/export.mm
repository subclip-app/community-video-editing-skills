// Generate grouped, indexed geometry for the exchange scene.
#define EXPORT_ONLY
#include "main.mm"
#include <map>
#include <string>
#include <unordered_map>
using namespace std;
struct ExportVertex {float p[3],n[3];bool operator==(const ExportVertex& b)const{return !memcmp(this,&b,sizeof(ExportVertex));}};
struct Hash{size_t operator()(const ExportVertex& p)const{return hash<string_view>()(string_view((const char*)&p,sizeof(p)));}};
struct Mesh{
 vector<ExportVertex> points;
 unordered_map<ExportVertex,unsigned,Hash> index;
 vector<unsigned> triangles;
 void add(Vert v){
 ExportVertex p;memcpy(p.p,&v.p,12);memcpy(p.n,&v.n,12);
 auto a=index.emplace(p,points.size());if(a.second)points.push_back(p);
 triangles.push_back(a.first->second);}
};
int main(){
 ship();
 map<tuple<string,int,int>,Mesh> groups;
 for(size_t i=0;i<vs.size();i+=3){
 Vert v=vs[i];V p=(v.p+vs[i+1].p+vs[i+2].p)/3;
 string name=v.part?"Sliding shell":v.anim>0?"Forward lift":v.anim<0?"Aft lift":
 p.y>44?"Sun deck":abs(p.x)>30||p.z>6.2||p.z< -16?"Fixed exterior":
 p.y>30.5?"Atrium":p.y>23.7?"Dining":p.y>16.9?"Suites":p.y>10.1?"Galley":"Engine hall";
 auto &m=groups[{name,v.color,int(v.mat)}];
 V n=cross(vs[i+1].p-v.p,vs[i+2].p-v.p);
 if(length_squared(n)<1e-15)continue;
 bool rev=dot(n,v.n)<0;
 for(int j:{0,rev?2:1,rev?1:2}){
 Vert a=vs[i+j];
 if(v.anim)a.p.y+=4.88+v.anim*3.2;
 m.add(a);}
 }
 for(auto &[key,m]:groups){
 if(!m.points.size())continue;
 V lo={1e5,1e5,1e5},hi=-lo;
 for(auto &pt:m.points)for(int j=0;j<3;j++){lo[j]=std::min(float(lo[j]),pt.p[j]);hi[j]=std::max(float(hi[j]),pt.p[j]);}
 printf("%s,%d,%d,%lu,%lu,%.9g,%.9g,%.9g,%.9g,%.9g,%.9g\n",get<0>(key).c_str(),get<1>(key),get<2>(key),m.points.size(),m.triangles.size(),lo.x,lo.y,lo.z,hi.x,hi.y,hi.z);
 fwrite(m.points.data(),sizeof(ExportVertex),m.points.size(),stdout);
 fwrite(m.triangles.data(),4,m.triangles.size(),stdout);}
}
