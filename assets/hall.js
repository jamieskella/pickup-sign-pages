/* The arrivals hall behind the homepage.
   A dark hall, a crowd, and one phone holding up a name. The phone is the only light.
   Plain WebGL2, no libraries. Everything here is decoration: the page's words are all in the HTML,
   and the page works without this file. */
(function () {
  'use strict';

  var canvas = document.getElementById('hall');
  if (!canvas) return;
  var root = document.documentElement;
  var CROWD = new URL('crowd.bin', document.currentScript.src).href;   // the people, see "people" below
  // a phone that can't draw the hall smoothly gets it as still pictures, one for each scene, the same as someone who has asked for less motion
  var asked = matchMedia('(prefers-reduced-motion: reduce)'), weak = false, calm = { get matches() { return weak || asked.matches; } };
  /* The still picture that's there first is moved so its phone lies exactly where the live one will be, and the hall then fades in over it. The two used to be
     in different places, with a dark moment and a blinking screen in between, which looked like the page loading twice (Jamie, 30 Dec 2026).
     sign is where the phone goes, as left, top, right, bottom. SIGNS is where it is in the pictures, printed by _tools/draw-posters.js. */
  var poster = document.querySelector('.poster'), SIGNS = { wide: [2400, 1500, 1104, 558, 1692, 870], tall: [1080, 2160, 184, 564, 899, 940] };
  function pin(sign) {
    if (!poster || !(sign[2] > sign[0])) return;
    var p = SIGNS[matchMedia('(max-aspect-ratio:1/1)').matches ? 'tall' : 'wide'], s = (sign[2] - sign[0]) / (p[4] - p[2]);
    poster.style.left = 0; poster.style.right = 'auto'; poster.style.width = (p[0] * s).toFixed(1) + 'px'; poster.style.height = (p[1] * s).toFixed(1) + 'px';
    var x = (sign[0] + sign[2]) / 2 - (p[2] + p[4]) / 2 * s, soft = 'linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)', short = x > 0 || x + p[0] * s < innerWidth;
    poster.style.webkitMaskImage = poster.style.maskImage = short ? soft : '';   // where the picture doesn't reach the edge of the window, it fades out
    poster.style.transform = 'translate(' + x.toFixed(1) + 'px,' + ((sign[1] + sign[3]) / 2 - (p[3] + p[5]) / 2 * s).toFixed(1) + 'px)';
  }
  function plainly() {                             // no live hall here, only the picture. Its phone goes in the biggest free space, above the headline or beside it
    var h1 = document.querySelector('.hero h1'), side = document.querySelector('.hero__side'), w = innerWidth, at = canvas.getBoundingClientRect();
    root.classList.add('no-hall');
    function fill() {
      var q = { left: 1e4, right: 0, top: 1e4 };
      h1.querySelectorAll('span').forEach(function (line) { var r = document.createRange(); r.selectNodeContents(line.firstChild); r = r.getBoundingClientRect(); q = { left: Math.min(q.left, r.left), right: Math.max(q.right, r.right), top: Math.min(q.top, r.top) }; });
      var up = [10, 76, w - 10, q.top - 26], next = getComputedStyle(h1).direction === 'rtl' ? [10, 76, q.left - 22, 0] : [q.right + 22, 76, w - 10, 0], best = up; next[3] = Math.min(side.getBoundingClientRect().top - 26, innerHeight * .72);
      function fits(b) { return Math.min(b[2] - b[0], (b[3] - b[1]) * 1.95); }
      if (w > innerHeight && fits(next) > fits(up)) best = next;
      var wide = Math.min(fits(best), w > innerHeight ? w * .42 : 1e4), x = Math.min(best[2] - wide / 2, Math.max(best[0] + wide / 2, w > innerHeight ? w * .58 : w / 2)), y = (best[1] + best[3]) / 2 - at.top;
      if (wide > 100) pin([x - wide / 2, y - wide / 3.9, x + wide / 2, y + wide / 3.9]);
    }
    if (h1 && side && at.width > 300) { fill(); if (document.fonts) document.fonts.load('900 40px Sign').then(fill, fill); addEventListener('resize', function () { if (innerWidth !== w) { w = innerWidth; fill(); } }); }
    root.classList.add('placed');
  }
  var line = navigator.connection || {}, memory = navigator.deviceMemory || 8;
  if (line.saveData || /2g/.test(line.effectiveType) || memory < 2) { plainly(); return; }   // the picture that's already there is enough
  var gl = canvas.getContext('webgl2', { antialias: true, stencil: true, alpha: false, powerPreference: 'high-performance' });
  var chip = gl && gl.getExtension('WEBGL_debug_renderer_info'); chip = gl ? String(gl.getParameter(chip ? chip.UNMASKED_RENDERER_WEBGL : gl.RENDERER)) : '';
  // without a graphics chip the processor would have to draw the hall, a few frames a second, with the whole page stuck behind it. Google's speed tests run on such machines too
  if (!gl || /swiftshader|llvmpipe|softpipe|software|basic render/i.test(chip)) { plainly(); return; }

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

  /* ---------- phones get a lighter floor: fewer looks into its reflection for the same blur ---------- */
  var small = innerWidth < 760, handheld = matchMedia('(hover: none)').matches;
  /* What scrolls: the window, or .roll on an iPhone (home.css says why). PORT is how much of it is behind the clock. */
  var inner = CSS.supports('-webkit-touch-callout', 'none') && CSS.supports('display', 'grid-lanes') && document.querySelector('.roll'), port = inner || window, PORT = inner ? 70 : 0;
  function where() { return inner ? inner.scrollTop : scrollY; }
  function bottom() { return inner ? inner.scrollHeight - inner.clientHeight : document.documentElement.scrollHeight - innerHeight; }
  var BLUR = (function (n) {                       // worked out here once, because doing it for every pixel of the floor is what made phones hot
    for (var s = '', i = 0; i < n; i++) { var a = i * 2.39996, q = Math.sqrt((i + .5) / n); s += 'm+=lin(textureLod(uMirror,p+px*vec2(' + (q * Math.cos(a) * 1.4).toFixed(5) + ',' + (q * Math.sin(a) * 1.4).toFixed(5) + '),lod).rgb)*' + ((1.35 - .7 * q * q) / n).toFixed(6) + '; '; }
    return s;
  })(small ? 8 : 14);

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
  uniform vec2 uPage; uniform float uWipe, uFlood, uPower, uReach, uRoll, uScrimX, uScrimY, uScrimH; uniform vec3 uPhone; uniform vec2 uHalf;
  float ring(){ vec2 d=(gl_FragCoord.xy/uRes-uC)*vec2(uRes.x/uRes.y,1.); return length(d); }
  vec4 hue(){ return mix(uA,uB,smoothstep(uWipe,uWipe-.03,ring())); }
  vec3 glow(vec4 s){ return mix(vec3(.92,.94,1.)*.8, s.rgb, s.a); }
  float flood(vec4 s){ return smoothstep(uFlood,uFlood-.7,ring())*s.a; }
  vec3 base(vec4 s){ return mix(vec3(.022,.021,.024), s.rgb, flood(s)); }
  vec3 wall(vec4 s){ vec2 d=(gl_FragCoord.xy/uRes-uC)*vec2(uRes.x/uRes.y,1.); return base(s)+glow(s)*uPower*.17*exp(-dot(d,d)*4.5)*(1.-flood(s)); }
  vec3 lin(vec3 c){ return pow(max(c,0.),vec3(2.2)); }
  vec3 scr(vec3 c){ return pow(max(c,0.),vec3(1./2.2)); }
  vec3 mist(vec4 s){ return mix(vec3(.115,.118,.130), s.rgb, flood(s)); }                    // what the far end fades into
  vec3 haze(vec3 c, vec4 s, vec3 w){ return mix(c,mist(s),1.-exp(-max(length(w-uEye)-14.,0.)/mix(95.,60.,flood(s)))); }
  // light from the phone's screen on a surface: only in front of it, softer with distance
  float spill(vec3 w, vec3 N){ vec3 D=vec3(clamp(w.x,-uHalf.x*.7,uHalf.x*.7),uPhone.y,uPhone.z+.3)-w; float d=length(D); D/=d; return max(dot(N,D),0.)*smoothstep(-.05,.45,-D.z)/(1.+d*d/90.); }
  float grain(){ return fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5; }
  vec3 finish(vec3 c, vec4 s){
    vec2 p=gl_FragCoord.xy/uRes;
    float k=max(abs(uScrimX)*smoothstep(.62,.30,uScrimX<0.?1.-p.x:p.x), uScrimY*smoothstep(.56+uScrimH,.36+uScrimH,(p.y-uPage.x)/uPage.y));
    return mix(c,base(s),k)+grain()*.012*(1.-flood(s));
  }`;
  var FS_HEAD = COMMON + '\nout vec4 o;\n';
  // vertex shaders can't read gl_FragCoord, so they get their own header
  var VS_HEAD = `#version 300 es
  precision highp float;
  uniform mat4 uVP; uniform vec3 uEye, uLight, uPhone; uniform vec2 uHalf; uniform float uRoll;
  `;
  // People: real walks, played back. uMove holds where every bone goes, frame by frame, one block of rows per kind of person.
  // iA: x, z, heading, step (0 to 1 is left foot then right). iB: size, idle clock, tone seed (negative is the guest), how much they walk.
  var PERSON = `
  layout(location=0) in vec3 aP; layout(location=1) in vec4 aN; layout(location=2) in vec4 aM; layout(location=3) in vec2 aW;
  layout(location=4) in vec4 iA; layout(location=5) in vec4 iB;
  uniform highp sampler2D uMove; uniform vec2 uRow;
  mat3x4 bone(float b, float row){ float x=b*3.; vec2 z=1./vec2(textureSize(uMove,0));
    return mat3x4(textureLod(uMove,vec2(x+.5,row)*z,0.),textureLod(uMove,vec2(x+1.5,row)*z,0.),textureLod(uMove,vec2(x+2.5,row)*z,0.)); }
  mat3x4 skin(float row){ return bone(aM.x,row)*aW.x+bone(aM.y,row)*aW.y+(aW.x+aW.y<.99?bone(aM.z,row)*(1.-aW.x-aW.y):mat3x4(0.)); }
  void pose(out vec3 p, out vec3 n){
    mat3x4 m; float w=iB.w, go=uRow.x+.5+fract(iA.w)*24., rest=uRow.y+.5+fract(iB.y)*12.;
    if(w>.99) m=skin(go); else if(w<.01) m=skin(rest); else m=skin(go)*w+skin(rest)*(1.-w);
    p=vec4(aP/8000.,1.)*m*iB.x; n=vec4(aN.xyz,0.)*m;
    float c=cos(iA.z),s=sin(iA.z); p.xz=vec2(p.x*c+p.z*s,-p.x*s+p.z*c); n.xz=vec2(n.x*c+n.z*s,-n.x*s+n.z*c);
    p.xz+=iA.xy; }`;
  var CORNER = 1.12, EDGE = .3;                    // the screen's corner radius, and the border around it. The device's corner is the two added up
  // the vault's cross-section: t goes from the left wall over the top to the right wall, k is how far out from the ribs
  var ARCH = `uniform float uFirst; vec3 arch(float t, float z, float k){ float a=3.14159265*clamp(t,0.,1.); return vec3(-(25.+k)*cos(a),(19.+k)*pow(max(sin(a),0.),.72),z); }
  `;
  var SRC = {
    back: [VS_HEAD + 'void main(){ vec2 p=vec2((gl_VertexID<<1)&2,gl_VertexID&2); gl_Position=vec4(p*2.-1.,.9999,1.); }',
      FS_HEAD + `void main(){ vec4 s=hue(); o=vec4(mix(vec3(.50,.525,.565), mix(s.rgb,vec3(1.),.22), flood(s)),1.); }`],     // the sky beyond the end window
    // the hall: one arch of the vault, repeated away from the viewer. aP: along the arch (0 to 1), depth, how far out it stands
    hall: [VS_HEAD + ARCH + `layout(location=0) in vec3 aP; layout(location=1) in vec4 aN; out vec3 w,n; out vec2 k;
      void main(){ float z=uFirst-7.2*float(gl_InstanceID)+aP.y; w=arch(aP.x,z,aP.z); vec3 u=normalize(arch(aP.x+.004,z,aP.z)-arch(aP.x-.004,z,aP.z)), out_=normalize(cross(u,vec3(0.,0.,1.)));
        if(dot(out_,vec3(w.x,w.y-3.,0.))<0.) out_=-out_; n=normalize(out_*aN.y+vec3(0.,0.,aN.x)); k=vec2(aN.z,aP.y); gl_Position=uVP*vec4(w,1.); }`,
      FS_HEAD + `in vec3 w,n; in vec2 k; uniform float uCut; void main(){ if(w.y>uCut) discard; vec4 s=hue(); float fl=flood(s); vec3 N=normalize(n);
        float up=smoothstep(0.,16.,w.y), lamp=exp(-abs(k.y-1.33)*1.1)*step(.5,N.z+.5);
        vec3 c=vec3(.0052,.0055,.0064)*k.x*(.55+.9*up)*(1.+.35*N.z)+vec3(.017,.018,.021)*lamp*k.x;
        c+=lin(glow(s))*uPower*spill(w,N)*.20*k.x;
        c=scr(c); vec3 f=s.rgb*(.80+.16*k.x+.05*N.z-.05*up);
        o=vec4(finish(haze(mix(c,f,fl),s,w),s),1.); }`],
    // the light along each arch, and a soft halo around it. It never gets thinner than a pixel, only fainter
    ring: [VS_HEAD + ARCH + `layout(location=0) in vec2 aP; uniform float uWide, uPix; out vec3 w; out vec2 q;
      void main(){ float z=uFirst-7.2*float(gl_InstanceID)+1.36; vec3 a=arch(aP.x,z,-.56), u=normalize(arch(aP.x+.004,z,-.56)-arch(aP.x-.004,z,-.56)), v=vec3(-u.y,u.x,0.);
        float d=length(a-uEye), h=max(.055,d*uPix)*uWide; q=vec2(aP.y,.055*uWide/h); w=a+v*aP.y*h+vec3(0.,0.,.02); gl_Position=uVP*vec4(w,1.); }`,
      FS_HEAD + `in vec3 w; in vec2 q; uniform float uCut, uWide; void main(){ if(w.y>uCut) discard; vec4 s=hue(); float fl=flood(s), far=exp(-length(w-uEye)/80.), e=1.-abs(q.x);
        float a=uWide>2.?e*e*e*.16*far:mix(.35,1.,q.y)*mix(.35,1.,far); vec2 p=gl_FragCoord.xy/uRes;
        a*=1.-max(abs(uScrimX)*smoothstep(.62,.30,uScrimX<0.?1.-p.x:p.x), uScrimY*smoothstep(.56+uScrimH,.36+uScrimH,(p.y-uPage.x)/uPage.y));
        o=vec4(mix(vec3(.90,.95,1.),mix(s.rgb,vec3(1.),.6),fl),a*mix(1.,.75,fl)); }`],
    glass: [VS_HEAD + 'layout(location=0) in vec3 aP; out vec3 w; void main(){ w=vec3(aP.x*30.,aP.y*12.+11.,-81.); gl_Position=uVP*vec4(w,1.); }',
      FS_HEAD + `in vec3 w; uniform float uCut; void main(){ if(w.y>uCut) discard; vec4 s=hue(); vec2 g=abs(fract(w.xy/4.+.5)-.5)*4., f=fwidth(w.xy);
        vec2 t=vec2(.13,.09), a=(1.-smoothstep(t,t+f,g))*min(vec2(1.),t*2./f+.25); o=vec4(mix(vec3(.10),s.rgb*.72,flood(s)),max(a.x,a.y)*.92); }`],
    jet: [VS_HEAD + 'layout(location=0) in vec3 aP; out vec3 w; void main(){ w=aP; gl_Position=uVP*vec4(w,1.); }',
      FS_HEAD + `in vec3 w; void main(){ vec4 s=hue(); o=vec4(mix(vec3(.10,.103,.115),s.rgb*.66,flood(s)),1.); }`],
    floor: [VS_HEAD + 'layout(location=0) in vec3 aP; out vec3 w; void main(){ w=aP; gl_Position=uVP*vec4(aP,1.); }',
      FS_HEAD + `in vec3 w; uniform sampler2D uMirror, uTex, uPast; uniform float uFirst, uMix, uWords, uInk;
      // on a black sign only the letters give light: a soft pool under the name, wider and fainter further out, never a hard edge
      float pool(){ float z=max(w.z-uPhone.z-.35,0.), u=w.x/(uHalf.x*(1.+z*.05))*.5+.5, r=.075+z*.012, g=0., n=0.;
        for(int i=-2;i<=2;i++){ float k=float(i)*.9, e=exp(-k*k*.5); vec2 t=vec2(u+k*r,.5); if(t.x>0.&&t.x<1.) g+=e*(uMix<1.?mix(textureLod(uPast,t,6.4).g,textureLod(uTex,t,6.4).g,uMix):textureLod(uTex,t,6.4).g); n+=e; }
        return g/n*uWords; }
      void main(){
        vec4 s=hue(); float fl=flood(s); vec3 I=normalize(w-uEye); float d=length(w-uEye);
        vec2 fw=fwidth(w.xz), g=vec2(abs(abs(w.x)-12.),abs(fract((w.z-uFirst)/7.2)-.5)*7.2);          // brass strips let into the stone
        float line=max((1.-smoothstep(.035,.035+fw.x,g.x))*min(1.,.07/fw.x),(1.-smoothstep(.035,.035+fw.y,g.y))*min(1.,.07/fw.y))*step(abs(w.x),25.);
        float k=uInk*(1.-s.a), lamp=.20; if(k>0.) lamp*=mix(1.,.14+pool()*19.*exp(-max(w.z-uPhone.z,0.)*.055),k);
        vec3 c=vec3(.0040,.0042,.0050)+lin(glow(s))*uPower*spill(w,vec3(0.,1.,0.))*lamp;
        c+=c*line*1.5;
        // the hall upside down, blurred the way polished stone blurs it
        vec2 p=gl_FragCoord.xy/uRes; vec3 m=vec3(0.); float gap=w.z>uPhone.z?min((w.z-uPhone.z)*length(I.xz)/max(-I.z,.2),26.):8.;       // softer the further the reflected thing stands from the floor
        vec2 px=vec2(uRes.y/uRes.x,1.5)*(.0026+.00028*gap); float lod=max(log2(px.y*float(textureSize(uMirror,0).y)*${small ? '.8' : '.62'}),0.);
        ${BLUR}
        float fres=mix(.20,.80,pow(1.-abs(I.y),3.5))*(1.-line*.4);
        c+=m*fres*(1.+k*.9); c=scr(c);
        vec3 f=mix(s.rgb*(1.-.10*line),scr(m),fres*.55);
        c=mix(c,f,fl); if(w.z<-81.) c=mix(vec3(.30,.315,.34),s.rgb*.9,fl);
        o=vec4(finish(haze(c,s,w),s),1.); }`],
    person: [VS_HEAD + PERSON + `out vec3 w,n; out vec3 v; flat out float g;
      float pick(float k){ return fract(abs(iB.z)*k); }
      void main(){ vec3 p; pose(p,n); w=p; g=iB.z; float a=pick(97.), k=aM.w, t;     // what each part is made of decides how much light it gives back
        if(k<.5) t=mix(.42,.95,pick(13.)); else if(k<1.5) t=.03+.92*a*a; else if(k<2.5) t=.03+.45*pow(pick(41.),2.); else if(k<3.5) t=.02+.4*pow(pick(29.),4.); else if(k<4.5) t=.03; else t=.04+.7*pow(pick(61.),2.);
        v=vec3(t,aN.w,k>5.5?1.:0.); gl_Position=uVP*vec4(p,1.); }`,
      FS_HEAD + `in vec3 w,n; in vec3 v; flat in float g; uniform float uCrowd, uInk;
      void main(){
        float keep=g<0.?1.:uCrowd; if(keep<.03) discard; if(keep<.999 && fract(52.9829*fract(dot(gl_FragCoord.xy,vec2(.06711,.00584))))>=keep) discard;
        vec4 s=hue(); float fl=flood(s); vec3 L=glow(s)*(1.+.7*uInk*(1.-s.a)), N=normalize(n), V=normalize(uEye-w), D=uLight-w;
        float dist=length(D); D/=dist; float tone=v.x;
        float front=smoothstep(-2.,3.,w.z), att=uPower*front/(1.+pow(dist/(uReach*1.5),2.));
        float dif=max(dot(N,D)*.85+.15,0.), rim=pow(1.-max(dot(N,V),0.),2.6)*max(dot(N,D)+.5,0.);
        vec3 c=mix(vec3(.010),vec3(.075),tone)*(.75+.25*N.y)+L*att*(dif*mix(.10,.95,tone)+rim*mix(.55,1.1,tone));
        vec3 own=vec3(.80,.88,1.)*uPower;                                   // the small light of their own phone
        c+=own*(v.y*tone*.75+step(.5,v.z)*.8);
        vec3 f=s.rgb*(mix(.07,.36,tone)*(.8+.2*N.y)+(dif*mix(.12,.42,tone)+rim*.4)*front)+own*step(.5,v.z)*.5;
        c=mix(c,f,fl);
        c+=vec3(.055,.058,.066)*pow(1.-max(dot(N,V),0.),2.)*max(-N.z,0.)*(1.-fl);
        o=vec4(finish(haze(c,s,w),s),1.); }`],
    shadow: [VS_HEAD + PERSON + `out float h; out vec3 w; flat out float v;
      void main(){ vec3 p,n; pose(p,n); h=p.y; p.y=max(p.y,0.); vec3 l=uLight; l.x=clamp(p.x,-uHalf.x*.45,uHalf.x*.45);
        float k=l.y/max(l.y-p.y,.3); w=vec3(l.x+(p.x-l.x)*k,.012,l.z+(p.z-l.z)*k); v=iB.z; gl_Position=uVP*vec4(w,1.); }`,
      FS_HEAD + `in float h; in vec3 w; flat in float v; uniform float uCrowd;
      void main(){ vec4 s=hue(); vec2 p=gl_FragCoord.xy/uRes;
        float k=max(abs(uScrimX)*smoothstep(.62,.30,uScrimX<0.?1.-p.x:p.x), uScrimY*smoothstep(.56+uScrimH,.36+uScrimH,(p.y-uPage.x)/uPage.y));
        float a=(v>=0.&&uCrowd<.03?0.:1.)*mix(.95,.16,smoothstep(.0,1.75,h))*smoothstep(-1.,3.,w.z)*(1.-k)*(v<0.?1.:uCrowd);
        o=vec4(s.rgb*.12*s.a,a*mix(.60,.62,flood(s))); }`],
    // the phone: a metal band with rounded edges, black glass, buttons. aM: 0 metal, 1 glass, 2 dark detail
    body: [VS_HEAD + `layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in float aM; out vec3 w,n; flat out float m;
      void main(){ float c=cos(uRoll),s=sin(uRoll); mat2 r=mat2(c,s,-s,c); w=vec3(r*aP.xy,aP.z)+uPhone; n=vec3(r*aN.xy,aN.z); m=aM; gl_Position=uVP*vec4(w,1.); }`,
      FS_HEAD + `in vec3 w,n; flat in float m; void main(){ vec4 s=hue(); float fl=flood(s); vec3 N=normalize(n),I=normalize(w-uEye),R=reflect(I,N); float r=pow(1.-max(dot(N,-I),0.),3.);
        float t=R.z*9.+w.x*.12, rings=mix(smoothstep(.55,.95,abs(sin(t))),.3,smoothstep(.3,1.1,fwidth(t)))*smoothstep(.1,.7,R.y), sky=smoothstep(-.2,-.9,R.z)*smoothstep(-.3,.2,R.y);   // the lights and the window, as the metal sees them
        vec3 e=vec3(.050,.052,.058)+vec3(.62,.65,.70)*rings+vec3(.20,.21,.23)*sky+lin(glow(s))*uPower*max(-R.y,0.)*.30*smoothstep(-.4,.5,N.z);
        vec3 c=m>1.5?vec3(.004):m>.5?vec3(.0012)+e*(.02+.10*r):e*.62;
        c=scr(c); c=mix(c,m>.5?c:mix(c,s.rgb*.52,.72),fl); o=vec4(finish(c,s),1.); }`],
    screen: [VS_HEAD + `layout(location=0) in vec3 aP; out vec2 q; void main(){ q=aP.xy; float c=cos(uRoll),s=sin(uRoll);
        vec3 w=vec3(mat2(c,s,-s,c)*(aP.xy*uHalf),.35)+uPhone; gl_Position=uVP*vec4(w,1.); }`,
      FS_HEAD + `in vec2 q; uniform sampler2D uTex, uPast; uniform float uMix, uWords, uInk; uniform vec3 uPlain; void main(){ vec4 s=hue(); vec2 p=abs(q*uHalf)-uHalf+${CORNER}; float d=length(max(p,0.))-${CORNER};
        float a=1.-smoothstep(-fwidth(d),0.,d); if(a<.01) discard;
        vec2 t=vec2(q.x,-q.y)*.5+.5; vec3 c=mix(uPlain,mix(texture(uPast,t).rgb,texture(uTex,t).rgb,uMix),uWords); c+=uInk*(1.-s.a)*uWords*(textureLod(uTex,t,5.).rgb*.10+textureLod(uTex,t,6.5).rgb*.10)*uMix*(1.-c);      // white letters on black glow a little into the glass
        c*=mix(.28,1.,clamp(uPower,0.,1.));
        vec2 h=q*uHalf-vec2(uHalf.x-.50,0.); float e=length(vec2(h.x,max(abs(h.y)-.46,0.)))-.21, l=length(h-vec2(0.,.42))-.10;      // front camera
        c=mix(c,vec3(.012),1.-smoothstep(-fwidth(e),0.,e)); c=mix(c,vec3(.07,.08,.15),(1.-smoothstep(-fwidth(l),0.,l))*.9);
        o=vec4(mix(vec3(.012),c,a),1.); }`]
  };
  function build(src) {
    var p = gl.createProgram();
    [gl.VERTEX_SHADER, gl.FRAGMENT_SHADER].forEach(function (t, i) { var s = gl.createShader(t); gl.shaderSource(s, src[i]); gl.compileShader(s); gl.attachShader(p, s); s.t = t; p[i] = s; });
    gl.linkProgram(p);
    return { p: p, u: null };
  }
  function check(prog) {                           // asked for once the people are here, so the phone can prepare the drawing in the background meanwhile
    var p = prog.p; if (!gl.getProgramParameter(p, gl.LINK_STATUS)) throw new Error(gl.getShaderInfoLog(p[0]) + gl.getShaderInfoLog(p[1]) + gl.getProgramInfoLog(p));
    var u = prog.u = {}, n = gl.getProgramParameter(p, gl.ACTIVE_UNIFORMS);
    for (var i = 0; i < n; i++) { var a = gl.getActiveUniform(p, i); u[a.name] = [gl.getUniformLocation(p, a.name), a.type]; }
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

  /* ---------- people ----------
     crowd.bin holds a dozen clothed people (MakeHuman, CC0) in a close-up and a distant version, and how each one walks and
     waits (motion capture from mocap.cs.cmu.edu, created with funding from NSF EIA-0196217). Made by website-tools/crowd. */
  var KINDS = [], ROWS = 24 + 1 + 12 + 1, BONES = 23, move;
  function people(raw) {
    var n = new DataView(raw).getUint32(0, true), head = JSON.parse(new TextDecoder().decode(new Uint8Array(raw, 4, n))), bytes = new Uint8Array(raw, 4 + n), q = 1 / head.q;
    function read(at, rows, cols) {                // undo the packing: low bytes, then high bytes, each value a step from the one before
      var t = rows * cols, o = new Int16Array(t);
      for (var c = 0; c < cols; c++) for (var r = 0, v = 0; r < rows; r++) { var i = at + c * rows + r; v = v + (bytes[i] | bytes[i + t] << 8) & 65535; o[r * cols + c] = v; }
      return o;
    }
    var frames = new Float32Array(head.kinds.length * ROWS * BONES * 12);
    head.kinds.forEach(function (k, kind) {
      k.row = kind * ROWS;
      k.clips.forEach(function (at, clip) {
        var N = head.frames[clip], d = read(at, N, BONES * 7), top = k.row + (clip ? 25 : 0);
        for (var f = 0; f <= N; f++) for (var b = 0; b < BONES; b++) {
          var i = (f % N) * BONES * 7 + b * 7, x = d[i] * q, y = d[i + 1] * q, z = d[i + 2] * q, w = d[i + 3] * q, l = 2 / (x * x + y * y + z * z + w * w);
          frames.set([1 - l * (y * y + z * z), l * (x * y - z * w), l * (x * z + y * w), d[i + 4] * q, l * (x * y + z * w), 1 - l * (x * x + z * z), l * (y * z - x * w), d[i + 5] * q,
            l * (x * z - y * w), l * (y * z + x * w), 1 - l * (x * x + y * y), d[i + 6] * q], ((top + f) * BONES + b) * 12);
        }
      });
      k.mesh = k.lods.map(function (m) {
        var d = read(m[1], m[0], 13), v = new ArrayBuffer(m[0] * 16), a = new Int16Array(v), s = new Int8Array(v), u = new Uint8Array(v);
        for (var i = 0; i < m[0]; i++) {
          var o = i * 16, e = i * 13; a.set([d[e], d[e + 1], d[e + 2]], o / 2);
          s[o + 6] = d[e + 3]; s[o + 7] = d[e + 4]; s[o + 8] = d[e + 5]; s[o + 9] = d[e + 7] >> 1;
          u[o + 10] = d[e + 8]; u[o + 11] = d[e + 9]; u[o + 12] = d[e + 10]; u[o + 13] = d[e + 6]; u[o + 14] = d[e + 11]; u[o + 15] = d[e + 12];
        }
        var vb = gl.createBuffer(), ib = gl.createBuffer(); gl.bindVertexArray(null);
        gl.bindBuffer(gl.ARRAY_BUFFER, vb); gl.bufferData(gl.ARRAY_BUFFER, v, gl.STATIC_DRAW);
        gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, ib); gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint16Array(read(m[3], m[2] * 3, 1)), gl.STATIC_DRAW);
        return { vb: vb, ib: ib, n: m[2] * 3 };
      });
      KINDS.push(k);
    });
    move = gl.createTexture(); gl.activeTexture(gl.TEXTURE1); gl.bindTexture(gl.TEXTURE_2D, move);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA16F, BONES * 3, frames.length / BONES / 12, 0, gl.RGBA, gl.FLOAT, frames);
    [gl.TEXTURE_MIN_FILTER, gl.TEXTURE_MAG_FILTER].forEach(function (f) { gl.texParameteri(gl.TEXTURE_2D, f, gl.LINEAR); });
    [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T].forEach(function (f) { gl.texParameteri(gl.TEXTURE_2D, f, gl.CLAMP_TO_EDGE); });
    gl.activeTexture(gl.TEXTURE0);
  }
  function drawn(mesh, inst) {                     // one mesh, repeated for everyone in an instance buffer
    var a = gl.createVertexArray(), F = gl.FLOAT; gl.bindVertexArray(a); gl.bindBuffer(gl.ARRAY_BUFFER, mesh.vb);
    gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.SHORT, false, 16, 0);
    gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 4, gl.BYTE, true, 16, 6);
    gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 4, gl.UNSIGNED_BYTE, false, 16, 10);
    gl.enableVertexAttribArray(3); gl.vertexAttribPointer(3, 2, gl.UNSIGNED_BYTE, true, 16, 14);
    gl.bindBuffer(gl.ARRAY_BUFFER, inst);
    [4, 5].forEach(function (l, j) { gl.enableVertexAttribArray(l); gl.vertexAttribPointer(l, 4, F, false, 32, j * 16); gl.vertexAttribDivisor(l, 1); });
    gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, mesh.ib); gl.bindVertexArray(null); return a;
  }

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
  var P = {}, W = 1, H = 1, HALF = [7.6, 3.5];
  for (var key in SRC) P[key] = build(SRC[key]);

  var COUNT = small ? 170 : 330, folk = [], CHILD = 11, guest = { kind: 0, x: 3, z: 30, h: Math.PI, step: 0, s: 1.02, tone: -.31, clock: 0, v: 0, w: 0 };
  function rnd(a, b) { return a + Math.random() * (b - a); }
  function gather() {
    var i, p, kind = 0;
    for (i = 0; i < COUNT; i++) {
      p = { kind: kind++ % CHILD, x: rnd(-20, 20), z: rnd(-64, 40), step: rnd(0, 1), clock: rnd(0, 1), s: rnd(.95, 1.04), tone: rnd(.05, 1), v: 0, w: 1, dir: Math.random() < .62 ? -1 : 1, lane: rnd(0, 3.2), keen: rnd(.86, 1.06), sway: rnd(0, 6.28) };
      p.r = p.kind === 0 || p.kind === 3 || p.kind === 5 ? .62 : .48;
      p.h = p.dir < 0 ? Math.PI : 0; folk.push(p);
      if (i % 9 === 4) {                           // someone waiting, often facing a friend
        p.waits = true; p.w = 0; p.x = (Math.random() < .5 ? -1 : 1) * rnd(10.5, 19); p.z = rnd(-6, 20); p.h = rnd(-3.1, 3.1);
        var q = folk[i - 1]; if (Math.random() < .6 && !q.with) { q.waits = true; q.w = 0; var d = rnd(.95, 1.25); q.x = p.x + Math.sin(p.h) * d; q.z = p.z + Math.cos(p.h) * d; q.h = p.h + Math.PI + rnd(-.35, .35); p.with = q; q.with = p; }
      } else if (i % 7 === 2) {                    // two who came together, sometimes a parent and child
        var a = folk[i - 1]; if (!a.waits && !a.with && !a.lead) { p.lead = a; a.with = p; p.with = a; p.side = Math.random() < .5 ? .78 : -.78; if (Math.random() < .4) { p.kind = CHILD; p.side *= .8; p.s = rnd(.92, 1.08); } p.dir = a.dir; p.h = a.h; p.x = a.x + p.side; p.z = a.z; }
      }
      p.stride = KINDS[p.kind].stride * p.s; p.pace = p.stride / 1.1 * p.keen; p.v = p.waits ? 0 : p.pace;
    }
    guest.stride = KINDS[guest.kind].stride * guest.s;
    KINDS.forEach(function (m, k) {
      m.mine = folk.filter(function (p) { return p.kind === k; }); if (k === guest.kind) m.mine.push(guest);
      m.near = new Float32Array(m.mine.length * 8); m.far = new Float32Array(m.mine.length * 8);
      m.buf = [m.near, m.far].map(function (d) { var b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b); gl.bufferData(gl.ARRAY_BUFFER, d.byteLength, gl.DYNAMIC_DRAW); return b; });
      m.close = drawn(m.mesh[0], m.buf[0]); m.away = drawn(m.mesh[1], m.buf[1]); m.shade = drawn(m.mesh[1], m.buf[0]);
    });
  }
  var floorVao = vao(function () { buffer([-160, 0, 130, 160, 0, 130, -160, 0, -190, 160, 0, -190], [3]); });
  var quadVao = vao(function () { buffer([-1, -1, 0, 1, -1, 0, -1, 1, 0, 1, 1, 0], [3]); });
  var phone = (function () {
    var v = [], idx = [], OX = HALF[0] + EDGE, OY = HALF[1] + EDGE, SEG = 14;
    function outline(inset) {                      // every edge turns around the same centre, so the border stays even all the way round
      var p = [], hx = OX - inset, hy = OY - inset, r = CORNER + EDGE - inset;
      [[1, 1, 0], [-1, 1, 90], [-1, -1, 180], [1, -1, 270]].forEach(function (c) {
        for (var i = 0; i <= SEG; i++) {
          var t = (c[2] + 90 * i / SEG) * Math.PI / 180, x = Math.cos(t), y = Math.sin(t);
          p.push([c[0] * (hx - r) + r * x, c[1] * (hy - r) + r * y, x, y]);
        }
      });
      return p;
    }
    function loft(rings, m) {                      // rings: inset, depth, how much it faces out, how much it faces forward
      var b = v.length / 7, n = (SEG + 1) * 4;
      rings.forEach(function (g) { outline(g[0]).forEach(function (p) { v.push(p[0], p[1], g[1], p[2] * g[2], p[3] * g[2], g[3], m); }); });
      for (var k = 0; k < rings.length - 1; k++) for (var i = 0; i < n; i++) { var a = b + k * n + i, c = b + k * n + (i + 1) % n; idx.push(a, c, a + n, c, c + n, a + n); }
      var o = v.length / 7, l = b + (rings.length - 1) * n; v.push(0, 0, rings[rings.length - 1][1], 0, 0, 1, m);
      for (var j = 0; j < n; j++) idx.push(o, l + j, l + (j + 1) % n);
    }
    function box(x, y, z, a, b, c, m) {
      [[1, 0, 0], [-1, 0, 0], [0, 1, 0], [0, -1, 0], [0, 0, 1]].forEach(function (d) {
        var o = v.length / 7, u = d[0] ? [0, 1, 0] : [1, 0, 0], w = d[2] ? [0, 1, 0] : [0, 0, 1];
        [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(function (q) { v.push(x + (d[0] + u[0] * q[0] + w[0] * q[1]) * a, y + (d[1] + u[1] * q[0] + w[1] * q[1]) * b, z + (d[2] + u[2] * q[0] + w[2] * q[1]) * c, d[0], d[1], d[2], m); });
        idx.push(o, o + 1, o + 2, o, o + 2, o + 3);
      });
    }
    loft([[.17, -.60, .2, -1], [.05, -.54, .7, -.7], [0, -.42, 1, 0], [0, .25, 1, 0], [.02, .295, .85, .5], [.05, .325, .4, .9], [.08, .335, .1, 1]], 0);
    loft([[.07, .33, 1, .2], [.08, .34, .7, .7], [.11, .343, 0, 1]], 1);
    [[3.35, .31], [1.95, .52], [.55, .52]].forEach(function (b) { box(b[0], OY + .02, -.16, b[1], .05, .14, 0); }); box(1.6, -OY - .02, -.16, .85, .05, .14, 0);   // buttons
    [[OX - 1.8, 1], [OX - 1.8, -1], [1.8 - OX, 1], [1.8 - OX, -1]].forEach(function (b) { box(b[0], b[1] * OY, -.16, .045, .006, .28, 2); });                          // antenna lines
    return { vao: vao(function () { buffer(v, [3, 3, 1]); }, idx), n: idx.length };
  })();
  var hall = (function () {                        // one rib and the recess behind it
    var v = [], idx = [], N = 56, cut = [[2.6, 1.4], [1.3, -.6], [.9, -1], [-.9, -1], [-1.3, -.6], [-2.6, 1.4], [-4.6, 1.4]], tone = [.75, 1.25, 1.5, 1.1, .6, .30];
    for (var i = 0; i < cut.length - 1; i++) {
      var a = cut[i], b = cut[i + 1], dz = b[0] - a[0], dk = b[1] - a[1], l = Math.hypot(dz, dk), nz = -dk / l, nk = dz / l, o = v.length / 7;
      for (var j = 0; j <= N; j++) [a, b].forEach(function (q, e) { v.push(j / N, q[0], q[1], nz, nk, i === 0 && !e ? .35 : i === 4 && e ? .3 : tone[i], 0); });
      for (j = 0; j < N; j++) idx.push(o + j * 2, o + j * 2 + 1, o + j * 2 + 2, o + j * 2 + 1, o + j * 2 + 3, o + j * 2 + 2);
    }
    return { vao: vao(function () { buffer(v, [3, 4]); }, idx), n: idx.length };
  })();
  var ringVao = vao(function () { for (var v = [], i = 0; i <= 90; i++) { var t = .035 + .93 * i / 90; v.push(t, -1, t, 1); } buffer(v, [2]); });
  var jet = (function () {                         // the airliner outside, as a silhouette
    var v = [], idx = [], S1 = 1.25, X = -1, Z = -118, yaw = Math.PI - 2.62, c = Math.cos(yaw), s = Math.sin(yaw), n = 18;
    function put(x, y, z) { v.push(X + S1 * (x * c + z * s), S1 * y, Z + S1 * (z * c - x * s)); }
    function tube(prof, cy, cz, rise) {
      var o = v.length / 3; prof.forEach(function (p) { for (var i = 0; i <= n; i++) { var t = i / n * Math.PI * 2; put(p[0], cy + rise * Math.max(0, 18 - p[0] - 26) + p[1] * Math.sin(t), cz + p[1] * Math.cos(t)); } });
      for (var k = 0; k < prof.length - 1; k++) for (var i = 0; i < n; i++) { var a = o + k * (n + 1) + i; idx.push(a, a + 1, a + n + 1, a + 1, a + n + 2, a + n + 1); }
    }
    function fin(p) { var o = v.length / 3; p.forEach(function (q) { put(q[0], q[1], q[2]); }); idx.push(o, o + 1, o + 2, o, o + 2, o + 3); }
    tube([[0, .02], [.3, .55], [1, 1.05], [2.2, 1.55], [4, 1.9], [6, 2], [26, 2], [30, 1.75], [34, 1.15], [37.5, .35]].map(function (p) { return [18 - p[0], p[1]]; }), 3.9, 0, .09);
    [-1, 1].forEach(function (g) {
      fin([[4, 3, g * 1.8], [-8, 5.2, g * 18], [-10, 5.2, g * 18], [-6, 3, g * 1.8]]); fin([[4, 3.3, g * 1.8], [-8, 5.4, g * 18], [-10, 5.4, g * 18], [-6, 3.3, g * 1.8]]); fin([[-14, 5, g * .8], [-18.5, 5.6, g * 6.5], [-20, 5.6, g * 6.5], [-18.5, 5, g * .8]]);
      tube([[3.6, .85], [3.4, 1.05], [2, 1.12], [0, .8], [-.6, .5]], 2.1, g * 6.2, 0); fin([[-2, 3, g * 3], [-2, 0, g * 3], [-3, 0, g * 3], [-3, 3, g * 3]]);
    });
    fin([[-12.5, 5.6, 0], [-18, 12.4, 0], [-20.6, 12.4, 0], [-18.8, 5.6, 0]]); fin([[13, 2.5, 0], [13, 0, 0], [12.2, 0, 0], [12.2, 2.5, 0]]);
    return { vao: vao(function () { buffer(v, [3]); }, idx), n: idx.length };
  })();
  // the floor's reflection: the same hall drawn upside down into a smaller picture
  var mirror = { fb: gl.createFramebuffer(), tex: gl.createTexture(), depth: gl.createRenderbuffer(), w: 0, h: 0 };
  function sizeMirror(w, h) {
    if (mirror.w === w && mirror.h === h) return; mirror.w = w; mirror.h = h; gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, mirror.tex);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA8, w, h, 0, gl.RGBA, gl.UNSIGNED_BYTE, null);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    gl.bindRenderbuffer(gl.RENDERBUFFER, mirror.depth); gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, w, h);
    gl.bindFramebuffer(gl.FRAMEBUFFER, mirror.fb); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, mirror.tex, 0); gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, mirror.depth);
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.activeTexture(gl.TEXTURE0);
  }

  /* ---------- what's on the phone's screen ---------- */
  var tex = gl.createTexture(), art = document.createElement('canvas'), pen = art.getContext('2d'), TW = 1520, TH = 700, lastArt = '';
  art.width = TW; art.height = TH;
  var FACE = '-apple-system, BlinkMacSystemFont, Roboto, "Sign", "Segoe UI", "Noto Sans", "Hiragino Sans", "Noto Sans JP", sans-serif';
  var aniso = gl.getExtension('EXT_texture_filter_anisotropic'), past = gl.createTexture();
  [tex, past].forEach(function (t) {
    gl.bindTexture(gl.TEXTURE_2D, t); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(4));
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR_MIPMAP_LINEAR);
    gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE); gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
    if (aniso) gl.texParameterf(gl.TEXTURE_2D, aniso.TEXTURE_MAX_ANISOTROPY_EXT, 8);
  });
  // nothing on the screen ever snaps: one picture melts into the next, and the words are gone while the phone turns
  var fade = 1, words = 1, plain = null, on = null;
  function kind(o) { return o.keys ? 'keys' + o.tall : JSON.stringify(o); }     // typing is one picture that keeps changing
  function show(o, roll, dt, now) {
    var bg = rgb(o.bg);
    if (now || !on) { paint(o); on = o; fade = words = 1; plain = bg; return true; }
    fade = Math.min(1, fade + dt * 3);
    plain = plain.map(function (v, j) { return mix(v, bg[j], 1 - Math.exp(-dt * 7)); });
    var turned = on.tall !== o.tall, clear = turned ? 0 : clamp((Math.abs(roll - .5) * 2 - .5) / .45, 0, 1);
    words += clamp(clear - words, -dt * 7, dt * 4);
    if (kind(on) === kind(o)) { paint(o); on = o; }
    else if (turned ? words < .01 : fade === 1) { var t = tex; tex = past; past = t; paint(o); on = o; fade = turned ? 1 : 0; }
    return fade === 1 && Math.abs(words - clear) < .01 && kind(on) === kind(o);
  }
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
    var mid = o.tall ? w / 2 : w * .478, fg = ink(o.bg); pen.fillStyle = fg; pen.textAlign = 'center'; pen.textBaseline = 'middle';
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
    if (o.hint) { pen.globalAlpha = .9; var f = wrap(o.hint, w * .8, h * .3, 74); pen.font = '600 ' + f.size + 'px ' + FACE; f.lines.forEach(function (l, k) { pen.fillText(l, mid, h / 2 + (k - (f.lines.length - 1) / 2) * f.size * 1.2); }); pen.globalAlpha = 1; }
    if (o.text !== undefined && (o.text || o.caret)) {
      var b = wrap(o.fit ? o.fit.replace(/ /g, '\u00a0') : o.text || ' ', w * (o.tall ? .84 : .80), h * (o.tall ? .80 : .86), h * .62), n = b.lines.length; pen.font = '900 ' + b.size + 'px ' + FACE;
      if (o.fit) {                                 // typing: size is fixed by the finished name
        var full = pen.measureText(o.fit).width, x = mid - full / 2; pen.textAlign = 'left'; pen.fillText(o.text, x, h / 2);
        if (o.caret) { pen.fillStyle = '#FFCB00'; pen.fillRect(x + pen.measureText(o.text).width + b.size * .05, h / 2 - b.size * .5, b.size * .07, b.size); }
      } else b.lines.forEach(function (l, k) { pen.fillText(l, mid, h / 2 + (k - (n - 1) / 2) * b.size * 1.04 + b.size * .03); });
    }
    gl.bindTexture(gl.TEXTURE_2D, tex); gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, art); gl.generateMipmap(gl.TEXTURE_2D);
  }

  var rtl = root.dir === 'rtl';                     // Arabic reads from the right, so the phone moves to the left

  /* ---------- scenes: where the camera stands and how bright the sign is ----------
     eye, at: camera and what it looks at. d / m: where the phone sits on wide and narrow screens (-1 to 1),
     then how much the text side fades out. far: extra distance on narrow screens. */
  var S = {
    hero:    { eye: [-9, 5.2, 31], at: [0, 5, 0], fov: 40, roll: 0, power: 1.15, reach: 16, flood: 0, crowd: 1, d: [.24, .10], m: [0, .36], sx: 0, sy: .55, sb: .3 },
    open:    { eye: [6, 4.2, 30], at: [0, 7.4, 0], fov: 38, roll: 1, power: .8, reach: 9, flood: 0, crowd: 1, d: [.36, .02], m: [0, .38], sx: .55, sy: .8, sb: 0 },
    type:    { eye: [-3, 5.4, 26], at: [0, 7.6, 0], fov: 38, roll: 1, power: .85, reach: 11, flood: 0, crowd: 1, d: [.36, .02], m: [0, .38], sx: .55, sy: .8, sb: 0 },
    show:    { eye: [-8, 6.6, 33], at: [0, 4.6, 0], fov: 40, roll: 0, power: 1.1, reach: 30, flood: 1, crowd: 1, d: [.34, .16], m: [0, .38], sx: .88, sy: 1, sb: 0 },
    awake:   { eye: [11, 4.2, 26], at: [0, 4.4, 0], fov: 42, roll: 0, power: .95, reach: 6, flood: 0, crowd: 1, d: [.36, .10], m: [0, .38], sx: .6, sy: .8, sb: 0 },
    bright:  { eye: [-7, 12.6, 31], at: [0, 3, 2], fov: 44, roll: 0, power: 1.9, reach: 40, flood: 1, crowd: 1, d: [.34, .10], m: [0, .38], sx: .88, sy: 1, sb: 0 },
    wrap:    { eye: [5, 3.4, 31], at: [0, 4.8, 0], fov: 42, roll: 0, power: 1, reach: 14, flood: 1, crowd: 1, d: [.40, .10], m: [0, .38], sx: .88, sy: 1, sb: 0 },
    offline: { eye: [0, 13.4, 24], at: [0, 1.6, 3], fov: 42, roll: 0, power: 1.1, reach: 9, flood: 0, crowd: 1, d: [.34, 0], m: [0, .36], sx: .6, sy: .8, sb: 0 },
    many:    { eye: [-12, 7, 28], at: [0, 4.2, 0], fov: 42, roll: 0, power: 1.1, reach: 30, flood: 1, crowd: 1, d: [.36, .10], m: [0, .38], sx: .88, sy: 1, sb: 0 },
    clean:   { eye: [0, 3.6, 31], at: [0, 5, 0], fov: 42, roll: 0, power: 1.1, reach: 30, flood: 1, crowd: 0, d: [.42, .02], m: [0, .38], sx: .7, sy: 1, sb: 0 },
    colours: { eye: [9, 5.4, 29], at: [0, 4.6, 0], fov: 42, roll: 0, power: 1.1, reach: 30, flood: 1, crowd: 1, d: [.34, .12], m: [0, .38], sx: .88, sy: 1, sb: 0 },
    found:   { eye: [-4, 3.6, 34], at: [0, 5, 0], fov: 40, roll: 0, power: 1.1, reach: 13, flood: 0, crowd: 0, d: [.42, .06], m: [0, .38], sx: .6, sy: .8, sb: 0 }
  };
  var beats = [].map.call(document.querySelectorAll('[data-scene]'), function (el) { return { el: el, name: el.dataset.scene, y: 0 }; });
  var covers = [].slice.call(document.querySelectorAll('[data-cover]')), coverY = [];
  var name0 = canvas.dataset.name || 'Mr Smith', name1 = canvas.dataset.name2 || 'J. Smith', hint = canvas.dataset.hint || 'Tap to enter name';

  function top(e) { var t = 0; for (; e; e = e.offsetParent) t += e.offsetTop; return t - PORT; }   // where it sits on the page, whatever it's animating
  function lines(els) {                            // left and right edge of the words themselves
    var l = 1e9, r = -1e9;
    els.forEach(function (e) {
      for (var t = document.createTreeWalker(e, 4), n; n = t.nextNode();) {   // text only, because a block's own box is as wide as its column
        var g = document.createRange(); g.selectNodeContents(n); [].forEach.call(g.getClientRects(), function (q) { if (q.width > 2) { l = Math.min(l, q.left); r = Math.max(r, q.right); } });
      }
      var b = e.querySelector('img'); if (b) { b = b.getBoundingClientRect(); l = Math.min(l, b.left); r = Math.max(r, b.right); }
    });
    return [l, r];
  }
  function beside(els, top, bottom, edge) { var x = lines(els), w = innerWidth; return rtl ? [edge, top, x[0] - 22, bottom] : [x[1] + 22, top, w - edge, bottom]; }
  function room(b) { return Math.min(b[2] - b[0], (b[3] - b[1]) * 2.1); }   // how wide a sign fits in there
  function measure() {
    var w = innerWidth, h = tallness(), tall = w / h <= 1, head = 76, edge = w <= 760 && !tall ? 66 : 10;   // small phones on their side: stay clear of the pause button
    beats.forEach(function (b, i) {
      var el = b.el, h1 = el.querySelector('h1'), words = [].slice.call(el.querySelectorAll('h1,h2,h3,p,.n,.app-badge')).filter(function (e) { return e.offsetParent; }), start = top(el.closest('.hold') || el), from = Math.min.apply(0, words.map(top)) + start - top(el);   // a section that's holding its place is measured where it started
      b.y = start + el.offsetHeight / 2; b.start = start; b.end = start + el.offsetHeight; b.top = from; b.stand = el.classList.contains('stand');
      if (b.stand) { b.y = start + h * .5; b.low = 14 + el.querySelector('h2').offsetTop - 28; b.high = Math.max(170, b.low - document.querySelector('.footer').offsetHeight + (inner ? UNDER : 0)); }
      // the free space for the sign, as left, top, right, bottom on the screen
      if (h1) {
        var above = [10, head, w - 10, from - 26], side = beside([h1], head, Math.min(top(el.querySelector('.hero__side')) - 26, h * .72), edge);
        b.box = !tall && room(side) > room(above) ? side : above;
      } else b.box = tall ? [10, head, w - 10, (el.querySelector('.held') ? from : from - (b.y - h / 2)) - 24] : beside(words, head, h - 12, edge);
    });
    coverY = [];                                    // neighbouring sections count as one, so nothing is drawn behind the seam between them
    covers.forEach(function (c) { var t = top(c), b = t + c.offsetHeight, l = coverY[coverY.length - 1]; if (l && t <= l[1] + 1) l[1] = Math.max(l[1], b); else coverY.push([t, b]); });
  }
  /* How much detail the machine can keep up with. 0 is everything; 1 leaves the people out of the floor's reflection; 2 and 3 are a little softer.
     4 is properly coarse, only for machines that can't manage 14 frames a second otherwise.
     Only under 25 frames a second counts as slow, because laptops saving battery hold every page at 30. If a softer picture isn't any faster, sharpness
     wasn't the problem and it goes back. After a slow spell it climbs again, but not to a level it has already had to leave twice. */
  var level = 0, SHARP = [1.75, 1.75, 1.5, 1.25, .9], pace = [], seen = 0, steady = 0, before = 0, best = 0, climbed = false, sure = false;
  function judge(gap) {
    if (gap > 1000 || sure) return;                                          // the tab was away
    seen += gap; if (seen < 2500) return;                                    // the page is still loading
    pace.push(gap); if (pace.length < (handheld ? 24 : 45) && (seen < (handheld ? 3300 : 5500) || pace.length < 6)) return;   // phones run hot, so they get a quicker answer
    var mid = pace.sort(function (a, b) { return a - b; })[pace.length >> 1], was = level;
    pace = []; seen = 2500;
    if (handheld && level > 2 && mid > 45) return rest();
    if (mid > (handheld ? 36 : 40)) {
      steady = 0; if (level === 1) before = mid;
      if (level === 3 && mid > before * .85) { level = 1; sure = true; }
      else if (level < 3 || (level === 3 && mid > 70)) { level++; if (climbed) best = level; }
    } else if (level > best && ++steady > (handheld ? 12 : 3)) { steady = 0; climbed = true; level--; }
    if (level !== was) { seen = 1500; size(); }
  }
  /* Still pictures melt into each other: the last one lies on top of the new one and fades away. */
  var melts = null;
  function melt() {
    if (!melts) melts = [0, 1].map(function () { var c = document.createElement('canvas'); c.className = 'melt'; canvas.after(c); return c; });
    melts[0].offsetWidth; melts[0].className = 'melt';
    var c = melts[1]; melts.reverse(); if (c.width !== W || c.height !== H) { c.width = W; c.height = H; } c.getContext('2d').drawImage(canvas, 0, 0);   // kept for next time
  }
  function rest() { weak = true; level = 3; root.classList.add('hall-still'); size(); wake(); }
  /* On an iPhone the canvas reaches past the window, behind the clock and Safari's address bar (home.css).
     Everything is still laid out for the window itself: PAGE is how much of the canvas that is, OVER how much sticks out above it. */
  /* A phone's address bar shrinks and grows while people scroll, and the window's height changes with it, dozens of times. Nothing here needs to move for that.
     Where the page itself stands still (inner) the address bar never changes size, but Safari can report a wrong height while it's opening, so there it's always followed. */
  var winW = 0, winH = 0;
  function tallness() { if (!handheld || inner || innerWidth !== winW || Math.abs(innerHeight - winH) > 160) { winW = innerWidth; winH = innerHeight; } return winH; }
  var boxW = 0, boxH = 0, boxV = 0, OVER = 0, UNDER = 0, PAGE = 1;
  function size() {
    small = innerWidth < 760;
    var d = Math.min(devicePixelRatio || 1, SHARP[level] * (small ? 1.15 : 1)), w = boxW = canvas.clientWidth, h = boxH = canvas.clientHeight; boxV = tallness();
    OVER = PORT; UNDER = Math.max(0, h - OVER - boxV); PAGE = Math.max(.2, 1 - (OVER + UNDER) / Math.max(1, h));
    W = Math.max(1, Math.round(w * d)); H = Math.max(1, Math.round(h * d));
    if (canvas.width !== W || canvas.height !== H) { canvas.width = W; canvas.height = H; }
    measure(); aim();
  }
  function aim() {                                 // works out where the live phone will be, without drawing it
    if (shown || !poster || boxW <= 300) return;
    aiming = true; cur = null; try { frame(performance.now()); } finally { aiming = false; cur = null; on = null; last = 0; }
    var e = window.PickUpHall.sign; if (e) pin([e[0], e[1] + OVER, e[2], e[3] + OVER]);
  }

  /* ---------- colour changes spread outwards from the phone ---------- */
  var colA = 0, colB = 0, wipe = 9, picked = YELLOW, chosen = 0, autoCol = YELLOW, manyAt = 0;
  function v4(i) { var c = rgb(COLOURS[i]); return [c[0], c[1], c[2], i === 0 ? 0 : 1]; }
  function turnTo(i) { if (i === colB) return; colA = colB; colB = i; wipe = 0; }
  window.PickUpHall = { colours: COLOURS, ink: ink, pick: function (i) { picked = chosen = i; wake(); }, pause: function (v) { paused = v; wake(); } };

  /* ---------- the crowd ----------
     People go where they face. They turn and change pace gradually, look ahead, and step aside before they'd bump into someone. */
  var cells = new Map(), mouse = null, CELL = 2.4;
  function turn(a) { return Math.atan2(Math.sin(a), Math.cos(a)); }
  function spot(x, z) { return (Math.floor(x / CELL) + 500) * 1000 + Math.floor(z / CELL) + 500; }
  function walk(dt, hw) {
    var i, p, k, c; cells.clear();
    for (i = 0; i < folk.length; i++) { p = folk[i]; p.vx = Math.sin(p.h) * p.v; p.vz = Math.cos(p.h) * p.v; k = spot(p.x, p.z); c = cells.get(k); if (c) c.push(p); else cells.set(k, [p]); }
    for (i = 0; i < folk.length; i++) {
      p = folk[i]; p.clock += dt / 7;
      if (p.waits) { p.w = 0; continue; }
      var tx = Math.sin(p.z * .11 + p.sway) * .10 * p.pace, tz = p.dir * p.pace, l = p.lead, hurry = 1;
      if (l && Math.abs(l.z - p.z) < 6) {          // keep beside the one they're with
        var ox = Math.cos(l.h) * p.side, oz = -Math.sin(l.h) * p.side; tx = l.vx + (l.x + ox - p.x) * 1.1; tz = l.vz + (l.z + oz - p.z) * 1.1; hurry = 1.25;
      } else {
        var ahead = -p.z * p.dir, side = p.x < 0 ? -1 : 1, clear = hw + 1.4 + p.lane;   // round the phone, in one long curve
        if (Math.abs(p.x) < clear && ahead > -1 && ahead < 17) { var ax = side * clear - p.x, az = Math.max(ahead - 1.5, 1.2) * p.dir, al = p.pace / Math.hypot(ax, az); tx = ax * al; tz = az * al; }
        else if (Math.abs(p.x) > 20) tx -= side * .5;
      }
      for (var a = -1; a < 2; a++) for (var b = -1; b < 2; b++) {
        var cell = cells.get(spot(p.x + a * CELL, p.z + b * CELL)); if (!cell) continue;
        for (var j = 0; j < cell.length; j++) {
          var q = cell[j]; if (q === p) continue;
          var dx = p.x - q.x, dz = p.z - q.z, room = (p.r + q.r) * (q === p.with ? .55 : 1), now = Math.hypot(dx, dz) || .01;
          var rx = p.vx - q.vx, rz = p.vz - q.vz, rr = rx * rx + rz * rz, t = rr > .01 ? clamp(-(dx * rx + dz * rz) / rr, 0, 2.2) : 0;   // when they'd be closest
          var fx = dx + rx * t, fz = dz + rz * t, f = Math.hypot(fx, fz);
          if (f < room) { if (f < .05) { fx = -p.vz * .1; fz = p.vx * .1; f = Math.hypot(fx, fz) || 1; } var push = (room - f) / f * 2.6 / (t + .35); tx += fx * push; tz += fz * push * .6; }
          if (now < room * .8) { var out = (room * .8 - now) * Math.min(1, dt * 2) / now; p.x += dx * out; p.z += dz * out; }
        }
      }
      var spin = 1.9;
      if (mouse) { var mx = p.x - mouse[0], mz = p.z - mouse[1], m = Math.hypot(mx, mz) + .01; if (m < 3.6) { var g = (3.6 - m) * 1.5 / m; tx += mx * g; tz += mz * g; spin = 3.4; hurry = 1.5; } }
      var want = Math.hypot(tx, tz), off = want > .05 ? turn(Math.atan2(tx, tz) - p.h) : 0;
      p.h = turn(p.h + clamp(off * 3.2, -spin, spin) * dt);
      var go = clamp(want * Math.max(Math.cos(off), 0), 0, p.pace * hurry); p.v += clamp(go - p.v, -2.6 * dt, 1.6 * dt);
      p.x += Math.sin(p.h) * p.v * dt; p.z += Math.cos(p.h) * p.v * dt;
      if (Math.abs(p.x) < hw + .5 && Math.abs(p.z) < .9) p.z = p.z > 0 ? .9 : -.9;
      stride(p, dt);
      if (p.z * p.dir > (p.dir < 0 ? 69 : 43) && (!l || Math.abs(l.z - p.z) > 6)) { p.z = p.dir < 0 ? rnd(39, 43) : rnd(-70, -66); p.x = rnd(-20, 20); p.h = p.dir < 0 ? Math.PI : 0; p.v = p.pace; if (p.with && p.with.lead === p) { p.with.x = p.x + p.with.side; p.with.z = p.z; p.with.h = p.h; } }
    }
  }
  function stride(p, dt) {                         // slow walkers take shorter steps; feet always cover the ground they should
    var w = clamp(Math.sqrt(p.v / (p.stride / 1.1)) * 1.04, 0, 1); p.w += (w - p.w) * Math.min(1, dt * 6);
    p.step = (p.step + p.v * dt / (p.stride * Math.max(p.w, .3))) % 1;
  }

  /* ---------- frame ---------- */
  var open = false, tired = false, drawing = false, trial = false, lastly = '', moved = 0, skip = false, calmly = false, pose = null, cur = null, time = 0, last = 0, raf = 0, paused = false, dirty = true, shown = false, aiming = false;
  function state(pos) {
    var a = beats[0], b = beats[0], t = 0;
    for (var i = 0; i < beats.length; i++) { if (beats[i].y <= pos) { a = beats[i]; b = beats[i + 1] || a; } }
    if (a !== b) t = clamp((pos - a.y) / (b.y - a.y), 0, 1);
    return { a: a.name, b: b.name, boxA: a.box, boxB: b.box, t: calm.matches ? (t > .5 ? 1 : 0) : ease((t - .18) / .64), raw: t };
  }
  function blend(k) {
    var a = S[k.a], b = S[k.b], o = {}, t = k.t, drift = handheld && !weak && !calm.matches ? mix(t, k.raw, .22) : t;   // on phones the camera never quite stops while a finger is moving
    for (var n in a) o[n] = Array.isArray(a[n]) ? a[n].map(function (v, j) { return mix(v, b[n][j], drift); }) : mix(a[n], b[n], n === 'roll' || n === 'flood' ? t : drift);
    o.box = k.boxA.map(function (v, j) { return mix(v, k.boxB[j], t); });
    return o;
  }
  function chase(o, dt) {
    cur = !cur || calm.matches || handheld ? o : follow(cur, o, 1 - Math.exp(-dt * 7));   // on phones the scroll position itself is smoothed (trail)
  }
  /* Phones: the hall follows a smoothed copy of the scroll position. Safari only tells a page where it is 60 times a second at best, and about 10 while
     its address bar changes size, so a hall drawn from the position itself jumps (Jamie's recordings, 26 Dec 2026). Two steps, so the speed never jumps either. */
  var trailA = 0, trailB = 0;
  function trail(y, dt, fresh) {
    if (fresh || Math.abs(y - trailB) > winH * 1.6) { trailA = trailB = y; cur = null; return y; }
    var t = 1 - Math.exp(-dt * 13); trailA += (y - trailA) * t; trailB += (trailA - trailB) * t; return trailB;
  }
  function follow(a, b, t) { var r = {}; for (var n in b) r[n] = Array.isArray(b[n]) ? b[n].map(function (v, j) { return mix(a[n][j], v, t); }) : mix(a[n], b[n], t); return r; }
  function shift(c, wide) { return wide ? [rtl ? -c.d[0] : c.d[0], c.d[1]] : c.m; }
  var pointer = [0, 0], lean = [0, 0];

  function frame(now) {
    raf = 0; if (!open && !trial && !aiming) return;
    // a phone that isn't being scrolled draws every second frame, which keeps it cool enough to be quick when it is
    var easy = handheld && tired && !pose && calmly && now - moved > 900 && last; if (easy && (skip = !skip)) { wake(); return; }
    var gap = now - last, dt = Math.min(gap / 1000 || .016, .05); last = now;
    var still = paused || calm.matches, y = aiming ? 0 : where(), vh = tallness();
    var hidden = coverY.some(function (c) { return c[0] <= y - OVER && c[1] >= y + vh + UNDER; });
    if (hidden || document.hidden) { cur = null; return; }
    if (!still && !aiming) { time += dt; if (!trial) judge(easy ? gap - 17 : gap); }
    if (handheld && !weak && !pose && !calm.matches) y = trail(y, dt, !cur);

    var k = state(y + vh / 2), at = k.t > .5 ? k.b : k.a, fresh = handheld && !cur; chase(pose ? pose.scene : blend(k), dt);
    var c = cur, asp = W / (H * PAGE), wide = asp > 1;

    // which colour the sign should be
    var want = 0;                                   // black is what the app starts with, so it stays until the page talks about colours
    if (at === 'found') want = chosen;              // ends on the colour the visitor picked, if they picked one
    if (at === 'many') { if (!still && time - manyAt > 1.15) { manyAt = time; do { autoCol = 1 + Math.floor(Math.random() * 21); } while (autoCol === colB); } want = autoCol; }
    if (at === 'colours') want = picked;
    if (pose) { colA = colB = pose.colour; wipe = 9; want = colB; }
    turnTo(want); wipe = calm.matches || fresh ? 9 : wipe + dt * 3.4;

    // what the screen says
    var scr = { bg: COLOURS[colB], text: name0 };
    if (at === 'open') scr = { bg: '#000000', hint: hint };
    if (at === 'type') {
      var self = beats.find(function (b) { return b.name === 'type'; }), n = weak ? 1 : clamp(((y + vh / 2) - (self.y - vh * .34)) / (vh * .5), 0, 1);
      var typed = name0.slice(0, Math.round(n * name0.length));
      scr = { bg: '#000000', text: typed, fit: name0, caret: still || (time * 1.7 % 1) < .6, keys: 1, press: n < 1 ? typed.slice(-1).toUpperCase() : '' };
    }
    if (at === 'wrap') scr.text = NAMES[Math.floor(time / 1.9) % NAMES.length];
    if (at === 'colours') scr.text = name1;
    if (pose) scr = { bg: COLOURS[pose.colour], text: pose.text };
    scr.tall = pose ? false : S[at].roll > .5; var settled = show(scr, c.roll, dt, pose || calm.matches || fresh) && Math.abs(c.roll - blend(k).roll) < .004;

    // page text over the hall: black or white, whichever reads
    var lit = c.flood > .55 && colB !== 0 && wipe > .35, col = lit ? ink(COLOURS[colB]) : '#FFFFFF';
    if (root.dataset.ink !== col) { root.dataset.ink = col; root.style.setProperty('--hall-ink', col); root.style.setProperty('--hall-ink-rgb', col === '#000000' ? '0,0,0' : '255,255,255'); }
    var under = lit ? COLOURS[colB] : '#060506';
    if (root.style.getPropertyValue('--hall-bg') !== under) { root.style.setProperty('--hall-bg', under); root.style.setProperty('--brim', lit ? under : '#101012'); }

    if (weak && !pose && !trial) {                  // one picture for each scene: scrolling within it draws nothing
      var id = [at, k.b, colB, lastArt, W, H, vh].join(); if (id === lastly) return; lastly = id; if (shown && melts) melts[0].className = 'melt on'; y = k.b === 'found' ? bottom() : y;
    }

    // camera
    lean[0] += (pointer[0] - lean[0]) * Math.min(1, dt * 3); lean[1] += (pointer[1] - lean[1]) * Math.min(1, dt * 3);
    var far = wide ? Math.max(1, 1.5 / asp) : clamp(.80 / asp, 1, 2.0), sh = shift(c, wide), at3 = c.at, roll = c.roll * Math.PI / 2;
    if (!wide && c.roll > .02) far = mix(far, clamp(.66 / asp, 1.1, 1.6) , c.roll);
    var scrim = 0, veil = 1, roomy = c.box, end = beats[beats.length - 1];
    if (!pose && k.b === 'found' && !(end.stand && y + vh < end.start - vh * .3)) {
      if (end.stand) {                              // phones: the sign rises before the footer comes in, so the words that move up with the footer never reach it
        var went = (y + vh - end.start) / vh, up = ease((went - .45) / .85), clear = ease((went - 1.12) / .5); scrim = .15 * clear; veil = ease((went - .6) / .5); far *= mix(1.3, 1, ease(went / 1.6));
        roomy = [10, mix(vh * .5, 84, up), innerWidth - 10, mix(mix(vh * .93, end.low, up), end.high, clear)];
      } else {
        var foot = wide ? Math.min(vh, end.end - y) - vh * .2 : Math.min(vh * .62, end.top - y - vh * .06); roomy = roomy.slice(); roomy[3] = mix(roomy[3], foot, k.a === k.b ? 1 : k.t); roomy[1] = Math.min(roomy[1], roomy[3] - 84);
      }
    }
    var hw = HALF[0] * Math.abs(Math.cos(roll)) + HALF[1] * Math.abs(Math.sin(roll)), hh = HALF[1] * Math.abs(Math.cos(roll)) + HALF[0] * Math.abs(Math.sin(roll));
    var pc = [0, hh + .33, 0], eye, vp, edge;
    function stand() {
      eye = c.eye.map(function (v, j) { return at3[j] + (v - at3[j]) * far; });
      eye[0] += lean[0] * 2.6; eye[1] = Math.max(1.2, eye[1] + lean[1] * 1.2); eye[0] += Math.sin(time * .22) * .5; if (eye[1] > 13.4) eye[1] = 13.4;
      vp = mul(lens(c.fov, asp, sh[0], sh[1]), look(eye, at3)); edge = [1e9, 1e9, -1e9, -1e9];
      [[-1, -1], [1, -1], [1, 1], [-1, 1]].forEach(function (q) {   // the phone's corners on the screen, in page pixels
        var x = q[0] * (hw + .3), y = pc[1] + q[1] * (hh + .3), w = vp[3] * x + vp[7] * y + vp[15], u = ((vp[0] * x + vp[4] * y + vp[12]) / w + 1) / 2 * innerWidth, v = (1 - (vp[1] * x + vp[5] * y + vp[13]) / w) / 2 * vh;
        edge = [Math.min(edge[0], u), Math.min(edge[1], v), Math.max(edge[2], u), Math.max(edge[3], v)];
      });
    }
    stand();
    if (roomy) {                                    // step back until the sign fits its space, then slide it in
      var near = far;
      for (var tries = 0; tries < 6; tries++) {
        var fits = Math.min((roomy[2] - roomy[0]) / (edge[2] - edge[0]), (roomy[3] - roomy[1]) / (edge[3] - edge[1])); if (fits >= .995 && (fits < 1.02 || far === near)) break;
        far = Math.min(Math.max(near, far / clamp(fits, .5, 2)), 4.4); stand();       // never so far back that the building is out of sight
      }
      var slide = function (a, b, lo, hi) { return b > hi ? hi - b : a < lo ? lo - a : 0; }, sx = slide(edge[0], edge[2], roomy[0], roomy[2]), sy = slide(edge[1], edge[3], roomy[1], roomy[3]);
      if (innerWidth <= 760 && innerWidth <= innerHeight && edge[2] + sx > innerWidth - 60) sy += clamp(136 - edge[1] - sy, 0, Math.max(0, roomy[3] - edge[3] - sy));   // phones: hang below the pause button when there's space
      if (sx || sy) { sh = [sh[0] + sx / innerWidth * 2, sh[1] - sy / vh * 2]; stand(); }
    }
    window.PickUpHall.sign = edge; if (aiming) return;
    if (PAGE < 1) vp = mul(new Float32Array([1, 0, 0, 0, 0, PAGE, 0, 0, 0, 0, 1, 0, 0, 1 - 2 * OVER / boxH - PAGE, 0, 1]), vp);   // from the window to the bigger canvas
    var cw = vp[3] * pc[0] + vp[7] * pc[1] + vp[11] * pc[2] + vp[15];
    var centre = [((vp[0] * pc[0] + vp[4] * pc[1] + vp[8] * pc[2] + vp[12]) / cw + 1) / 2, ((vp[1] * pc[0] + vp[5] * pc[1] + vp[9] * pc[2] + vp[13]) / cw + 1) / 2];

    if (!still || !shown) walk(still ? .001 : dt, hw);
    // the one who was being waited for: walks up as the last scene arrives, then stands and waits
    var f = beats[beats.length - 1], g = clamp(((y + vh) - (f.y - vh * .5)) / (vh * .95), 0, 1); guest.on = c.crowd < .5 && k.b === 'found';
    var gz = mix(17, 6.2, g); if (!guest.on) guest.z = 17;
    if (calm.matches) { guest.z = 6.2; guest.w = 0; }
    else if (!still) { var go = clamp((guest.z - gz) * 1.6, 0, 2.1); guest.v += clamp(go - guest.v, -2.6 * dt, 2 * dt); if (guest.v < .02) guest.v = 0; guest.z -= guest.v * dt; stride(guest, dt); guest.clock += dt / 7; }
    guest.x = 1.2 + (guest.z - 6.2) * .07; guest.h = Math.PI + .07;

    KINDS.forEach(function (m) {
      var n = [0, 0];
      m.mine.forEach(function (p) {
        if (p === guest ? !guest.on : p.z > eye[2] + 5 || p.z < -68) return;
        var o = Math.hypot(p.x - eye[0], p.z - eye[2], eye[1]) < (small ? 13 : 22) || p === guest ? 0 : 1, d = o ? m.far : m.near, e = n[o]++ * 8;
        d[e] = p.x; d[e + 1] = p.z; d[e + 2] = p.h; d[e + 3] = p.step; d[e + 4] = p.s; d[e + 5] = p.clock; d[e + 6] = p.tone; d[e + 7] = p.w;
      });
      [m.near, m.far].forEach(function (d, j) { if (!n[j]) return; gl.bindBuffer(gl.ARRAY_BUFFER, m.buf[j]); gl.bufferSubData(gl.ARRAY_BUFFER, 0, d, 0, n[j] * 8); });
      m.n = n;
    });
    function each(prog, shadow) {
      KINDS.forEach(function (m) {
        gl.uniform2f(prog.u.uRow[0], m.row, m.row + 25);
        [[shadow ? m.shade : m.close, m.mesh[shadow ? 1 : 0].n, m.n[0]], [m.away, m.mesh[1].n, m.n[1]]].forEach(function (d) { if (d[2]) { gl.bindVertexArray(d[0]); gl.drawElementsInstanced(gl.TRIANGLES, d[1], gl.UNSIGNED_SHORT, 0, d[2]); } });
      });
    }

    var U = { uVP: vp, uEye: eye, uLight: [0, Math.min(hh + .3, 3.1), .4], uRes: [W, H], uPage: [UNDER / boxH, PAGE], uC: centre, uA: v4(colA), uB: v4(colB), uWipe: wipe, uFlood: c.flood * 3.2, uPower: c.power, uReach: c.reach, uRoll: roll,
      uScrimX: wide ? c.sx * (rtl ? -1 : 1) : 0, uScrimY: wide ? c.sb : c.sy * veil, uScrimH: scrim, uPhone: pc, uHalf: HALF, uCrowd: c.crowd, uTex: 0, uPast: 3, uMix: ease(fade), uWords: ease(words), uPlain: plain, uMove: 1, uInk: scr.tall ? 0 : 1 - clamp(c.roll * 4, 0, 1) };
    lastU = U;
    // the vault reaches from behind the viewer to the end window; seen from above its roof, it's cut open
    var ribs = Math.min(34, Math.ceil((eye[2] + 12 + 82) / 7.2)); U.uFirst = -82 + 4.6 + (ribs - 1) * 7.2; U.uCut = mix(40, 5, clamp((eye[1] - 13.5) / 3, 0, 1)); U.uMirror = 2;
    U.uPix = Math.tan(c.fov * Math.PI / 360) / (H * PAGE) * 1.1;
    function sky(V) { gl.depthMask(false); set(P.back, V); gl.bindVertexArray(quadVao); gl.drawArrays(gl.TRIANGLES, 0, 3); gl.depthMask(true); }
    function room3d(V) {                           // nearest first, so hidden parts cost nothing
      gl.disable(gl.BLEND); set(P.hall, V); gl.bindVertexArray(hall.vao); gl.drawElementsInstanced(gl.TRIANGLES, hall.n, gl.UNSIGNED_SHORT, 0, ribs);
      set(P.jet, V); gl.bindVertexArray(jet.vao); gl.drawElements(gl.TRIANGLES, jet.n, gl.UNSIGNED_SHORT, 0);
    }
    function lights(V) {
      gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.depthMask(false);
      set(P.glass, V); gl.bindVertexArray(quadVao); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      gl.bindVertexArray(ringVao); V.uWide = 14; set(P.ring, V); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 182, ribs); V.uWide = 1; set(P.ring, V); gl.drawArraysInstanced(gl.TRIANGLE_STRIP, 0, 182, ribs);
      gl.disable(gl.BLEND); gl.depthMask(true);
    }
    function device(V) {
      set(P.body, V); gl.bindVertexArray(phone.vao); gl.drawElements(gl.TRIANGLES, phone.n, gl.UNSIGNED_SHORT, 0);
      set(P.screen, V); gl.bindVertexArray(quadVao); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
    }
    gl.enable(gl.DEPTH_TEST); gl.depthMask(true); gl.stencilMask(255);
    gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, past); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, tex);

    var M = Object.assign({}, U), part = level || small ? 3 : 2, mw = Math.max(1, Math.round(W / part)), mh = Math.max(1, Math.round(H / part)), low = mul(vp, new Float32Array([1, 0, 0, 0, 0, -1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1])), lw = low[7] * pc[1] + low[15];
    M.uVP = low; M.uRes = [mw, mh]; M.uC = [(low[4] * pc[1] + low[12]) / lw / 2 + .5, (low[5] * pc[1] + low[13]) / lw / 2 + .5]; M.uScrimX = M.uScrimY = 0;
    sizeMirror(mw, mh); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, null); gl.activeTexture(gl.TEXTURE0);
    gl.bindFramebuffer(gl.FRAMEBUFFER, mirror.fb); gl.viewport(0, 0, mw, mh); gl.clear(gl.DEPTH_BUFFER_BIT);
    device(M); room3d(M); sky(M); lights(M);
    if (!small && level === 0) { set(P.person, M); each(P.person, true); }        // slower machines leave the people out of the reflection
    gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, mirror.tex); gl.generateMipmap(gl.TEXTURE_2D); gl.activeTexture(gl.TEXTURE0);

    gl.viewport(0, 0, W, H); gl.clear(gl.DEPTH_BUFFER_BIT | gl.STENCIL_BUFFER_BIT);
    device(U); room3d(U); set(P.floor, U); gl.bindVertexArray(floorVao); gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4); sky(U);
    // shadows: each floor pixel is darkened once, however many people overlap
    gl.enable(gl.BLEND); gl.blendFunc(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA); gl.enable(gl.STENCIL_TEST); gl.stencilFunc(gl.EQUAL, 0, 255); gl.stencilOp(gl.KEEP, gl.KEEP, gl.INCR); gl.depthMask(false);
    set(P.shadow, U); each(P.shadow, true);
    gl.disable(gl.STENCIL_TEST); lights(U);
    set(P.person, U); each(P.person);
    gl.bindVertexArray(null);

    drawing = true; if (trial) return;
    if (weak && !pose) melt();
    if (!shown) { shown = true; root.classList.add('hall-on'); }
    dirty = false; calmly = settled && wipe > 4;
    if (!still || !settled) wake();
  }
  var lastU;
  function wake() { if (!raf) raf = requestAnimationFrame(frame); }
  port.addEventListener('scroll', function () { moved = performance.now(); wake(); }, { passive: true });
  addEventListener('resize', function () { var w = winW, h = winH; if (tallness() === h && winW === w && handheld) return; size(); wake(); });
  document.addEventListener('visibilitychange', wake);
  // Safari can run this before the styles arrive, when the canvas is still 300 by 150, so its size is followed rather than read once
  function fit() { if (canvas.clientWidth !== boxW || canvas.clientHeight !== boxH || tallness() !== boxV) size(); else { measure(); aim(); } wake(); }
  if ('ResizeObserver' in window) { var watch = new ResizeObserver(fit); watch.observe(document.querySelector('main') || document.body); watch.observe(canvas); }
  addEventListener('load', fit); addEventListener('pageshow', fit);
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
  size();
  function placed() { root.classList.add('placed'); }
  if (document.fonts && document.fonts.load) document.fonts.load('900 40px Sign').then(function () { fit(); placed(); }, placed);   // the words' size decides where the phone goes
  setTimeout(placed, 900);
  // the still picture stays up until the people have arrived; without them there's no hall
  window.PickUpHall.ready = fetch(CROWD, { priority: 'low' }).then(function (r) { if (!r.ok) throw new Error(r.status); return new Response(r.body.pipeThrough(new DecompressionStream('gzip'))).arrayBuffer(); }).then(function (raw) {
    return prepared().then(function () { for (var k in P) check(P[k]); return next(); }).then(function () { people(raw); gather(); return next(); }).then(function () { return settle(90); });
  }).then(function () { return handheld ? tryOut() : 0; }).then(function () { open = true; cur = null; wake(); }).catch(function (e) { console.warn('hall:', e.message); root.classList.add('no-hall'); });
  function prepared(since) {                       // asking for a drawing program before the graphics chip has finished preparing it would freeze the page until it has
    var x = gl.getExtension('KHR_parallel_shader_compile'), now = performance.now(); since = since || now;
    for (var k in P) if (x && now - since < 8000 && !gl.getProgramParameter(P[k].p, x.COMPLETION_STATUS_KHR)) return new Promise(function (go) { setTimeout(go, 30); }).then(function () { return prepared(since); });
    return Promise.resolve();
  }
  function next() { return new Promise(function (go) { setTimeout(go, 16); }); }
  function settle(n) { for (var i = 0; i < 15; i++) walk(.08, HALF[0]); return n > 15 ? next().then(function () { return settle(n - 15); }) : 0; }   // let them walk a little before anyone sees them, in short turns so the page stays quick
  /* Phones draw the hall a few times behind the first picture and time it, so each one opens at a detail it can keep up with. */
  function tryOut() {
    var dot = new Uint8Array(4), goes = 0, best = 1e9;
    if (memory <= 4) { level = 2; size(); }
    return (function go() {
      return next().then(function () {
        var t = performance.now(), n = last = t - 16; trial = true; drawing = false; try { frame(n + 16); } finally { trial = false; }
        if (!drawing) { level = Math.max(level, 2); size(); return; }            // the hall isn't on the screen, so there's nothing to time yet
        gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, dot); t = performance.now() - t;
        if (++goes > 1) best = Math.min(best, t); tired = best > 6;                                // the first one is always slow
        if (goes < 3 && !(goes > 1 && best > 90)) return go();
        window.PickUpHall.pace = [level, Math.round(best)];
        if (best > 60 || (level > 2 && best > 28)) return rest();
        if (best > 13 && level < 3) { level = best > 24 ? 3 : level + 1; goes = 0; best = 1e9; size(); return go(); }
      });
    })();
  }
  // for the pictures on other pages: one still, any name and colour (see _tools/draw-signs.js)
  window.PickUpHall.still = function (o) {
    pose = { text: o.text, colour: o.colour, scene: Object.assign({}, S.hero, o.scene) }; cur = null; time = 0;
    for (var i = 0; i < 60; i++) walk(.08, HALF[0]);
    cancelAnimationFrame(raf); last = performance.now(); frame(last + 16); cancelAnimationFrame(raf); raf = 1;
  };
  // for screenshots: step the clock by hand
  window.PickUpHall.step = function (n, dt) { paused = false; for (var i = 0; i < n; i++) { cancelAnimationFrame(raf); last = 0; frame(dt * 1000); last = 0; } cancelAnimationFrame(raf); raf = 1; };
})();
