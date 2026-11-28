// Shared pure equations: browser demonstration and Node regression tests.
const PhaseKeepPhysics = Object.freeze({
 polarization(incident, analyzer, intensity) {
  const angle=(incident-analyzer)*Math.PI/180;
  const probability=Math.cos(angle)**2;
  return {probability,transmitted:intensity*probability,
   horizontal:Math.sqrt(intensity)*Math.cos(incident*Math.PI/180),
   vertical:Math.sqrt(intensity)*Math.sin(incident*Math.PI/180)};
 },
 interference(degrees) {
  const half=degrees*Math.PI/360;
  return {p0:Math.cos(half)**2,p1:Math.sin(half)**2};
 }
});
if(typeof module!=='undefined'&&module.exports) module.exports=PhaseKeepPhysics;
