/* ═══════════════════════════════════════════════════════════════════════
   ECONOVUS — High-Realism 3D Deconstructed Boxes (Exeron-Style Modular Reveal)
   - Zero card background! Renders directly on `#f8f9f5` with a realistic
     soft studio floor shadow and glowing Exeron-style modular engineering
     pedestal ring when hovered.
   - Procedural high-res corrugated kraft, wood grain, brushed aluminum, and
     closed-cell PE foam bump/diffuse textures generated on the fly so every
     3D box has rich, realistic industrial material depth.
   - Smooth 3D modular deconstruction on hover with glowing CAD dimension
     guide lines connecting the floating layers (inspired by Exeron's
     modular X-BESS 3D hardware reveal in `20261123-1256-37.7621742.mp4`).
   ═══════════════════════════════════════════════════════════════════════ */

import * as THREE from 'three';
import gsap from 'gsap';

// ── Procedural Industrial Textures (Corrugated Kraft, Wood Grain, Brushed Metal) ──
function createCorrugatedKraftTexture(baseHex = '#c59e72', ribHex = '#b58d61') {
  const canvas = document.createElement('canvas');
  canvas.width = 256;
  canvas.height = 256;
  const ctx = canvas.getContext('2d');

  ctx.fillStyle = baseHex;
  ctx.fillRect(0, 0, 256, 256);

  // Subtle fiber noise & vertical flute ribs
  for (let x = 0; x < 256; x += 4) {
    ctx.fillStyle = x % 8 === 0 ? ribHex : 'rgba(255,255,255,0.04)';
    ctx.fillRect(x, 0, 2, 256);
  }
  for (let i = 0; i < 1200; i++) {
    ctx.fillStyle = Math.random() > 0.5 ? 'rgba(60,40,20,0.04)' : 'rgba(255,245,230,0.04)';
    ctx.fillRect(Math.random() * 256, Math.random() * 256, 2, 2);
  }

  const tex = new THREE.CanvasTexture(canvas);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.repeat.set(2, 2);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function createBrushedMetalTexture() {
  const canvas = document.createElement('canvas');
  canvas.width = 256;
  canvas.height = 256;
  const ctx = canvas.getContext('2d');

  const grad = ctx.createLinearGradient(0, 0, 256, 256);
  grad.addColorStop(0, '#d8dee6');
  grad.addColorStop(0.5, '#eef2f6');
  grad.addColorStop(1, '#bfc8d4');
  ctx.fillStyle = grad;
  ctx.fillRect(0, 0, 256, 256);

  for (let y = 0; y < 256; y += 2) {
    ctx.fillStyle = y % 4 === 0 ? 'rgba(255,255,255,0.08)' : 'rgba(30,45,60,0.05)';
    ctx.fillRect(0, y, 256, 1);
  }

  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function createEconovusWallTexture(baseHex = '#c7a074') {
  const canvas = document.createElement('canvas');
  canvas.width = 512;
  canvas.height = 256;
  const ctx = canvas.getContext('2d');

  ctx.fillStyle = baseHex;
  ctx.fillRect(0, 0, 512, 256);

  // Subtle kraft fluting
  for (let x = 0; x < 512; x += 6) {
    ctx.fillStyle = 'rgba(80, 52, 24, 0.045)';
    ctx.fillRect(x, 0, 2, 256);
  }

  // Crisp Econovus dark-green stencil wordmark & handling marks (matching reference photo!)
  ctx.fillStyle = '#1b4d20';
  ctx.font = '600 44px "Plus Jakarta Sans", "Inter", sans-serif';
  ctx.fillText('econovus', 48, 148);

  // Small circular emblem dot inside wordmark area
  ctx.beginPath();
  ctx.arc(33, 134, 9, 0, Math.PI * 2);
  ctx.fillStyle = '#a4bb12';
  ctx.fill();

  // UN / ISO Hazard & Handling Diamond Decal on right side of front wall
  ctx.save();
  ctx.translate(425, 132);
  ctx.rotate(Math.PI / 4);
  ctx.fillStyle = '#ffffff';
  ctx.fillRect(-22, -22, 44, 44);
  ctx.strokeStyle = '#1e293b';
  ctx.lineWidth = 2.5;
  ctx.strokeRect(-20, -20, 40, 40);
  ctx.fillStyle = '#1e293b';
  ctx.fillRect(-10, -4, 20, 12);
  ctx.restore();

  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

export function initDeconstructedBoxes() {
  const viewports = Array.from(document.querySelectorAll('.f-box-3d-viewport'));
  if (viewports.length === 0) return;

  const tooltip = document.getElementById('box-part-tooltip');

  const sharedCanvas = document.createElement('canvas');
  sharedCanvas.id = 'solutions-boxes-canvas';
  sharedCanvas.style.cssText = `
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    pointer-events: none;
    z-index: 15;
  `;
  document.body.appendChild(sharedCanvas);

  const renderer = new THREE.WebGLRenderer({
    canvas: sharedCanvas,
    alpha: true,
    antialias: true,
    powerPreference: 'high-performance',
  });
  renderer.setSize(window.innerWidth, window.innerHeight);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.setClearColor(0x000000, 0);
  renderer.setScissorTest(true);
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.22;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  const kraftTex = createCorrugatedKraftTexture('#c8a175', '#b88f62');
  const darkKraftTex = createCorrugatedKraftTexture('#a87e53', '#966d43');
  const metalTex = createBrushedMetalTexture();
  const brandedWallTex = createEconovusWallTexture('#c8a175');

  const raycaster = new THREE.Raycaster();
  const mouseNdc = new THREE.Vector2();

  const boxInstances = viewports.map((vp, idx) => {
    const type = vp.dataset.boxType || 'battery';
    const card = vp.closest('.f-sol-card');
    const mediaContainer = vp.closest('.f-sol-media');

    const scene = new THREE.Scene();
    scene.background = null;

    const camera = new THREE.PerspectiveCamera(31, 1, 0.1, 100);
    camera.position.set(4.15, 3.05, 4.55);
    camera.lookAt(0, -0.04, 0);

    // Three-point realistic studio lighting
    scene.add(new THREE.AmbientLight(0xffffff, 0.9));

    const hemi = new THREE.HemisphereLight(0xffffff, 0xe5dec9, 0.7);
    hemi.position.set(0, 12, 0);
    scene.add(hemi);

    const keyLight = new THREE.DirectionalLight(0xfffdf8, 2.8);
    keyLight.position.set(6, 11, 7);
    keyLight.castShadow = true;
    keyLight.shadow.mapSize.set(1024, 1024);
    keyLight.shadow.bias = -0.0004;
    scene.add(keyLight);

    const rimLight = new THREE.DirectionalLight(0xc3d174, 1.15);
    rimLight.position.set(-6, 5, -6);
    scene.add(rimLight);

    // Soft ground contact shadow plane
    const shadowPlane = new THREE.Mesh(
      new THREE.PlaneGeometry(12, 12),
      new THREE.ShadowMaterial({ opacity: 0.14 })
    );
    shadowPlane.rotation.x = -Math.PI / 2;
    shadowPlane.position.y = -0.86;
    shadowPlane.receiveShadow = true;
    scene.add(shadowPlane);

    // Exeron-style glowing modular engineering ring on the floor (fades in on hover!)
    const ringGeo = new THREE.RingGeometry(1.45, 1.52, 64);
    const ringMat = new THREE.MeshBasicMaterial({
      color: 0xa4bb12,
      side: THREE.DoubleSide,
      transparent: true,
      opacity: 0,
    });
    const floorRing = new THREE.Mesh(ringGeo, ringMat);
    floorRing.rotation.x = -Math.PI / 2;
    floorRing.position.y = -0.84;
    scene.add(floorRing);

    const rig = new THREE.Group();
    rig.rotation.y = -0.52 + (idx % 3) * 0.12;
    scene.add(rig);

    const { parts, guideLines } = buildEngineeredBoxAssembly(type, {
      kraftTex,
      darkKraftTex,
      metalTex,
      brandedWallTex,
    });
    parts.forEach((p) => rig.add(p.mesh));
    rig.add(guideLines);

    if (mediaContainer) {
      mediaContainer.classList.add('has-3d-box');
    }

    const instance = {
      vp,
      card,
      type,
      scene,
      camera,
      rig,
      parts,
      guideLines,
      floorRing,
      isHovered: false,
      targetRotationY: rig.rotation.y,
      targetRotationX: 0,
      hoveredPart: null,
    };

    // Build subtle, realistic precision deconstruction timeline
    const tl = gsap.timeline({ paused: true });

    tl.to(floorRing.material, { opacity: 0.35, duration: 0.65, ease: 'power3.out' }, 0);
    tl.fromTo(
      floorRing.scale,
      { x: 0.92, y: 0.92, z: 0.92 },
      { x: 1.02, y: 1.02, z: 1.02, duration: 0.85, ease: 'power3.out' },
      0
    );
    tl.to(guideLines.material, { opacity: 0.32, duration: 0.65, ease: 'power3.out' }, 0.15);

    parts.forEach((part, pIdx) => {
      tl.to(
        part.mesh.position,
        {
          x: part.basePos.x + part.explodeVec.x * 0.58,
          y: part.basePos.y + part.explodeVec.y * 0.58,
          z: part.basePos.z + part.explodeVec.z * 0.58,
          duration: 0.95,
          ease: 'power3.out',
        },
        pIdx * 0.025
      );
      if (part.explodeRot) {
        tl.to(
          part.mesh.rotation,
          {
            x: part.baseRot.x + part.explodeRot.x * 0.35,
            y: part.baseRot.y + part.explodeRot.y * 0.35,
            z: part.baseRot.z + part.explodeRot.z * 0.35,
            duration: 0.95,
            ease: 'power3.out',
          },
          pIdx * 0.025
        );
      }
    });
    instance.tl = tl;

    const targetEl = card || vp.closest('[data-box-card]') || vp;
    targetEl.addEventListener('mouseenter', () => {
      instance.isHovered = true;
      instance.tl.timeScale(1.0).play();
    });

    targetEl.addEventListener('mouseleave', () => {
      instance.isHovered = false;
      instance.tl.timeScale(1.15).reverse();
      clearHighlight(instance);
      if (tooltip) tooltip.classList.remove('visible');
    });

    targetEl.addEventListener('mousemove', (e) => {
      const rect = vp.getBoundingClientRect();
      if (rect.width <= 0 || rect.height <= 0) return;

      const relX = (e.clientX - rect.left) / rect.width;
      const relY = (e.clientY - rect.top) / rect.height;

      instance.targetRotationY = -0.52 + (relX - 0.5) * 0.55;
      instance.targetRotationX = (relY - 0.5) * 0.22;

      if (instance.isHovered && relX >= 0 && relX <= 1 && relY >= 0 && relY <= 1) {
        mouseNdc.x = relX * 2 - 1;
        mouseNdc.y = -(relY * 2 - 1);
        raycaster.setFromCamera(mouseNdc, instance.camera);

        const meshes = instance.parts.map((p) => p.mesh);
        const hits = raycaster.intersectObjects(meshes, true);

        if (hits.length > 0) {
          let hitObj = hits[0].object;
          while (hitObj.parent && hitObj.parent !== instance.rig) {
            hitObj = hitObj.parent;
          }
          const matchedPart = instance.parts.find((p) => p.mesh === hitObj);
          if (matchedPart) {
            if (instance.hoveredPart !== matchedPart) {
              clearHighlight(instance);
              highlightPart(instance, matchedPart);
            }
            if (tooltip) {
              tooltip.textContent = matchedPart.label;
              tooltip.style.left = `${e.clientX}px`;
              tooltip.style.top = `${e.clientY}px`;
              tooltip.classList.add('visible');
            }
          }
        } else {
          clearHighlight(instance);
          if (tooltip) tooltip.classList.remove('visible');
        }
      }
    });

    return instance;
  });

  function highlightPart(instance, part) {
    instance.hoveredPart = part;
    part.mesh.traverse((c) => {
      if (c.isMesh && c.material && c.material.emissive) {
        c.material.emissive.setHex(0x56891b);
        c.material.emissiveIntensity = 0.22;
      }
    });
  }

  function clearHighlight(instance) {
    if (!instance.hoveredPart) return;
    instance.hoveredPart.mesh.traverse((c) => {
      if (c.isMesh && c.material && c.material.emissive) {
        c.material.emissive.setHex(0x000000);
        c.material.emissiveIntensity = 0;
      }
    });
    instance.hoveredPart = null;
  }

  const clock = new THREE.Clock();

  function renderLoop() {
    const elapsed = clock.getElapsedTime();
    const canvasHeight = window.innerHeight;
    const canvasWidth = window.innerWidth;

    renderer.setScissorTest(false);
    renderer.setClearColor(0x000000, 0);
    renderer.clear();
    renderer.setScissorTest(true);

    boxInstances.forEach((inst, idx) => {
      const rect = inst.vp.getBoundingClientRect();

      if (
        rect.bottom < 0 ||
        rect.top > canvasHeight ||
        rect.right < 0 ||
        rect.left > canvasWidth ||
        rect.width <= 0 ||
        rect.height <= 0
      ) {
        return;
      }

      const width = rect.width;
      const height = rect.height;
      const left = rect.left;
      const bottom = canvasHeight - rect.bottom;

      renderer.setViewport(left, bottom, width, height);
      renderer.setScissor(left, bottom, width, height);

      inst.camera.aspect = width / height;
      inst.camera.updateProjectionMatrix();

      if (!inst.isHovered) {
        inst.targetRotationY += 0.0012;
        inst.targetRotationX = Math.sin(elapsed * 0.8 + idx) * 0.015;
      }

      inst.rig.rotation.y += (inst.targetRotationY - inst.rig.rotation.y) * 0.06;
      inst.rig.rotation.x += (inst.targetRotationX - inst.rig.rotation.x) * 0.06;
      inst.rig.position.y = Math.sin(elapsed * 1.1 + idx * 0.8) * 0.012;

      renderer.render(inst.scene, inst.camera);
    });

    requestAnimationFrame(renderLoop);
  }

  renderLoop();

  window.addEventListener('resize', () => {
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  });
}

// ═══════ REALISTIC MULTI-LAYER ENGINEERED PACKAGING ASSEMBLIES ═══════
function buildEngineeredBoxAssembly(type, textures) {
  const parts = [];
  const { kraftTex, darkKraftTex, metalTex, brandedWallTex } = textures;

  const kraftMat = new THREE.MeshStandardMaterial({
    map: kraftTex,
    roughness: 0.62,
    metalness: 0.06,
  });
  const brandedWallMat = new THREE.MeshStandardMaterial({
    map: brandedWallTex,
    roughness: 0.58,
    metalness: 0.06,
  });
  const darkKraftMat = new THREE.MeshStandardMaterial({
    map: darkKraftTex,
    roughness: 0.68,
    metalness: 0.06,
  });
  const woodPalletMat = new THREE.MeshStandardMaterial({
    map: darkKraftTex,
    color: 0xc2986b,
    roughness: 0.72,
    metalness: 0.04,
  });
  const foamWhiteMat = new THREE.MeshStandardMaterial({
    color: 0xf6f5f0,
    roughness: 0.32,
    metalness: 0.02,
  });
  const greenFoamMat = new THREE.MeshStandardMaterial({
    color: 0x3b6e38,
    roughness: 0.42,
    metalness: 0.05,
  });
  const metalPayloadMat = new THREE.MeshStandardMaterial({
    map: metalTex,
    roughness: 0.22,
    metalness: 0.82,
  });
  const darkMetalMat = new THREE.MeshStandardMaterial({
    color: 0x2c3646,
    roughness: 0.3,
    metalness: 0.78,
  });
  const returnableGreenMat = new THREE.MeshStandardMaterial({
    color: 0x235c18,
    roughness: 0.35,
    metalness: 0.14,
  });
  const accentLimeMat = new THREE.MeshStandardMaterial({
    color: 0xa4bb12,
    roughness: 0.28,
    metalness: 0.22,
  });

  // Exeron-style vertical CAD alignment guide lines (visible when deconstructed)
  const guidePoints = [
    new THREE.Vector3(-1.05, -0.7, 0.8),
    new THREE.Vector3(-1.05, 1.35, 0.8),
    new THREE.Vector3(1.05, -0.7, 0.8),
    new THREE.Vector3(1.05, 1.35, 0.8),
    new THREE.Vector3(-1.05, -0.7, -0.8),
    new THREE.Vector3(-1.05, 1.35, -0.8),
    new THREE.Vector3(1.05, -0.7, -0.8),
    new THREE.Vector3(1.05, 1.35, -0.8),
  ];
  const guideGeo = new THREE.BufferGeometry().setFromPoints(guidePoints);
  const guideMat = new THREE.LineBasicMaterial({
    color: 0x56891b,
    transparent: true,
    opacity: 0,
  });
  const guideLines = new THREE.LineSegments(guideGeo, guideMat);

  function addPart(mesh, label, explodeVec, explodeRot = null) {
    mesh.traverse((c) => {
      if (c.isMesh) {
        c.castShadow = true;
        c.receiveShadow = true;
        c.material = c.material.clone();
      }
    });
    parts.push({
      mesh,
      label,
      basePos: mesh.position.clone(),
      baseRot: mesh.rotation.clone(),
      explodeVec: new THREE.Vector3(explodeVec.x, explodeVec.y, explodeVec.z),
      explodeRot: explodeRot ? new THREE.Vector3(explodeRot.x, explodeRot.y, explodeRot.z) : null,
    });
  }

  // 1. REALISTIC SLATTED ISPM-15 WOODEN PALLET
  const palletGroup = new THREE.Group();
  palletGroup.position.set(0, -0.72, 0);
  // 5 top deck slats
  for (let i = -2; i <= 2; i++) {
    const slat = new THREE.Mesh(new THREE.BoxGeometry(2.24, 0.05, 0.28), woodPalletMat);
    slat.position.set(0, 0.08, i * 0.36);
    palletGroup.add(slat);
  }
  // 3 stringer runners with fork blocks
  [-0.96, 0, 0.96].forEach((px) => {
    [-0.7, 0, 0.7].forEach((pz) => {
      const block = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.14, 0.28), darkKraftMat);
      block.position.set(px, -0.01, pz);
      palletGroup.add(block);
    });
    const bottomRunner = new THREE.Mesh(new THREE.BoxGeometry(0.2, 0.04, 1.72), woodPalletMat);
    bottomRunner.position.set(px, -0.1, 0);
    palletGroup.add(bottomRunner);
  });
  addPart(palletGroup, 'ISPM-15 HEAT-TREATED PALLET', { x: 0, y: -0.26, z: 0 });

  // 2. BOTTOM DIE-CUT TRAY
  const bottomTray = new THREE.Mesh(
    new THREE.BoxGeometry(2.18, 0.14, 1.68),
    type === 'returnable' ? returnableGreenMat : darkKraftMat
  );
  bottomTray.position.set(0, -0.55, 0);
  addPart(bottomTray, 'DIE-CUT LOWER COLLAR TRAY', { x: 0, y: -0.12, z: 0 });

  // 3. INTERNAL HONEYCOMB CELLULAR CRADLE (With visible honeycomb grid cells)
  const cradleGroup = new THREE.Group();
  cradleGroup.position.set(0, -0.18, 0);
  const cradleMat = type === 'engineering' || type === 'returnable' ? greenFoamMat : darkKraftMat;
  const cradleOuter = new THREE.Mesh(new THREE.BoxGeometry(1.68, 0.48, 1.22), cradleMat);
  cradleGroup.add(cradleOuter);
  // Internal cross-partitions
  for (let i = -2; i <= 2; i++) {
    const divider = new THREE.Mesh(new THREE.BoxGeometry(0.04, 0.52, 1.18), kraftMat);
    divider.position.set(i * 0.32, 0.02, 0);
    cradleGroup.add(divider);
  }
  addPart(cradleGroup, 'HEXAGONAL HONEYCOMB DUNNAGE CORE', { x: 0, y: 0.06, z: 0 });

  // 4. HIGH-PRECISION INDUSTRIAL PAYLOAD (EV Battery Pack / Powertrain Assembly)
  const payloadGroup = new THREE.Group();
  payloadGroup.position.set(0, 0.22, 0);
  const casing = new THREE.Mesh(new THREE.BoxGeometry(1.42, 0.26, 0.92), metalPayloadMat);
  payloadGroup.add(casing);
  // Finned cooling channels & busbars
  for (let i = -3; i <= 3; i++) {
    const cell = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.3, 0.86), darkMetalMat);
    cell.position.set(i * 0.19, 0.02, 0);
    payloadGroup.add(cell);
  }
  // High-voltage orange/lime terminal connectors & side mounting handles
  const hvConnector = new THREE.Mesh(new THREE.BoxGeometry(0.12, 0.09, 0.12), accentLimeMat);
  hvConnector.position.set(0.58, 0.17, 0.32);
  payloadGroup.add(hvConnector);
  [-0.74, 0.74].forEach((hx) => {
    const bracket = new THREE.Mesh(new THREE.BoxGeometry(0.06, 0.14, 0.48), darkMetalMat);
    bracket.position.set(hx, 0, 0);
    payloadGroup.add(bracket);
  });

  const payloadLabels = {
    battery: 'UN-3480 LITHIUM-ION EV BATTERY PACK',
    export: 'HEAVY POWERTRAIN TRANSMISSION UNIT',
    returnable: 'CLOSED-LOOP AUTOMOTIVE MODULE',
    engineering: 'CAD-VALIDATED INDUSTRIAL PAYLOAD',
    expendable: 'ISPM-15 EXPORT MACHINERY CORE',
    ckd: 'CKD / SKD POWERTRAIN SUB-ASSEMBLY',
    onsite: 'ONSITE ENGINEERED HEAVY CARGO',
  };
  addPart(payloadGroup, payloadLabels[type] || 'PROTECTED PAYLOAD', { x: 0, y: 0.46, z: 0 });

  // 5. FOUR STEPPED PE FOAM CUSHIONING SHIELDS (Matching the double-layer white foam in reference photo!)
  const linerMat = type === 'returnable' ? accentLimeMat : foamWhiteMat;

  const frontLiner = new THREE.Mesh(new THREE.BoxGeometry(1.96, 0.88, 0.11), linerMat);
  frontLiner.position.set(0, -0.02, 0.68);
  addPart(frontLiner, 'FRONT CLOSED-CELL PE FOAM SHIELD', { x: 0, y: 0.08, z: 0.48 });

  const backLiner = new THREE.Mesh(new THREE.BoxGeometry(1.96, 0.88, 0.11), linerMat);
  backLiner.position.set(0, -0.02, -0.68);
  addPart(backLiner, 'REAR CLOSED-CELL PE FOAM SHIELD', { x: 0, y: 0.08, z: -0.48 });

  const leftLiner = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.88, 1.28), linerMat);
  leftLiner.position.set(-1.0, -0.02, 0);
  addPart(leftLiner, 'LEFT SHOCK-ABSORBING FOAM WALL', { x: -0.48, y: 0.08, z: 0 });

  const rightLiner = new THREE.Mesh(new THREE.BoxGeometry(0.11, 0.88, 1.28), linerMat);
  rightLiner.position.set(1.0, -0.02, 0);
  addPart(rightLiner, 'RIGHT SHOCK-ABSORBING FOAM WALL', { x: 0.48, y: 0.08, z: 0 });

  // 6. FOUR OUTER HEAVY-DUTY CORRUGATED / PLYWOOD SLEEVE WALLS (With Econovus Stencil Print)
  const wallBaseMat = type === 'returnable' ? returnableGreenMat : kraftMat;
  const frontMat = type === 'returnable' ? returnableGreenMat : brandedWallMat;

  const frontWall = new THREE.Mesh(new THREE.BoxGeometry(2.16, 0.96, 0.08), frontMat);
  frontWall.position.set(0, -0.02, 0.81);
  addPart(
    frontWall,
    'FRONT BRANDED HEAVY-DUTY WALL',
    { x: 0, y: 0.02, z: 0.92 },
    { x: 0.08, y: 0, z: 0 }
  );

  const backWall = new THREE.Mesh(new THREE.BoxGeometry(2.16, 0.96, 0.08), wallBaseMat);
  backWall.position.set(0, -0.02, -0.81);
  addPart(
    backWall,
    'REAR STRUCTURAL SLEEVE WALL',
    { x: 0, y: 0.02, z: -0.92 },
    { x: -0.08, y: 0, z: 0 }
  );

  const leftWall = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.96, 1.56), frontMat);
  leftWall.position.set(-1.1, -0.02, 0);
  addPart(
    leftWall,
    'LEFT BRANDED SLEEVE PANEL',
    { x: -0.94, y: 0.02, z: 0 },
    { x: 0, y: 0, z: 0.08 }
  );

  const rightWall = new THREE.Mesh(new THREE.BoxGeometry(0.08, 0.96, 1.56), wallBaseMat);
  rightWall.position.set(1.1, -0.02, 0);
  addPart(
    rightWall,
    'RIGHT STRUCTURAL SLEEVE PANEL',
    { x: 0.94, y: 0.02, z: 0 },
    { x: 0, y: 0, z: -0.08 }
  );

  // 7. TOP TELESCOPIC OVERCAP LID (With realistic folded lip flanges)
  const topLidGroup = new THREE.Group();
  topLidGroup.position.set(0, 0.5, 0);
  const topPlate = new THREE.Mesh(new THREE.BoxGeometry(2.24, 0.08, 1.74), wallBaseMat);
  topLidGroup.add(topPlate);
  // Overhanging lip flanges around all 4 edges of the lid
  const frontLip = new THREE.Mesh(new THREE.BoxGeometry(2.24, 0.16, 0.05), wallBaseMat);
  frontLip.position.set(0, -0.06, 0.85);
  topLidGroup.add(frontLip);
  const backLip = new THREE.Mesh(new THREE.BoxGeometry(2.24, 0.16, 0.05), wallBaseMat);
  backLip.position.set(0, -0.06, -0.85);
  topLidGroup.add(backLip);
  const leftLip = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.16, 1.74), wallBaseMat);
  leftLip.position.set(-1.1, -0.06, 0);
  topLidGroup.add(leftLip);
  const rightLip = new THREE.Mesh(new THREE.BoxGeometry(0.05, 0.16, 1.74), wallBaseMat);
  rightLip.position.set(1.1, -0.06, 0);
  topLidGroup.add(rightLip);

  addPart(
    topLidGroup,
    'TELESCOPIC TOP OVERCAP LID',
    { x: 0, y: 0.92, z: 0 },
    { x: -0.05, y: 0.04, z: 0.03 }
  );

  return { parts, guideLines };
}
