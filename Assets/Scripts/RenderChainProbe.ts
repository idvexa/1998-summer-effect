@component()
export class RenderChainProbe extends APJS.BasicScriptComponent {
  @serializeProperty imaging!: APJS.Material;
  @serializeProperty grain!: APJS.Material;
  @serializeProperty bloomHost!: APJS.SceneObject;
  @serializeProperty boost: boolean = false;
  @serializeProperty colorGain: number = 3;
  @serializeProperty boostExposure: number = -0.65;
  @serializeProperty report: boolean = true;
  private seconds: number = 0;
  private reportTime: number = 0;
  onUpdate(dt: number): void {
    this.seconds += Math.max(0, dt);
    this.reportTime += Math.max(0, dt);
    if (!this.imaging || !this.grain || !this.bloomHost) return;
    // Diagnostic input amplification only; the original Shader and FilmProbe stay unchanged.
    if (this.boost) {
      this.imaging.setFloat("_ColorStrength", this.colorGain);
      this.imaging.setFloat("_Exposure", this.boostExposure);
    }
    if (this.report && this.reportTime >= 0.5) {
      this.reportTime = 0;
      const pp = this.bloomHost.getComponent("PostProcess") as APJS.PostProcess;
      const b = pp ? pp.bloom : null;
      console.log("[RenderChainProbe] " + JSON.stringify({
        time: this.seconds, boost: this.boost,
        color: this.imaging.getFloat("_ColorStrength"),
        exposure: this.imaging.getFloat("_Exposure"),
        halo: this.imaging.getFloat("_Halo"),
        radius: this.imaging.getFloat("_Radius"),
        grain: this.grain.getFloat("_Strength"),
        size: this.grain.getFloat("_Size"),
        clock: this.grain.getFloat("_Clock"),
        storedImagingMainTex: !!this.imaging.getTexture("_MainTex"),
        storedGrainMainTex: !!this.grain.getTexture("_MainTex"),
        bloom: b ? { enabled: b.enabled, intensity: b.intensity,
          threshold: b.threshold, softKnee: b.softKnee, diffuse: b.diffuse,
          clamp: b.clamp, fastMode: b.fastMode } : null
      }));
    }
  }
}