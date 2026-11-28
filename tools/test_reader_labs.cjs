const assert=require('node:assert/strict');
const p=require('../assets/reader/lab-math.js');
const near=(a,b)=>assert.ok(Math.abs(a-b)<1e-12,`${a} != ${b}`);
near(p.polarization(0,0,1).transmitted,1);
near(p.polarization(0,90,1).transmitted,0);
near(p.polarization(0,45,1).transmitted,.5);
near(p.polarization(33,78,.2).transmitted,.1);
near(p.polarization(33,78,0).transmitted,0);
for(let a=0;a<=180;a++)for(let b=0;b<=180;b+=5){const q=p.polarization(a,b,.7);near(q.horizontal**2+q.vertical**2,.7);assert.ok(q.transmitted>=0&&q.transmitted<=.7);near(q.probability,p.polarization(b,a,1).probability);}
near(p.interference(0).p0,1);near(p.interference(180).p1,1);near(p.interference(90).p0,.5);near(p.interference(270).p1,.5);near(p.interference(360).p0,1);
for(let phi=0;phi<=360;phi++){const q=p.interference(phi);near(q.p0+q.p1,1);near(q.p0,((1+Math.cos(phi*Math.PI/180))**2+Math.sin(phi*Math.PI/180)**2)/4);assert.ok(q.p0>=0&&q.p0<=1&&q.p1>=0&&q.p1<=1);}
console.log('PASS: polarization boundaries, projection norm, symmetry, intensity scaling; MZI amplitude cross-check, limits and 361-point normalization.');
