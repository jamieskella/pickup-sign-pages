/* The arrivals hall behind the homepage.
   A dark hall, a crowd, and one phone holding up a name. The phone is the only light.
   Plain WebGL2, no libraries. Everything here is decoration: the page's words are all in the HTML,
   and the page works without this file. */
(function () {
  'use strict';

  var canvas = document.getElementById('hall');
  if (!canvas) return;
  var root = document.documentElement;
  var calm = matchMedia('(prefers-reduced-motion: reduce)');
  var gl = canvas.getContext('webgl2', { antialias: true, stencil: true, alpha: false, powerPreference: 'high-performance' });
  if (!gl) { root.classList.add('no-hall'); return; }

  /* ---------- the app's 22 background colours, in the app's order ---------- */
  var COLOURS = ['#000000', '#FFFFFF', '#FFCB00', '#CC0000', '#003580', '#1A3A2A', '#8B1A1A', '#E8840A', '#006B6B', '#B8960C',
    '#1B1B2F', '#B5334A', '#E8600A', '#81D8D0', '#2D4D2A', '#5C2D82', '#BB2649', '#FF3EA5', '#1A47CC', '#7A5C3A', '#1A1A1A', '#F5F0E8'];
  var YELLOW = 2;
  var NAMES = ['Anastasia Papadopoulos', 'J. Smith', 'Dr María José de la Cruz', 'The Fitzgerald Wedding Party', 'Li Wei', 'Christopher Montgomery-Hughes'];
  function rgb(hex) { return [1, 3, 5].map(function (i) { return parseInt(hex.substr(i, 2), 16) / 255; }); }
  function ink(hex) {
    var l = rgb(hex).map(function (c) { return c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4); });
    return 0.2126 * l[0] + 0.7152 * l[1] + 0.0722 * l[2] > 0.1791 ? '#000000' : '#FFFFFF';
  }

  /* ---------- small maths ---------- */
  function clamp(x, a, b) { return x < a ? a : x > b ? b : x; }
  function mix(a, b, t) { return a + (b - a) * t; }
  function ease(t) { t = clamp(t, 0, 1); return t * t * (3 - 2 * t); }
  function mul(a, b) {
    var o = new Float32Array(16);
    for (var c = 0; c < 4; c++) for (var r = 0; r < 4; r++)
      o[c * 4 + r] = a[r] * b[c * 4] + a[4 + r] * b[c * 4 + 1] + a[8 + r] * b[c * 4 + 2] + a[12 + r] * b[c * 4 + 3];
    return o;
  }
  function norm(v) { var l = Math.hypot(v[0], v[1], v[2]) || 1; return [v[0] / l, v[1] / l, v[2] / l]; }
  function cross(a, b) { return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]; }
  function dot(a, b) { return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]; }
  function look(e, t) {
    var z = norm([e[0] - t[0], e[1] - t[1], e[2] - t[2]]), x = norm(cross([0, 1, 0], z)), y = cross(z, x);
    return new Float32Array([x[0], y[0], z[0], 0, x[1], y[1], z[1], 0, x[2], y[2], z[2], 0, -dot(x, e), -dot(y, e), -dot(z, e), 1]);
  }
  function lens(fov, aspect, sx, sy) {
    var f = 1 / Math.tan(fov * Math.PI / 360), n = 0.5, r = 220;
    return new Float32Array([f / aspect, 0, 0, 0, 0, f, 0, 0, -sx, -sy, (r + n) / (n - r), -1, 0, 0, 2 * r * n / (n - r), 0]);
  }

  /* ---------- shaders ---------- */
  var COMMON = `#version 300 es
  precision highp float;
  uniform mat4 uVP; uniform vec3 uEye, uLight; uniform vec2 uRes, uC; uniform vec4 uA, uB;
  uniform float uWipe, uFlood, uPower, uReach, uRoll, uScrimX, uScrimY; uniform vec3 uPhone; uniform vec2 uHalf;
  float ring(){ vec2 d=(gl_FragCoord.xy/uRes-uC)*vec2(uRes.x/uRes.y,1.); return length(d); }
  vec4 hue(){ return mix(uA,uB,smoothstep(uWipe,uWipe-.03,ring())); }
  vec3 glow(vec4 s){ return mix(vec3(.92,.94,1.)*.8, s.rgb, s.a); }
  float flood(vec4 s){ return smoothstep(uFlood,uFlood-.7,ring())*s.a; }
  vec3 base(vec4 s){ return mix(vec3(.022,.021,.024), s.rgb, flood(s)); }
  vec3 wall(vec4 s){ vec2 d=(gl_FragCoord.xy/uRes-uC)*vec2(uRes.x/uRes.y,1.); return base(s)+glow(s)*uPower*.17*exp(-dot(d,d)*4.5)*(1.-flood(s)); }
  float grain(){ return fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5; }
  vec3 finish(vec3 c, vec4 s){
    vec2 p=gl_FragCoord.xy/uRes;
    float k=max(abs(uScrimX)*smoothstep(.62,.30,uScrimX<0.?1.-p.x:p.x), uScrimY*smoothstep(.56,.36,p.y));
    return mix(c,base(s),k)+grain()*.012*(1.-flood(s));
  }`;
  var FS_HEAD = COMMON + '\nout vec4 o;\n';
  // vertex shaders can't read gl_FragCoord, so they get their own header
  var VS_HEAD = `#version 300 es
  precision highp float;
  uniform mat4 uVP; uniform vec3 uEye, uLight, uPhone; uniform vec2 uHalf; uniform float uRoll;
  `;
  var PERSON = `
  layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in float aPart;
  layout(location=3) in vec4 iA; layout(location=4) in vec4 iB;
  void turn(inout vec3 p, inout vec3 n, float y, float a){
    float c=cos(a),s=sin(a); p.y-=y; p.yz=vec2(p.y*c-p.z*s,p.y*s+p.z*c); p.y+=y; n.yz=vec2(n.y*c-n.z*s,n.y*s+n.z*c); }
  void pose(out vec3 p, out vec3 n){
    p=aP; n=aN; float w=iB.w, ph=iA.w;
    if(aPart==1.||aPart==2.){
      float k=ph+(aPart==2.?3.14159:0.), bend=max(0.,sin(k+2.1))*.95*w*smoothstep(.62,.42,aP.y);
      turn(p,n,.50,bend); turn(p,n,.93,-sin(k)*.46*w);
    } else if(aPart==3.||aPart==4.){
      float k=ph+(aPart==3.?3.14159:0.); turn(p,n,1.42,-sin(k)*.42*w);
    } else if(aPart==6.){ turn(p,n,1.42,.42); }
    else if(aPart==7.){ float f=smoothstep(1.,.5,aP.y); p.z+=sin(ph)*sign(p.x)*.10*f*w; }
    if(aPart!=5.) p.y+=abs(cos(ph))*.035*w;
    p*=vec3(iB.x,iB.y,iB.x);
    float c=cos(iA.z),s=sin(iA.z); p.xz=vec2(p.x*c+p.z*s,-p.x*s+p.z*c); n.xz=vec2(n.x*c+n.z*s,-n.x*s+n.z*c);
    p.xz+=iA.xy; }`;
  var SRC = {
    back: [VS_HEAD + 'void main(){ vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2); gl_Position=vec4(p*2.-1.,.9999,1.); }',
      FS_HEAD + `void main(){ vec4 s=hue(); vec3 c=wall(s); o=vec4(finish(c,s),1.); }`],
    floor: [VS_HEAD + 'layout(location=0) in vec3 aP; out vec3 w; void main(){ w=aP; gl_Position=uVP*vec4(aP,1.); }',
      FS_HEAD + `in vec3 w; uniform sampler2D uTex;
      void main(){
        vec4 s=hue(); float fl=flood(s); vec3 L=glow(s);
        vec2 p=w.xz; float d=length(vec2(max(abs(p.x)-uHalf.x*.55,0.),p.y));
        float lit=uPower*smoothstep(-1.2,3.2,p.y)/(1.+pow(d/uReach,2.3));
        vec3 c=vec3(.022,.021,.024)+L*lit;
        c=mix(c,s.rgb,fl);
        vec2 g=abs(fract(w.xz/vec2(3.2)-.5)-.5)*3.2, fw=fwidth(w.xz);
        float line=max(smoothstep(.02+fw.x,.02,g.x)*min(1.,.05/fw.x),smoothstep(.02+fw.y,.02,g.y)*min(1.,.05/fw.y));
        c*=1.-.16*line*(1.-fl*.75);
        vec3 I=normalize(w-uEye), R=reflect(I,vec3(0.,1.,0.));
        if(w.z>uPhone.z && R.z<-.001){
          float t=(uPhone.z-w.z)/R.z; vec2 h=(w+R*t).xy-uPhone.xy;
          float cr=cos(-uRoll),sr=sin(-uRoll); h=vec2(h.x*cr-h.y*sr,h.x*sr+h.y*cr);
          float soft=.15+t*.05; vec2 q=abs(h)-uHalf+soft;
          float inside=1.-smoothstep(0.,soft*1.6,length(max(q,0.)));
          vec3 m=textureLod(uTex,vec2(h.x/uHalf.x,-h.y/uHalf.y)*.5+.5,1.2+t*.28).rgb;
          float fres=mix(.30,.85,pow(1.-abs(I.y),3.));
          c=mix(c,m*uPower,inside*fres*exp(-t*.06)*mix(1.,.55,fl));
        }
        c=mix(c,wall(s),smoothstep(-3.,-34.,w.z));
        o=vec4(finish(c,s),1.); }`],
    person: [VS_HEAD + PERSON + 'out vec3 w,n; flat out vec2 v; void main(){ vec3 p; pose(p,n); w=p; v=vec2(iB.z,iA.w); gl_Position=uVP*vec4(p,1.); }',
      FS_HEAD + `in vec3 w,n; flat in vec2 v; uniform float uCrowd;
      void main(){
        float keep=v.x<0.?1.:uCrowd; if(keep<.03) discard; if(keep<.999 && fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))>=keep) discard;
        vec4 s=hue(); float fl=flood(s); vec3 L=glow(s), N=normalize(n), V=normalize(uEye-w), D=uLight-w;
        float dist=length(D); D/=dist; float tone=abs(v.x);
        float front=smoothstep(-2.,3.,w.z), att=uPower*front/(1.+pow(dist/(uReach*1.5),2.));
        float dif=max(dot(N,D),0.), rim=pow(1.-max(dot(N,V),0.),2.2)*max(dot(N,D)+.55,0.);
        vec3 c=mix(vec3(.012),vec3(.075),tone)+L*att*(dif*mix(.25,.8,tone)+rim*1.25);
        vec3 f=mix(s.rgb*.10,s.rgb*.34,tone)+s.rgb*(dif*.35+rim*.5)*front; 
        c=mix(c,f*(1.-.35*max(-N.y,0.)),fl);
        c=mix(c,wall(s),smoothstep(-4.,-30.,w.z)*.97);
        o=vec4(finish(c,s),1.); }`],
    shadow: [VS_HEAD + PERSON + `out float h; out vec3 w; flat out float v;
      void main(){ vec3 p,n; pose(p,n); h=p.y; p.y=max(p.y,0.); vec3 l=uLight; l.x=clamp(p.x,-uHalf.x*.45,uHalf.x*.45);
        float k=l.y/max(l.y-p.y,.3); w=vec3(l.x+(p.x-l.x)*k,.012,l.z+(p.z-l.z)*k); v=iB.z; gl_Position=uVP*vec4(w,1.); }`,
      FS_HEAD + `in float h; in vec3 w; flat in float v; uniform float uCrowd;
      void main(){ vec4 s=hue(); vec2 p=gl_FragCoord.xy/uRes;
        float k=max(abs(uScrimX)*smoothstep(.62,.30,uScrimX<0.?1.-p.x:p.x), uScrimY*smoothstep(.56,.36,p.y));
        float a=(v>=0.&&uCrowd<.03?0.:1.)*mix(.95,.16,smoothstep(.0,1.75,h))*smoothstep(-1.,3.,w.z)*(1.-k)*(v<0.?1.:uCrowd);
        o=vec4(s.rgb*.12*s.a,a*mix(1.,.62,flood(s))); }`],
    body: [VS_HEAD + `layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; out vec3 w,n;
      void main(){ float c=cos(uRoll),s=sin(uRoll); mat2 r=mat2(c,s,-s,c); w=vec3(r*aP.xy,aP.z)+uPhone; n=vec3(r*aN.xy,aN.z); gl_Position=uVP*vec4(w,1.); }`,
      FS_HEAD + `in vec3 w,n; void main(){ vec4 s=hue(); vec3 N=normalize(n),V=normalize(uEye-w); float r=pow(1.-max(dot(N,V),0.),2.);
        vec3 c=N.z>.9?vec3(.012):vec3(.10)+vec3(.55)*r+glow(s)*.12*uPower; o=vec4(finish(c,s),1.); }`],
    screen: [VS_HEAD + `layout(location=0) in vec3 aP; out vec2 q; void main(){ q=aP.xy; float c=cos(uRoll),s=sin(uRoll);
        vec3 w=vec3(mat2(c,s,-s,c)*(aP.xy*uHalf),.27)+uPhone; gl_Position=uVP*vec4(w,1.); }`,
      FS_HEAD + `in vec2 q; uniform sampler2D uTex; void main(){ vec4 s=hue(); vec2 p=abs(q*uHalf)-uHalf+.85; float d=length(max(p,0.))-.85;
        float a=1.-smoothstep(-fwidth(d),0.,d); if(a<.01) discard;
        vec3 c=texture(uTex,vec2(q.x,-q.y)*.5+.5).rgb; c*=mix(.28,1.,clamp(uPower,0.,1.));
        o=vec4(mix(vec3(.012),finish(c,s),a),1.); }`]
  };
  function build(src) {
    var p = gl.createProgram();
    [gl.VERTEX_SHADER, gl.FRAGMENT_SHADER].forEach(function (t, i) { var s = gl.createShader(t); gl.shaderSource(s, src[i]); gl.compileShader(s); gl.attachShader(p, s); s.t = t; p[i] = s; });
    gl.linkProgram(p);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getShaderInfoLog(p[0]) + gl.getShaderInfoLog(p[1]) + gl.getProgramInfoLog(p));
    var u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
    for (var i = 0; i < n; i++) { var a = gl.getActiveUniform(p, i); u[a.name] = [gl.getUniformLocation(p, a.name), a.type]; }
    return { p: p, u: u };
  }
  function set(prog, vals) {
    gl.useProgram(prog.p);
    for (var k in prog.u) {
      var v = vals[k], l = prog.u[k][0]; if (v === undefined) continue;
      switch (prog.u[k][1]) {
        case gl.FLOAT: gl.uniform1f(l, v); break; case gl.FLOAT_VEC2: gl.uniform2fv(l, v); break; case gl.FLOAT_VEC3: gl.uniform3fv(l, v); break;
        case gl.FLOAT_VEC4: gl.uniform4fv(l, v); break; case gl.FLOAT_MAT4: gl.uniformMatrix4fv(l, false, v); break; default: gl.uniform1i(l, v);
      }
    }
  }

  /* ---------- people, built from stacked ovals ---------- */
  function Mesh() { this.v = []; this.i = []; }
  // rows: [y, half-width, half-depth, x, z]; each row is an oval, joined into a skin
  Mesh.prototype.loft = function (part, rows, seg) {
    var b = this.v.length / 7, n = rows.length, k, j;
    for (k = 0; k < n; k++) {
      var r = rows[k], a = rows[Math.max(k - 1, 0)], c = rows[Math.min(k + 1, n - 1)], dy = (c[0] - a[0]) || 1e-4;
      for (j = 0; j < seg; j++) {
        var t = j / seg * 6.28318, cs = Math.cos(t), sn = Math.sin(t);
        var slope = ((a[1] - c[1]) * cs * cs + (a[2] - c[2]) * sn * sn) / Math.abs(dy) * (dy < 0 ? -1 : 1);
        var m = norm([cs * r[2], slope * Math.min(r[1], r[2]) * (dy > 0 ? 1 : -1), sn * r[1]]);
        this.v.push((r[3] || 0) + cs * r[1], r[0], (r[4] || 0) + sn * r[2], m[0], m[1], m[2], part);
      }
    }
    for (k = 0; k < n - 1; k++) for (j = 0; j < seg; j++) {
      var p = b + k * seg + j, q = b + k * seg + (j + 1) % seg; this.i.push(p, q, p + seg, q, q + seg, p + seg);
    }
    return this;
  };
  Mesh.prototype.box = function (part, x, y, z, w, h, d) {
    var me = this;
    [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, 0, 1], [0, 0, -1]].forEach(function (n) {
      var b = me.v.length / 7, u = n[0] ? [0, 0, 1] : [1, 0, 0], v = n[1] ? [0, 0, 1] : [0, 1, 0];
      [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(function (c) {
        me.v.push(x + (n[0] + u[0] * c[0]) * w, y + h / 2 + (n[1] + v[1] * c[1]) * h / 2, z + (n[2] + u[2] * c[0] + v[2] * c[1]) * d, n[0], n[1], n[2], part);
      });
      me.i.push(b, b + 1, b + 2, b, b + 2, b + 3);
    });
    return this;
  };
  function person(o) {
    var m = new Mesh(), s = o.wide || 1, g = 9;
    [-1, 1].forEach(function (d) {
      var x = d * .09, arm = function (part) {
        m.loft(part, [[.74, .001, .001, d * .245, .05], [.77, .034, .045, d * .245, .05], [.86, .036, .044, d * .245, .04], [.92, .040, .044, d * .243, .025], [1.13, .052, .056, d * .232, 0], [1.34, .062, .07, d * .205 * s, -.005], [1.43, .055, .062, d * .18 * s, -.005], [1.47, .001, .001, d * .15, 0]], 8);
      };
      m.loft(d < 0 ? 1 : 2, [[0, .001, .001, x, .05], [.01, .05, .135, x, .05], [.07, .05, .12, x, .04], [.12, .06, .07, x, 0], [.30, .066, .073, x, -.008], [.50, .072, .08, x, 0], [.75, .09, .10, x, 0], [.95, .095, .115, x * .9, 0]], g);
      arm(o.pull && d > 0 ? 6 : d < 0 ? 3 : 4);
    });
    if (o.coat) m.loft(7, [[.50, .20, .175], [.75, .19, .16], [1.0, .18 * s, .14]], 12);
    if (o.skirt) m.loft(7, [[.58, .215, .185], [.8, .185, .155], [1.02, .15, .12]], 12);
    // jacket or top: hips, waist, chest, then shoulders that slope into the neck
    m.loft(0, [[.80, .165 * s, .125], [.95, .168 * s, .13], [1.08, (o.skirt ? .145 : .162) * s, .118], [1.25, .178 * s, .125], [1.36, .196 * s, .12], [1.43, .182 * s, .10], [1.475, .12 * s, .078], [1.505, .066, .066], [1.57, .058, .062, 0, .012]], 14);
    m.loft(0, [[1.535, .02, .03, 0, .02], [1.555, .058, .075, 0, .028], [1.61, .079, .10, 0, .016], [1.68, .086, .107, 0, 0], [1.745, .078, .098, 0, -.006], [1.79, .046, .058, 0, -.008], [1.803, .001, .001, 0, -.008]], 11);
    if (o.hair) m.loft(0, [[1.36, .075, .03, 0, -.095], [1.46, .098, .05, 0, -.075], [1.60, .100, .075, 0, -.045], [1.70, .099, .095, 0, -.02], [1.78, .068, .072, 0, -.012], [1.822, .001, .001, 0, -.01]], 10);
    if (o.bun) m.loft(0, [[1.72, .001, .001, 0, -.13], [1.735, .04, .04, 0, -.13], [1.785, .046, .046, 0, -.13], [1.83, .001, .001, 0, -.12]], 8);
    if (o.cap) m.loft(0, [[1.70, .092, .15, 0, .035], [1.715, .092, .115, 0, .004], [1.77, .088, .108, 0, 0], [1.81, .05, .06, 0, -.004], [1.822, .001, .001, 0, 0]], 11);
    if (o.pack) m.loft(0, [[.96, .001, .001, 0, -.21], [.98, .13, .085, 0, -.2], [1.2, .148, .115, 0, -.215], [1.40, .13, .085, 0, -.19], [1.45, .001, .001, 0, -.18]], 11);
    if (o.pull) {
      m.box(5, .235, .07, -.60, .19, .62, .12);
      m.loft(5, [[.69, .012, .012, .235, -.55], [.90, .012, .012, .235, -.27]], 4);
    }
    return m;
  }
  var KINDS = [person({}), person({ coat: 1, pull: 1 }), person({ hair: 1, skirt: 1 }), person({ pack: 1, wide: 1.06 }), person({ pull: 1, wide: 1.05, cap: 1 }), person({ hair: 1, coat: 1, pull: 1 }), person({ bun: 1 })];

  function vao(attrs, idx) {
    var a = gl.createVertexArray(); gl.bindVertexArray(a); attrs();
    if (idx) { gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(idx), gl.STATIC_DRAW); }
    gl.bindVertexArray(null); return a;
  }
  function buffer(data, sizes) {
    gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer()); gl.bufferData(gl.ARRAY_BUFFER, new Float32Array(data), gl.STATIC_DRAW);
    var st = sizes.reduce(function (x, y) { return x + y; }, 0) * 4, off = 0;
    sizes.forEach(function (s, k) { gl.enableVertexAttribArray(k); gl.vertexAttribPointer(k, s, gl.FLOAT, false, st, off); off += s * 4; });
  }

  /* ---------- set up ---------- */
  var P = {}, W = 1, H = 1, HALF = [7.6, 3.5], small = innerWidth < 760;
  try { for (var key in SRC) P[key] = build(SRC[key]); } catch (e) { console.warn('hall:', e.message); root.classList.add('no-hall'); return; }

  var COUNT = small ? 210 : 460, folk = [];
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function spawn(p, z) { p.x = rnd(-27, 27); if (Math.random() < .35) p.x *= .5; p.z = z; p.vx = 0; p.vz = -p.pace; return p; }
  for (var i = 0; i < COUNT; i++) {
    var kid = Math.random() < .06;
    folk.push(spawn({ kind: kid ? 0 : i % KINDS.length, pace: rnd(1.0, 1.75), ph: rnd(0, 6.28), s: kid ? rnd(.6, .72) : rnd(.92, 1.08), g: rnd(.93, 1.1), tone: Math.pow(Math.random(), 2.2) * .9 + .02 }, rnd(-34, 40)));
  }
  var guest = { kind: 1, x: 3, z: 30, ph: 0, s: 1.04, g: 1, tone: -.5 };
  KINDS.forEach(function (m, k) {
    m.mine = folk.filter(function (p) { return p.kind === k; }); if (k === guest.kind) m.mine.push(guest);
    m.data = new Float32Array(m.mine.length * 8); m.buf = gl.createBuffer();
    m.vao = vao(function () {
      buffer(m.v, [3, 3, 1]);
      gl.bindBuffer(gl.ARRAY_BUFFER, m.buf); gl.bufferData(gl.ARRAY_BUFFER, m.data.byteLength, gl.DYNAMIC_DRAW);
      [3, 4].forEach(function (l, j) { gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 4, gl.FLOAT, false, 32, j * 16); gl.vertexAttribDivisor(l, 1); });
    }, m.i);
    m.n = m.i.length;
  });
  var floorVao = vao(function () { buffer([-160, 0, 80, 160, 0, 80, -160, 0, -140, 160, 0, -140], [3]); });
  var quadVao = vao(function () { buffer([-1, -1, 0, 1, -1, 0, -1, 1, 0, 1, 1, 0], [3]); });
  var phone = (function () {                       // rounded slab
    var v = [], idx = [], hw = HALF[0] + .3, hh = HALF[1] + .3, r = 1.15, ring = [], q, j;
    for (q = 0; q < 4; q++) for (j = 0; j <= 9; j++) {
      var t = (q + j / 9) * Math.PI / 2, cx = (q === 0 || q === 3 ? 1 : -1) * (hw - r), cy = (q < 2 ? 1 : -1) * (hh - r);
      ring.push([cx + Math.cos(t) * r, cy + Math.sin(t) * r, Math.cos(t), Math.sin(t)]);
    }
    var n = ring.length;
    v.push(0, 0, .26, 0, 0, 1); ring.forEach(function (p) { v.push(p[0], p[1], .26, 0, 0, 1); });
    for (j = 0; j < n; j++) idx.push(0, 1 + j, 1 + (j + 1) % n);
    var b = n + 1; ring.forEach(function (p) { v.push(p[0], p[1], .26, p[2], p[3], .15, p[0], p[1], -.3, p[2], p[3], 0); });
    for (j = 0; j < n; j++) { var a = b + j * 2, c = b + ((j + 1) % n) * 2; idx.push(a, a + 1, c, c, a + 1, c + 1); }
    return { vao: vao(function () { buffer(v, [3, 3]); }, idx), n: idx.length };
  })();

  /* ---------- what's on the phone's screen ---------- */
  var tex = gl.createTexture(), art = document.createElement('canvas'), pen = art.getContext('2d'), TW = 1520, TH = 700, lastArt = '';
  art.width = TW; art.height = TH;
  var FACE = '-apple-system, BlinkMacSystemFont, Roboto, "Sign", "Segoe UI", "Noto Sans", "Hiragino Sans", "Noto Sans JP", sans-serif';
  gl.bindTexture(gl.TEXTURE_2D, tex);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  var aniso = gl.getExtension('EXT_texture_filter_anisotropic'); if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8);
  function bits(x) { var c = 0; while (x) { c += x & 1; x >>= 1; } return c; }
  function wrap(text, w, h, max) {                 // biggest size that fits, trying every sensible line break
    var words = text.split(' '), best = null, n = words.length;
    pen.font = '900 100px ' + FACE;
    // fewest breaks first, so a line only breaks when that makes the name clearly bigger
    var masks = []; for (var q = 0; q < 1 << (n - 1); q++) masks.push(q);
    masks.sort(function (a, b) { return bits(a) - bits(b); });
    for (var mi = 0; mi < masks.length; mi++) {
      var mask = masks[mi];
      var lines = [words[0]];
      for (var k = 1; k < n; k++) if (mask >> (k - 1) & 1) lines.push(words[k]); else lines[lines.length - 1] += ' ' + words[k];
      var widest = Math.max.apply(0, lines.map(function (l) { return pen.measureText(l).width; }));
      var size = Math.min(w / widest * 100, h / (lines.length * 1.04), max);
      if (!best || size > best.size * (1 + .22 * Math.max(0, lines.length - best.lines.length))) best = { size: size, lines: lines };
    }
    return best;
  }
  function paint(o) {
    var id = JSON.stringify(o); if (id === lastArt) return; lastArt = id;
    var w = TW, h = TH; pen.setTransform(1, 0, 0, 1, 0, 0); pen.fillStyle = o.bg; pen.fillRect(0, 0, TW, TH);
    if (o.tall) { pen.translate(TW, 0); pen.rotate(Math.PI / 2); w = TH; h = TW; }
    var fg = ink(o.bg); pen.fillStyle = fg; pen.textAlign = 'center'; pen.textBaseline = 'middle';
    if (o.keys) {
      var ky = h * .60; pen.fillStyle = '#1b1b1d'; pen.fillRect(0, ky, w, h - ky);
      ['QWERTYUIOP', 'ASDFGHJKL', 'ZXCVBNM'].forEach(function (row, r) {
        var kw = w / 10.6, x0 = (w - row.length * kw) / 2, y = ky + 34 + r * 112;
        row.split('').forEach(function (ch, c) {
          pen.fillStyle = ch === o.press ? '#fff' : '#4a4a4e'; pen.beginPath(); pen.roundRect(x0 + c * kw + 4, y, kw - 8, 92, 12); pen.fill();
          pen.fillStyle = ch === o.press ? '#000' : '#fff'; pen.font = '500 42px ' + FACE; pen.fillText(ch, x0 + c * kw + kw / 2, y + 48);
        });
      });
      pen.fillStyle = '#4a4a4e'; pen.beginPath(); pen.roundRect(w * .24, ky + 370, w * .5, 92, 12); pen.fill();
      pen.fillStyle = '#FFCB00'; pen.beginPath(); pen.roundRect(w * .76, ky + 370, w * .21, 92, 12); pen.fill();
      pen.strokeStyle = '#000'; pen.lineWidth = 9; pen.lineCap = pen.lineJoin = 'round'; pen.beginPath(); pen.moveTo(w * .84, ky + 417); pen.lineTo(w * .858, ky + 434); pen.lineTo(w * .893, ky + 398); pen.stroke();
      h = ky; pen.fillStyle = fg;
    }
    if (o.hint) { pen.globalAlpha = .9; var f = wrap(o.hint, w * .8, h * .3, 74); pen.font = '600 ' + f.size + 'px ' + FACE; f.lines.forEach(function (l, k) { pen.fillText(l, w / 2, h / 2 + (k - (f.lines.length - 1) / 2) * f.size * 1.2); }); pen.globalAlpha = 1; }
    if (o.text !== undefined && (o.text || o.caret)) {
      var b = wrap(o.fit ? o.fit.replace(/ /g, '\u00a0') : o.text || ' ', w * .86, h * .86, h * .62), n = b.lines.length; pen.font = '900 ' + b.size + 'px ' + FACE;
      if (o.fit) {                                 // typing: size is fixed by the finished name
        var full = pen.measureText(o.fit).width, x = (w - full) / 2; pen.textAlign = 'left'; pen.fillText(o.text, x, h / 2);
        if (o.caret) { pen.fillStyle = '#FFCB00'; pen.fillRect(x + pen.measureText(o.text).width + b.size * .05, h / 2 - b.size * .5, b.size * .07, b.size); }
      } else b.lines.forEach(function (l, k) { pen.fillText(l, w / 2, h / 2 + (k - (n - 1) / 2) * b.size * 1.04 + b.size * .03); });
    }
    gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, art); gl.generateMipmap(gl.TEXTURE_2D);
  }

  /* ---------- scenes: where the camera stands and how bright the sign is ----------
     eye, at: camera and what it looks at. d / m: where the phone sits on wide and narrow screens (-1 to 1),
     then how much the text side fades out. far: extra distance on narrow screens. */
  var S = {
    hero:    { eye: [-9, 7.2, 31], at: [0, 3.4, 0], fov: 34, roll: 0, power: 1.15, reach: 16, flood: 0, crowd: 1, d: [.27, .27], m: [0, .36], sx: 0, sy: .55, sb: .3 },
    open:    { eye: [5, 5.2, 30], at: [0, 7.4, 0], fov: 38, roll: 1, power: .8, reach: 9, flood: 0, crowd: 1, d: [.36, .02], m: [0, .38], sx: .85, sy: .9, sb: 0 },
    type:    { eye: [-1, 7, 25], at: [0, 7.6, 0], fov: 38, roll: 1, power: .85, reach: 11, flood: 0, crowd: 1, d: [.36, .02], m: [0, .38], sx: .85, sy: .9, sb: 0 },
    show:    { eye: [-7, 8.5, 34], at: [0, 3.4, 0], fov: 36, roll: 0, power: 1.1, reach: 30, flood: 1, crowd: 1, d: [.34, .16], m: [0, .38], sx: 1, sy: 1, sb: 0 },
    awake:   { eye: [10, 5.4, 27], at: [0, 3.6, 0], fov: 38, roll: 0, power: .95, reach: 6, flood: 0, crowd: 1, d: [.36, .10], m: [0, .38], sx: .9, sy: .9, sb: 0 },
    bright:  { eye: [-6, 21, 33], at: [0, 1, 4], fov: 40, roll: 0, power: 1.2, reach: 40, flood: 1, crowd: 1, d: [.34, .10], m: [0, .38], sx: 1, sy: 1, sb: 0 },
    wrap:    { eye: [4, 5.6, 32], at: [0, 3.8, 0], fov: 38, roll: 0, power: 1, reach: 14, flood: 1, crowd: 1, d: [.40, .10], m: [0, .38], sx: 1, sy: 1, sb: 0 },
    offline: { eye: [0, 33, 13], at: [0, 0, 5.5], fov: 36, roll: 0, power: 1.1, reach: 9, flood: 0, crowd: 1, d: [.34, 0], m: [0, .36], sx: .9, sy: .9, sb: 0 },
    many:    { eye: [-10, 11, 30], at: [0, 3, 0], fov: 38, roll: 0, power: 1.1, reach: 30, flood: 1, crowd: 1, d: [.36, .10], m: [0, .38], sx: 1, sy: 1, sb: 0 },
    clean:   { eye: [0, 4.2, 30], at: [0, 3.8, 0], fov: 38, roll: 0, power: 1.1, reach: 30, flood: 1, crowd: 0, d: [.42, .02], m: [0, .38], sx: 1, sy: 1, sb: 0 },
    colours: { eye: [8, 6.4, 30], at: [0, 3.6, 0], fov: 38, roll: 0, power: 1.1, reach: 30, flood: 1, crowd: 1, d: [.34, .12], m: [0, .38], sx: 1, sy: 1, sb: 0 },
    found:   { eye: [-4, 4.4, 34], at: [0, 3.6, 0], fov: 36, roll: 0, power: 1.1, reach: 13, flood: 0, crowd: 0, d: [.42, .06], m: [0, .38], sx: .85, sy: .85, sb: 0 }
  };
  var beats = [].map.call(document.querySelectorAll('[data-scene]'), function (el) { return { el: el, name: el.dataset.scene, y: 0 }; });
  var covers = [].slice.call(document.querySelectorAll('[data-cover]')), coverY = [];
  var name0 = canvas.dataset.name || 'Mr Smith', name1 = canvas.dataset.name2 || 'J. Smith', hint = canvas.dataset.hint || 'Tap to enter name';

  function measure() {
    var y = scrollY;
    beats.forEach(function (b) { var r = b.el.getBoundingClientRect(); b.y = r.top + y + r.height / 2; });
    coverY = covers.map(function (c) { var r = c.getBoundingClientRect(); return [r.top + y, r.bottom + y]; });
  }
  var quality = 1;
  function size() {
    small = innerWidth < 760;
    var d = Math.min(devicePixelRatio || 1, small ? 2 : 1.75) * quality, w = canvas.clientWidth, h = canvas.clientHeight;
    W = Math.max(1, Math.round(w * d)); H = Math.max(1, Math.round(h * d));
    if (canvas.width !== W || canvas.height !== H) { canvas.width = W; canvas.height = H; }
    measure();
  }

  /* ---------- colour changes spread outwards from the phone ---------- */
  var colA = YELLOW, colB = YELLOW, wipe = 9, picked = YELLOW, autoCol = YELLOW, manyAt = 0;
  function v4(i) { var c = rgb(COLOURS[i]); return [c[0], c[1], c[2], i === 0 ? 0 : 1]; }
  function turnTo(i) { if (i === colB) return; colA = colB; colB = i; wipe = 0; }
  window.PickUpHall = { colours: COLOURS, ink: ink, pick: function (i) { picked = i; wake(); }, pause: function (v) { paused = v; wake(); } };

  /* ---------- the crowd ---------- */
  var cells = new Map(), mouse = null;
  function walk(dt, hw, blockGuest) {
    cells.clear(); var i, p, k;
    for (i = 0; i < folk.length; i++) { p = folk[i]; k = (Math.floor(p.x / 1.5) + 500) * 1000 + Math.floor(p.z / 1.5) + 500; var c = cells.get(k); if (c) c.push(p); else cells.set(k, [p]); }
    for (i = 0; i < folk.length; i++) {
      p = folk[i]; var tx = Math.sin(p.z * .13 + p.ph0) * .12, tz = -p.pace, side = p.x < 0 ? -1 : 1;
      var clear = hw + 1.1 + p.lane, near = p.z - 1.5;
      if (Math.abs(p.x) < clear && p.z > -2.2) { var u = 1 - clamp(near / 15, 0, 1); tx += side * (u * u * 3.4); tz *= 1 - .55 * u * (Math.abs(p.x) < hw ? 1 : .3); }
      else if (Math.abs(p.x) > 24) tx -= side * .4;
      if (Math.abs(p.x) < hw + .7 && Math.abs(p.z) < 1.4) p.z = p.z > 0 ? 1.4 : -1.4;
      var gx = Math.floor(p.x / 1.5) + 500, gz = Math.floor(p.z / 1.5) + 500;
      for (var a = -1; a < 2; a++) for (var b = -1; b < 2; b++) {
        var cell = cells.get((gx + a) * 1000 + gz + b); if (!cell) continue;
        for (var j = 0; j < cell.length; j++) { var q = cell[j]; if (q === p) continue; var dx = p.x - q.x, dz = p.z - q.z, d = dx * dx + dz * dz; if (d < 1.5 && d > 1e-4) { var f = (1.5 - d) * 1.0 / Math.sqrt(d); tx += dx * f; tz += dz * f * .5; } }
      }
      if (mouse) { var mx = p.x - mouse[0], mz = p.z - mouse[1], m = mx * mx + mz * mz; if (m < 14) { var g = (14 - m) * .16 / Math.sqrt(m + .05); tx += mx * g; tz += mz * g; } }
      var t = Math.min(1, dt * 3); p.vx += (tx - p.vx) * t; p.vz += (clamp(tz, -3, 1.2) - p.vz) * t;
      p.x += p.vx * dt; p.z += p.vz * dt; p.ph += Math.hypot(p.vx, p.vz) * dt * 4.1 / p.g;
      p.h = Math.atan2(p.vx, p.vz);
      if (p.z < -36) { spawn(p, rnd(38, 42)); }
    }
  }
  folk.forEach(function (p) { p.ph0 = rnd(0, 6.28); p.lane = rnd(0, 3.2); p.h = Math.PI; });

  /* ---------- frame ---------- */
  var pose = null, cur = null, time = 0, last = 0, raf = 0, paused = false, intro = 0, dirty = true, shown = false, slow = 0, frames = 0;
  function state(pos) {
    var a = beats[0], b = beats[0], t = 0;
    for (var i = 0; i < beats.length; i++) { if (beats[i].y <= pos) { a = beats[i]; b = beats[i + 1] || a; } }
    if (a !== b) t = clamp((pos - a.y) / (b.y - a.y), 0, 1);
    return { a: a.name, b: b.name, t: calm.matches ? (t > .5 ? 1 : 0) : ease((t - .18) / .64), raw: t };
  }
  function blend(k) {
    var a = S[k.a], b = S[k.b], o = {}, t = k.t;
    for (var n in a) o[n] = Array.isArray(a[n]) ? a[n].map(function (v, j) { return mix(v, b[n][j], t); }) : mix(a[n], b[n], t);
    return o;
  }
  function chase(o, dt) {
    if (!cur || calm.matches) { cur = o; return; }
    var t = 1 - Math.exp(-dt * 7);
    for (var n in o) cur[n] = Array.isArray(o[n]) ? o[n].map(function (v, j) { return mix(cur[n][j], v, t); }) : mix(cur[n], o[n], t);
  }
  var rtl = root.dir === 'rtl';                     // Arabic reads from the right, so the phone moves to the left
  function shift(c, wide) { return wide ? [rtl ? -c.d[0] : c.d[0], c.d[1]] : c.m; }
  var pointer = [0, 0], lean = [0, 0];

  function frame(now) {
    raf = 0; var dt = Math.min((now - last) / 1000 || .016, .05); last = now;
    var still = paused || calm.matches, y = scrollY, vh = innerHeight;
    var hidden = coverY.some(function (c) { return c[0] <= y && c[1] >= y + vh; });
    if (hidden || document.hidden) { cur = null; return; }
    if (!still) { time += dt; slow = slow * .95 + (dt > .03 ? .05 : 0); if (++frames > 90 && slow > .5 && quality > .55) { quality *= .8; frames = 0; slow = 0; size(); } }

    var k = state(y + vh / 2), at = k.t > .5 ? k.b : k.a; chase(pose ? pose.scene : blend(k), dt);
    intro = calm.matches ? 1 : Math.min(1, intro + dt / 1.5);
    var c = cur, wide = W / H > 1, asp = W / H, hold = ease(intro);

    // which colour the sign should be
    var want = YELLOW;
    if (at === 'open' || at === 'type') want = 0;
    if (at === 'many') { if (!still && time - manyAt > 1.15) { manyAt = time; do { autoCol = 1 + Math.floor(Math.random() * 21); } while (autoCol === colB); } want = autoCol; }
    if (at === 'colours') want = picked;
    if (pose) { colA = colB = pose.colour; wipe = 9; want = colB; }
    turnTo(want); wipe = calm.matches ? 9 : wipe + dt * 3.4;

    // what the screen says
    var scr = { bg: COLOURS[colB], text: name0 }, tall = c.roll > .5;
    if (at === 'open') scr = { bg: '#000000', hint: hint };
    if (at === 'type') {
      var self = beats.find(function (b) { return b.name === 'type'; }), n = clamp(((y + vh / 2) - (self.y - vh * .34)) / (vh * .5), 0, 1);
      var typed = name0.slice(0, Math.round(n * name0.length));
      scr = { bg: '#000000', text: typed, fit: name0, caret: still || (time * 1.7 % 1) < .6, keys: 1, press: n < 1 ? typed.slice(-1).toUpperCase() : '' };
    }
    if (at === 'wrap') scr.text = NAMES[Math.floor(time / 1.9) % NAMES.length];
    if (at === 'colours') scr.text = name1;
    if (pose) scr = { bg: COLOURS[pose.colour], text: pose.text };
    scr.tall = tall; paint(scr);

    // page text over the hall: black or white, whichever reads
    var lit = c.flood > .55 && colB !== 0 && wipe > .35, col = lit ? ink(COLOURS[colB]) : '#FFFFFF';
    if (root.dataset.ink !== col) { root.dataset.ink = col; root.style.setProperty('--hall-ink', col); root.style.setProperty('--hall-ink-rgb', col === '#000000' ? '0,0,0' : '255,255,255'); }
    if (root.style.getPropertyValue('--hall-bg') !== (lit ? COLOURS[colB] : '#060506')) root.style.setProperty('--hall-bg', lit ? COLOURS[colB] : '#060506');

    // camera
    lean[0] += (pointer[0] - lean[0]) * Math.min(1, dt * 3); lean[1] += (pointer[1] - lean[1]) * Math.min(1, dt * 3);
    var far = wide ? Math.max(1, 1.5 / asp) : clamp(.80 / asp, 1, 2.0), sh = shift(c, wide), at3 = c.at, roll = c.roll * Math.PI / 2;
    if (!wide && c.roll > .02) far = mix(far, clamp(.66 / asp, 1.1, 1.6) , c.roll);
    var eye = c.eye.map(function (v, j) { return at3[j] + (v - at3[j]) * far; });
    eye[0] += lean[0] * 2.6; eye[1] = Math.max(1.2, eye[1] + lean[1] * 1.2 + (1 - hold) * 1.5); eye[2] += (1 - hold) * 7;
    if (!still) eye[0] += Math.sin(time * .22) * .5;
    var hw = HALF[0] * Math.abs(Math.cos(roll)) + HALF[1] * Math.abs(Math.sin(roll)), hh = HALF[1] * Math.abs(Math.cos(roll)) + HALF[0] * Math.abs(Math.sin(roll));
    var pc = [0, hh + .42, 0], vp = mul(lens(c.fov, asp, sh[0], sh[1]), look(eye, at3));
    var cw = vp[3] * pc[0] + vp[7] * pc[1] + vp[11] * pc[2] + vp[15];
    var centre = [((vp[0] * pc[0] + vp[4] * pc[1] + vp[8] * pc[2] + vp[12]) / cw + 1) / 2, ((vp[1] * pc[0] + vp[5] * pc[1] + vp[9] * pc[2] + vp[13]) / cw + 1) / 2];

    if (!still || !shown) walk(still ? .001 : dt, hw);
    // the one who was being waited for
    var f = beats[beats.length - 1], g = clamp(((y + vh) - (f.y - vh * .5)) / (vh * .95), 0, 1), gz = mix(27, 6.2, 1 - Math.pow(1 - g, 1.6));
    var step = guest.z - gz; guest.ph += step * 3.6; guest.z = gz; guest.x = mix(5.5, 1.6, g); guest.on = c.crowd < .5 && k.b === 'found';
    guest.w = mix(guest.w || 0, Math.min(1, Math.abs(step) * 14), .12);

    KINDS.forEach(function (m) {
      for (var i = 0; i < m.mine.length; i++) {
        var p = m.mine[i], o = i * 8, isG = p === guest;
        m.data[o] = p.x; m.data[o + 1] = isG && !guest.on ? 300 : p.z; m.data[o + 2] = isG ? Math.PI + .12 : p.h; m.data[o + 3] = p.ph;
        m.data[o + 4] = p.s; m.data[o + 5] = p.s * p.g; m.data[o + 6] = p.tone; m.data[o + 7] = isG ? guest.w : clamp(Math.hypot(p.vx, p.vz) / 1.2, .1, 1);
      }
      gl.bindBuffer(gl.ARRAY_BUFFER, m.buf); gl.bufferSubData(gl.ARRAY_BUFFER, 0, m.data);
    });

    var flick = intro < 1 ? (intro < .12 ? 0 : intro < .2 ? .7 : intro < .28 ? .15 : hold) : 1;
    var U = { uVP: vp, uEye: eye, uLight: [0, Math.min(hh + .3, 3.1), .4], uRes: [W, H], uC: centre, uA: v4(colA), uB: v4(colB), uWipe: wipe, uFlood: c.flood * 3.2, uPower: c.power * flick, uReach: c.reach, uRoll: roll,
      uScrimX: wide ? c.sx * (rtl ? -1 : 1) : 0, uScrimY: wide ? c.sb : c.sy, uPhone: pc, uHalf: HALF, uCrowd: c.crowd, uTex: 0 };
    lastU = U;

    gl.viewport(0, 0, W, H); gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.stencilMask(255); gl.clear(gl.DEPTH_BUFFER_BIT | gl.STENCIL_BUFFER_BIT);
    gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex);
    gl.disable(gl.BLEND);
    gl.depthMask(false); set(P.back, U); gl.bindVertexArray(quadVao); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.depthMask(true);
    set(P.floor, U); gl.bindVertexArray(floorVao); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    // shadows: each floor pixel is darkened once, however many people overlap
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.EQUAL, 0, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.INCR); gl.depthMask(false);
    set(P.shadow, U); KINDS.forEach(function (m) { gl.bindVertexArray(m.vao); gl.drawElementsInstanced(gl.TRIANGLES, m.n, gl.UNSIGNED_SHORT, 0, m.mine.length); });
    gl.disable(gl.STENCIL_TEST); gl.disable(gl.BLEND); gl.depthMask(true);
    set(P.body, U); gl.bindVertexArray(phone.vao); gl.drawElements(gl.TRIANGLES, phone.n, gl.UNSIGNED_SHORT, 0);
    set(P.screen, U); gl.bindVertexArray(quadVao); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    set(P.person, U); KINDS.forEach(function (m) { gl.bindVertexArray(m.vao); gl.drawElementsInstanced(gl.TRIANGLES, m.n, gl.UNSIGNED_SHORT, 0, m.mine.length); });
    gl.bindVertexArray(null);

    if (!shown) { shown = true; root.classList.add('hall-on'); }
    dirty = false;
    if (!still) wake();
  }
  var lastU;
  function wake() { if (!raf) raf = requestAnimationFrame(frame); }

  addEventListener('scroll', wake, { passive: true });
  addEventListener('resize', function () { size(); wake(); });
  document.addEventListener('visibilitychange', wake);
  if ('ResizeObserver' in window) new ResizeObserver(function () { measure(); wake(); }).observe(document.body);
  if (matchMedia('(hover: hover)').matches) {
    addEventListener('pointermove', function (e) {
      pointer = [e.clientX / innerWidth * 2 - 1, 1 - e.clientY / innerHeight * 2]; if (!lastU || !cur) return;
      // where the pointer touches the floor, so the crowd can step around it
      var sh = shift(cur, W / H > 1), f = Math.tan(cur.fov * Math.PI / 360), e0 = lastU.uEye, z = norm([e0[0] - cur.at[0], e0[1] - cur.at[1], e0[2] - cur.at[2]]), x = norm(cross([0, 1, 0], z)), y = cross(z, x);
      var a = (pointer[0] - sh[0]) * f * W / H, b = (pointer[1] - sh[1]) * f, d = [0, 1, 2].map(function (i) { return x[i] * a + y[i] * b - z[i]; });
      mouse = d[1] < -.02 ? [e0[0] - d[0] * e0[1] / d[1], e0[2] - d[2] * e0[1] / d[1]] : null;
    }, { passive: true });
    document.addEventListener('pointerleave', function () { mouse = null; pointer = [0, 0]; });
  }
  canvas.addEventListener('webglcontextlost', function (e) { e.preventDefault(); root.classList.add('no-hall'); root.classList.remove('hall-on'); cancelAnimationFrame(raf); raf = 1; });
  if (document.fonts && document.fonts.load) document.fonts.load('900 40px Sign').then(function () { lastArt = ''; wake(); }, function () {});
  for (var warm = 0; warm < 60; warm++) walk(.05, HALF[0]);   // let the crowd settle before anyone sees it
  size(); wake();
  // for the pictures on other pages: one still, any name and colour (see _tools/draw-signs.js)
  window.PickUpHall.still = function (o) {
    pose = { text: o.text, colour: o.colour, scene: Object.assign({}, S.hero, o.scene) }; cur = null; intro = 1; time = 0;
    for (var i = 0; i < 25; i++) walk(.08, HALF[0]);
    cancelAnimationFrame(raf); last = performance.now(); frame(last + 16); cancelAnimationFrame(raf); raf = 1;
  };
  // for screenshots: step the clock by hand
  window.PickUpHall.step = function (n, dt) { paused = false; for (var i = 0; i < n; i++) { cancelAnimationFrame(raf); last = 0; frame(dt * 1000); last = 0; } cancelAnimationFrame(raf); raf = 1; };
})();
