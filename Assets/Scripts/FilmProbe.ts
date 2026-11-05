@component()
export class FilmProbe extends APJS.BasicScriptComponent {
  @header("暖暗胶片模块开关")
  @serializeProperty @tooltip("总开关；关闭后用于原画对照。")
  effectOn: boolean = true;
  @serializeProperty colorOn: boolean = true;
  @serializeProperty grainOn: boolean = true;
  @serializeProperty bloomOn: boolean = true;
  @serializeProperty halationOn: boolean = true;

  @header("成像控制")
  @serializeProperty @slider(0,1,0.05) @tooltip("整体强度，0为原画。")
  strength: number = 1;
  @serializeProperty @slider(0,1,0.05) @tooltip("负片启发式色彩响应强度；保护中性灰与肤色。")
  colorStrength: number = 1;
  @serializeProperty @slider(-1,1,0.05) @tooltip("曝光补偿，单位为档。")
  exposure: number = -0.32;
  @serializeProperty @slider(0,1,0.05) @tooltip("末端动态颗粒强度。")
  grainStrength: number = 0.42;
  @serializeProperty @slider(0.6,1.8,0.1) @tooltip("颗粒尺度，按当前输出像素计算。")
  grainSize: number = 0.9;
  @serializeProperty @slider(0,1,0.05) @tooltip("中性光学泛光；仅扩散明亮区域。")
  bloomStrength: number = 0.14;
  @serializeProperty @slider(0,1,0.05) @tooltip("高光外缘的暖色晕染强度。")
  halationStrength: number = 0.45;
  @serializeProperty @slider(0.5,2,0.1) @tooltip("光晕尺度；同时调节窄晕染与宽泛光。")
  glowScale: number = 1;

  @header("高级验证")
  @serializeProperty @dropDown([["摄像头",0],["高光灰阶",1],["中性灰与肤色测试条",2]])
  diagnosticMode: number = 0;
  @serializeProperty freezeTime: boolean = false;
  @serializeProperty profile: boolean = false;

  @header("资源绑定")
  @serializeProperty material!: APJS.Material;
  @serializeProperty grainMaterial!: APJS.Material;
  @serializeProperty bloomHost!: APJS.SceneObject;
  private elapsed: number = 0;
  private perfSeconds: number = 0;
  private perfFrames: number = 0;
  private cached: number[] = [-1,-1,-1,-9,-1,-1,-1,-1,-1];

  private clamp(x: number, lo: number, hi: number): number {
    return Math.max(lo,Math.min(hi,x));
  }
  onUpdate(dt: number): void {
    if (!this.material || !this.grainMaterial || !this.bloomHost) return;
    const master = this.effectOn ? this.clamp(this.strength,0,1) : 0;
    const color = this.clamp(this.colorStrength,0,1);
    const exposure = this.clamp(this.exposure,-1,1);
    const grain = this.clamp(this.grainStrength,0,1);
    const size = this.clamp(this.grainSize,0.6,1.8);
    const bloom = this.clamp(this.bloomStrength,0,1);
    const halo = this.clamp(this.halationStrength,0,1);
    const scale = this.clamp(this.glowScale,0.5,2);
    const diag = Math.round(this.clamp(this.diagnosticMode,0,2));
    const flags = (this.colorOn ? 1 : 0)+(this.grainOn ? 2 : 0)+(this.bloomOn ? 4 : 0)+(this.halationOn ? 8 : 0)+diag*16;
    const p = this.cached;
    if (p[0]!==flags || p[1]!==master || p[2]!==color || p[3]!==exposure || p[4]!==grain || p[5]!==size || p[6]!==bloom || p[7]!==halo || p[8]!==scale) {
      this.material.setFloat("_ColorStrength",this.colorOn ? color*master : 0);
      this.material.setFloat("_Exposure",this.colorOn ? exposure*master : 0);
      this.material.setFloat("_Halo",this.halationOn ? halo*master : 0);
      this.material.setFloat("_Radius",scale);
      this.material.setFloat("_Diagnostic",diag);
      this.grainMaterial.setFloat("_Strength",this.grainOn ? grain*master : 0);
      this.grainMaterial.setFloat("_Size",size);
      const pp = this.bloomHost.getComponent("PostProcess") as APJS.PostProcess;
      if (pp && pp.bloom) {
        const b = pp.bloom;
        b.enabled = this.bloomOn && master>0;
        b.intensity = 1.1*bloom*master;
        b.threshold = 0.72;
        b.softKnee = 0.10;
        b.diffuse = this.clamp(2.2*scale,1,7);
        b.clamp = 3;
        b.color = new APJS.Color(1,1,1,1);
      }
      p[0]=flags; p[1]=master; p[2]=color; p[3]=exposure;
      p[4]=grain; p[5]=size; p[6]=bloom; p[7]=halo; p[8]=scale;
    }
    if (!this.freezeTime) this.elapsed += Math.max(0,dt);
    if (master>0 && this.grainOn) this.grainMaterial.setFloat("_Clock",this.freezeTime ? 0 : this.elapsed);
    if (this.profile) {
      this.perfSeconds += dt;
      this.perfFrames += 1;
      if (this.perfSeconds>=2) {
        console.log("[Summer1998Perf] effect=" + this.effectOn + " frames=" + this.perfFrames + " seconds=" + this.perfSeconds + " editorUpdateFps=" + (this.perfFrames/this.perfSeconds) + " grainClock=" + this.grainMaterial.getFloat("_Clock"));
        this.perfSeconds=0; this.perfFrames=0;
      }
    } else {
      this.perfSeconds=0; this.perfFrames=0;
    }
  }
}


