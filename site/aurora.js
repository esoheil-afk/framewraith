// The northern lights on the download page. The picture is split in two: the sky moves in here,
// and the moon and the mountains stay still in front of it. Without this script, or with
// "reduce motion" on, the whole picture is simply there.
const north = document.querySelector("canvas.north");
const gl = north && !matchMedia("(prefers-reduced-motion: reduce)").matches &&
    north.getContext("webgl", { alpha: false, antialias: false, powerPreference: "low-power" });
if (gl) {
    const corner = "attribute vec2 a;varying vec2 v;void main(){v=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}";
    const light = `precision highp float;
varying vec2 v;uniform sampler2D sky;uniform vec4 fit;uniform float t;
float h(vec2 p){p=fract(p*vec2(123.34,345.45));p+=dot(p,p+34.345);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
  return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float m(vec2 p){return n(p)*.57+n(p*2.1+7.)*.29+n(p*4.3+3.)*.14;}
void main(){
  vec2 u=v*fit.xy+fit.zw;
  float up=1.-smoothstep(.3,.56,u.y);
  // The painted lights sway
  vec2 d=vec2(.026*sin(u.y*8.+t*.62+3.*n(u*3.+t*.09))+.012*sin(u.y*19.-t*1.05),.03*(n(vec2(u.x*4.-t*.24,t*.13))-.5));
  vec3 c=texture2D(sky,u+d*(.25+.75*up)).rgb;
  // and brighter waves run through them
  float wave=smoothstep(.28,.74,m(vec2(u.x*4.2-t*.36,u.y*1.4+t*.06)));
  float ray=.8+.4*n(vec2(u.x*70.-t*1.3+9.*n(u*4.),u.y*2.));
  float g=smoothstep(.1,.5,c.g);
  c=mix(c,c*(.42+1.15*wave)*ray,g);
  // Three more curtains drift across the whole sky
  for(int i=0;i<3;i++){float k=float(i);
    float y=.17+.1*k+.07*sin(u.x*(4.+k)-t*(.3+.06*k)+k*2.)+.09*(n(vec2(u.x*3.-t*.22,k*9.))-.5);
    float e=u.y-y;
    float s=e<0.?exp(e*(9.-k)):exp(-e*48.);
    float on=smoothstep(.42,.78,n(vec2(u.x*2.3-t*.17+k*11.,k*3.+t*.03)));
    float r=.35+.9*m(vec2(u.x*34.-t*.75+k*5.,e*2.));
    c+=mix(vec3(.05,.95,.48),vec3(.12,.42,.72),clamp(-e*4.,0.,1.))*s*on*r*(.5-.08*k);
  }
  // The glow around the moon
  float moon=length((u-vec2(.7687,.3298))*vec2(1.7778,1.));
  c+=vec3(.2,.38,.44)*exp(-max(moon-.026,0.)*24.);
  gl_FragColor=vec4(c+(h(v*917.+t)-.5)/160.,1.);
}`;
    const part = (kind, text) => { const s = gl.createShader(kind); gl.shaderSource(s, text); gl.compileShader(s); gl.attachShader(program, s); };
    const program = gl.createProgram();
    part(gl.VERTEX_SHADER, corner);
    part(gl.FRAGMENT_SHADER, light);
    gl.bindAttribLocation(program, 0, "a");
    gl.linkProgram(program);
    if (gl.getProgramParameter(program, gl.LINK_STATUS)) {
        gl.useProgram(program);
        gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
        gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
        gl.enableVertexAttribArray(0);
        gl.vertexAttribPointer(gl.getAttribLocation(program, "a"), 2, gl.FLOAT, false, 0, 0);
        const fit = gl.getUniformLocation(program, "fit"), time = gl.getUniformLocation(program, "t");
        // The same place as the mountains, which CSS puts with "cover" at --x and --y
        const size = () => {
            const w = north.clientWidth, high = north.clientHeight, css = getComputedStyle(north);
            const small = Math.min(1, 900 / w);
            north.width = Math.max(1, w * small); north.height = Math.max(1, high * small);
            gl.viewport(0, 0, north.width, north.height);
            const cover = Math.max(w / 16, high / 9), a = w / (cover * 16), b = high / (cover * 9);
            gl.uniform4f(fit, a, b, (1 - a) * parseFloat(css.getPropertyValue("--x")) / 100, (1 - b) * parseFloat(css.getPropertyValue("--y")) / 100);
        };
        const picture = new Image();
        picture.onload = () => {
            gl.bindTexture(gl.TEXTURE_2D, gl.createTexture());
            gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, picture);
            for (const side of [gl.TEXTURE_WRAP_S, gl.TEXTURE_WRAP_T]) gl.texParameteri(gl.TEXTURE_2D, side, gl.CLAMP_TO_EDGE);
            gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
            size();
            addEventListener("resize", size);
            let seen = true, last = 0, going = 0;
            const draw = now => {
                going = seen ? requestAnimationFrame(draw) : 0;
                if (now - last < 30 || document.documentElement.classList.contains("still")) return;     // about 30 pictures a second is plenty
                last = now;
                gl.uniform1f(time, 20 + now / 1000 % 3600);
                gl.drawArrays(gl.TRIANGLES, 0, 3);
                north.classList.add("on");
            };
            // It rests when it's scrolled out of sight
            new IntersectionObserver(all => { seen = all[0].isIntersecting; if (seen && !going) going = requestAnimationFrame(draw); }).observe(north);
            going = requestAnimationFrame(draw);
        };
        picture.src = "/img/aurora-sky.webp";
    }
}
