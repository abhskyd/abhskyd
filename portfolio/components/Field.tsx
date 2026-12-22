import { Canvas, useFrame } from "@react-three/fiber";
import { AdditiveBlending, Group, ShaderMaterial } from "three";
import { useMemo, useRef } from "react";

function Disk() {
  const root = useRef<Group>(null),
    material = useRef<ShaderMaterial>(null);
  const particles = useMemo(() => {
    let seed = 1823;
    const rand = () => (seed = (seed * 16807) % 2147483647) / 2147483647;
    const buffer = new Float32Array(4600 * 3);
    for (let i = 0; i < buffer.length; i += 3) {
      const a = rand() * Math.PI * 2,
        r = 1.25 + rand() ** 1.5 * 1.86;
      buffer.set([Math.sin(a) * r, (rand() - 0.5) * 0.13, Math.cos(a) * r], i);
    }
    return buffer;
  }, []);
  useFrame(({ clock, pointer }, dt) => {
    if (!root.current || !material.current) return;
    root.current.rotation.x +=
      (-0.22 + pointer.y * 0.27 - root.current.rotation.x) *
      Math.min(1, dt * 4);
    root.current.rotation.z +=
      (0.37 + pointer.x * 0.17 - root.current.rotation.z) * Math.min(1, dt * 4);
    material.current.uniforms.time.value = clock.elapsedTime;
  });
  return (
    <group ref={root} rotation={[-0.22, 0, 0.37]}>
      <points>
        <bufferGeometry>
          <bufferAttribute attach="attributes-position" args={[particles, 3]} />
        </bufferGeometry>
        <shaderMaterial
          ref={material}
          transparent
          depthWrite={false}
          blending={AdditiveBlending}
          uniforms={{ time: { value: 0 } }}
          vertexShader={`uniform float time;
 varying float light;
 void main(){
 float r=length(position.xz);
 float a=time*.54/pow(r,1.5);
 vec3 p=position;
 p.xz=mat2(cos(a),sin(a),-sin(a),cos(a))*p.xz;
 light=(.52+.46*sin(position.x*75.+time))*(1.-smoothstep(1.5,3.11,r));
 if(p.z<0. && abs(p.x)<1.)light=0.;
 gl_Position=projectionMatrix*modelViewMatrix*vec4(p,1.);
 gl_PointSize=1.+light*1.8;
 }`}
          fragmentShader={`varying float light;void main(){
 gl_FragColor=vec4(.35,.88,1.,light*(1.-smoothstep(.1,.5,length(gl_PointCoord-.5))));
 }`}
        />
      </points>
    </group>
  );
}

export default function Field() {
  return (
    <Canvas
      orthographic
      camera={{ position: [0, 0, 6], zoom: 100 }}
      dpr={[1, 1.5]}
      gl={{ alpha: true, antialias: false }}
      fallback={null}
    >
      <ScaledDisk />
    </Canvas>
  );
}

function ScaledDisk() {
  const ref = useRef<Group>(null);
  useFrame(({ size }) => {
    ref.current?.scale.setScalar(size.width / 680);
  });
  return (
    <group ref={ref}>
      <Disk />
    </group>
  );
}
