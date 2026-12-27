import * as T from 'three';
import {HumanModel} from '../entities/RemotePlayers.js';
import type {GameStateLike} from '../multiplayer/NetClient.js';
export class Lineup{
 private scene=new T.Scene();
 private camera=new T.PerspectiveCamera(35,1,.05,40);
 private models=new Map<string,HumanModel>();
 private bg=new T.Texture();
 constructor(){
  this.scene.background=new T.Color(0x101921);
  this.scene.fog=new T.FogExp2(0x17242b,.045);
  this.scene.add(new T.HemisphereLight(0xe1f3ff,0xa09886,2.2));
  const key=new T.DirectionalLight(0xffdeb1,3.2);key.position.set(3,4,4);this.scene.add(key);
  const court=new T.TextureLoader().load('/court.webp');
  court.colorSpace=T.SRGBColorSpace;this.scene.background=court;
  const edge=new T.PointLight(0x8fe6ff,12,9);edge.position.set(-2,2.4,-1.5);this.scene.add(edge);
  const glow=new T.PointLight(0xff9a5c,5,7);glow.position.set(2.5,1.8,-1.4);this.scene.add(glow);

 }
 clear(){for(const m of this.models.values()){this.scene.remove(m.root);m.dispose()}this.models.clear()}
 draw(renderer:T.WebGLRenderer,state:GameStateLike,time:number){
  const ids:string[]=[];state.players.forEach((p,id)=>{if(p.connected)ids.push(id)});
  for(const [id,m] of this.models)if(!ids.includes(id)){this.scene.remove(m.root);m.dispose();this.models.delete(id)}
  const w=innerWidth,h=innerHeight,portrait=w<h;
  const vw=portrait?w:w-Math.min(400,w*.45),vh=portrait?h*.42:h;
  this.camera.aspect=vw/vh;
  const gap=1.25;
  const distance=Math.max(4.45,(ids.length*gap+.35)/(.61*this.camera.aspect));
  this.camera.position.set(0,1.43,distance);this.camera.lookAt(0,1.07,0);this.camera.updateProjectionMatrix();
  ids.forEach((id,i)=>{
    const p=state.players.get(id)!;let m=this.models.get(id);
    if(!m){m=new HumanModel(p.color||'#688e8d',this.bg);m.dressForLobby();this.models.set(id,m);this.scene.add(m.root)}
    m.wear(p.kit??0);m.setLabel(p.name,p.ready?'escaped':'ok',false);
    const x=(i-(ids.length-1)/2)*gap;
    m.root.position.set(x,0,-Math.abs(x)*.1);
    m.root.rotation.y=Math.PI-x*.084+Math.sin(time*.85+i)*.044;
    m.root.scale.y=1+.006*Math.sin(time*2+i);
    m.animate(.03,{moving:false,sprinting:false,crouching:false,downed:false,interacting:false,flashlight:false,speed:0});
  });
  const size=renderer.getSize(new T.Vector2());
  renderer.setViewport(0,size.y*(1-vh/h),size.x*vw/w,size.y*vh/h);
  renderer.render(this.scene,this.camera);
  renderer.setViewport(0,0,size.x,size.y);
 }
}
