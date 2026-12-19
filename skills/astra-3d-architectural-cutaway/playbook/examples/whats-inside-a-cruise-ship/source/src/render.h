void fail(NSError *err){if(err){fprintf(stderr,"%s\n",err.localizedDescription.UTF8String);exit(1);}}
int main(int argc,char**argv){@autoreleasepool{
 if(argc<5){fprintf(stderr,"width first count step [samples]\n");return 1;}
 int w=atoi(argv[1]),h=w*16/9,first=atoi(argv[2]),count=atoi(argv[3]),step=atoi(argv[4]),samples=argc>5?atoi(argv[5]):1;
 ship();splitShell();flush();fprintf(stderr,"%lu triangles\n",vs.size()/3);
 id<MTLDevice> dev=MTLCreateSystemDefaultDevice();if(!dev){fprintf(stderr,"Metal unavailable\n");return 1;}
 NSError *err=nil;
 NSString *src=[NSString stringWithContentsOfFile:@"src/ocean.metal" encoding:NSUTF8StringEncoding error:&err];fail(err);
 auto lib=[dev newLibraryWithSource:src options:nil error:&err];fail(err);
 auto queue=[dev newCommandQueue];
 auto buf=[dev newBufferWithBytes:vs.data() length:vs.size()*sizeof(Vert) options:MTLResourceStorageModeShared];
 vs.clear();vs.shrink_to_fit();
 auto tex=[&](int a,int b,MTLPixelFormat f,bool out=false){
 auto d=[MTLTextureDescriptor texture2DDescriptorWithPixelFormat:f width:a height:b mipmapped:NO];
 d.usage=MTLTextureUsageShaderRead|MTLTextureUsageRenderTarget;
 d.storageMode=out?MTLStorageModeShared:MTLStorageModePrivate;return [dev newTextureWithDescriptor:d];};
 auto depth=tex(w,h,MTLPixelFormatDepth32Float),shadow=tex(4096,4096,MTLPixelFormatDepth32Float),col=tex(w,h,MTLPixelFormatRGBA16Float),out=tex(w,h,MTLPixelFormatRGBA8Unorm,true);
 auto pipeline=[&](NSString *v,NSString *f,MTLPixelFormat c,bool z){
 auto p=[MTLRenderPipelineDescriptor new];p.vertexFunction=[lib newFunctionWithName:v];if(f)p.fragmentFunction=[lib newFunctionWithName:f];
 p.colorAttachments[0].pixelFormat=c;
 if(z)p.depthAttachmentPixelFormat=depth.pixelFormat;
 auto state=[dev newRenderPipelineStateWithDescriptor:p error:&err];fail(err);return state;};
 auto light=pipeline(@"sunVS",@"cut",MTLPixelFormatInvalid,true),model=pipeline(@"vs",@"shade",col.pixelFormat,true),ocean=pipeline(@"full",@"sea",col.pixelFormat,true),post=pipeline(@"full",@"grade",out.pixelFormat,false);
 auto dd=[MTLDepthStencilDescriptor new];dd.depthWriteEnabled=YES;dd.depthCompareFunction=MTLCompareFunctionLessEqual;
 auto ds=[dev newDepthStencilStateWithDescriptor:dd];
 vector<unsigned char> pixels(w*h*4);vector<unsigned short> acc(w*h*4);
 float last=-2;double begin=CFAbsoluteTimeGetCurrent();
 for(int fr=0;fr<count;fr++){@autoreleasepool{
 int frame=first+fr*step;
 for(int r=0;r<samples;r++){@autoreleasepool{
 Uniform u=camera((frame+.34f*((r+.5f)/samples-.5f))/30);u.scale=h/1920.f;
 if(samples>1){u.jx=((r+.5f)/samples-.5f)*2/w;u.jy=(((r*(samples==4?3:(samples==8?3:(samples==12?5:(samples==16?7:1)))))%samples+.5f)/samples-.5f)*2/h;}
 auto cb=[queue commandBuffer];
 for(int pass=0;pass<3;pass++){
 if(pass==0&&last==u.open) continue;
 auto d=[MTLRenderPassDescriptor renderPassDescriptor];
 if(pass<2){d.depthAttachment.texture=pass==0?shadow:depth;d.depthAttachment.loadAction=MTLLoadActionClear;d.depthAttachment.storeAction=MTLStoreActionStore;d.depthAttachment.clearDepth=1;}
 if(pass>0){d.colorAttachments[0].texture=pass==1?col:out;d.colorAttachments[0].loadAction=MTLLoadActionDontCare;d.colorAttachments[0].storeAction=MTLStoreActionStore;}
 auto e=[cb renderCommandEncoderWithDescriptor:d];
 [e setVertexBytes:&u length:sizeof(u) atIndex:1];[e setFragmentBytes:&u length:sizeof(u) atIndex:1];
 if(pass<2){
 [e setDepthStencilState:ds];[e setRenderPipelineState:pass==0?light:model];[e setVertexBuffer:buf offset:0 atIndex:0];
 if(pass==1)[e setFragmentTexture:shadow atIndex:0];
 for(auto &c:chunks){
 if(pass==1&&u.open>.999&&u.time>7&&u.time<20){
 V p=(c.hi+c.lo)*.5-u.eye,s=(c.hi-c.lo)*.5;
 auto outside=[&](V a){return dot(p,a)>dot(simd_abs(a),s)+2;};
 V f=u.fwd*u.fov;
 if(outside(u.right-f*u.aspect)||outside(-u.right-f*u.aspect)||outside(u.up-f)||outside(-u.up-f))continue;}
 [e drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:c.start vertexCount:c.count];}
 if(pass==1){[e setRenderPipelineState:ocean];[e drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:0 vertexCount:3];}
 }else{
 [e setRenderPipelineState:post];[e setFragmentTexture:col atIndex:0];[e setFragmentTexture:depth atIndex:1];
 [e drawPrimitives:MTLPrimitiveTypeTriangle vertexStart:0 vertexCount:3];}
 [e endEncoding];}
 last=u.open;[cb commit];[cb waitUntilCompleted];fail(cb.error);
 [out getBytes:pixels.data() bytesPerRow:w*4 fromRegion:MTLRegionMake2D(0,0,w,h) mipmapLevel:0];
 if(samples>1)for(size_t i=0;i<pixels.size();i++){acc[i]=(r?acc[i]:0)+pixels[i];if(r==samples-1)pixels[i]=(acc[i]+samples/2)/samples;}
 }}
 fwrite(pixels.data(),1,pixels.size(),stdout);
 if(fr%30==0||fr==count-1)fprintf(stderr,"frame %d | %.2f s\n",frame,CFAbsoluteTimeGetCurrent()-begin);
 }}
}}
