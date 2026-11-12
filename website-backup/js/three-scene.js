import * as THREE from 'three';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import gsap from 'gsap';
import { ScrollTrigger } from 'gsap/ScrollTrigger';
import { buildDiorama } from './warehouse-builder.js';

gsap.registerPlugin(ScrollTrigger);

// Fix ScrollTrigger recalculation on tab switch / alt-tab
document.addEventListener('visibilitychange', () => {
  if (!document.hidden) {
    setTimeout(() => ScrollTrigger.refresh(), 200);
  }
});
window.addEventListener('focus', () => {
  setTimeout(() => ScrollTrigger.refresh(), 200);
});

export function initThreeScene() {
  const canvas = document.getElementById('webgl-canvas');
  if (!canvas) return;

  // ── Scene ──
  const scene = new THREE.Scene();
  const sceneGroup = new THREE.Group();
  scene.add(sceneGroup);

  scene.background = new THREE.Color(0x101216);
  // Deep dark fog to match diorama
  scene.fog = new THREE.FogExp2(0x101216, 0.003);

  // ── Camera ──
  const sizes = { width: window.innerWidth, height: window.innerHeight };
  // Narrow FOV for isometric feel
  const camera = new THREE.PerspectiveCamera(25, sizes.width / sizes.height, 0.1, 1000);
  scene.add(camera);

  // ── Renderer ──
  const renderer = new THREE.WebGLRenderer({
    canvas,
    alpha: true,
    antialias: true,
    powerPreference: 'high-performance'
  });
  renderer.setSize(sizes.width, sizes.height);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;
  renderer.toneMapping = THREE.ACESFilmicToneMapping;
  renderer.toneMappingExposure = 1.1;
  renderer.outputColorSpace = THREE.SRGBColorSpace;

  // ── Lighting (Studio Setup from Diorama) ──
  const ambientLight = new THREE.AmbientLight(0xffffff, 0.4);
  sceneGroup.add(ambientLight);

  const hemiLight = new THREE.HemisphereLight(0xffffff, 0x444455, 0.8);
  hemiLight.position.set(0, 20, 0);
  sceneGroup.add(hemiLight);

  const dirLight = new THREE.DirectionalLight(0xffeedd, 3.0);
  dirLight.position.set(20, 30, 20);
  dirLight.castShadow = true;
  dirLight.shadow.mapSize.width = 4096;
  dirLight.shadow.mapSize.height = 4096;
  dirLight.shadow.camera.near = 0.5;
  dirLight.shadow.camera.far = 100;
  dirLight.shadow.camera.left = -30;
  dirLight.shadow.camera.right = 30;
  dirLight.shadow.camera.top = 30;
  dirLight.shadow.camera.bottom = -30;
  dirLight.shadow.bias = -0.0001;
  dirLight.shadow.normalBias = 0.02;
  sceneGroup.add(dirLight);

  const fillLight = new THREE.DirectionalLight(0xaaccff, 1.2);
  fillLight.position.set(-20, 20, -20);
  sceneGroup.add(fillLight);

  // ── Build Diorama ──
  // Shift the entire sceneGroup down and back so it fits well in the viewport
  sceneGroup.position.set(0, -5, -10);

  // Create a group for everything that should vanish later
  const vanishGroup = new THREE.Group();
  sceneGroup.add(vanishGroup);

  const diorama = buildDiorama(vanishGroup, renderer);

  // ── Model Loading ──
  const loader = new GLTFLoader();
  let mainContainer = null;
  const backgroundContainers = [];
  const dragGroup = new THREE.Group();

  loader.load('/models/industrial-container.glb', (gltf) => {
    const model = gltf.scene;

    // Premium materials
    model.traverse((child) => {
      if (child.isMesh) {
        child.castShadow = true;
        child.receiveShadow = true;
        if (child.material) {
          child.material.metalness = 0.5;
          child.material.roughness = 0.4;
        }
      }
    });

    // Scale to fit realistically within the diorama (which has boxes ~1 unit tall)
    const box = new THREE.Box3().setFromObject(model);
    const size = box.getSize(new THREE.Vector3());
    const maxDim = Math.max(size.x, size.y, size.z);
    const s = 1.2 / maxDim; // Container is about 1.2m tall
    model.scale.set(s, s, s);

    // Re-center
    const boxAfter = new THREE.Box3().setFromObject(model);
    const center = boxAfter.getCenter(new THREE.Vector3());
    model.position.sub(center);

    dragGroup.add(model);

    // Create a wrapper for the main container so we can position it easily
    mainContainer = new THREE.Group();
    mainContainer.add(dragGroup);
    
    // Position it in the staging area of the diorama.
    // Base Y is 1.2 to account for the local centering of the 1.2m tall model.
    mainContainer.position.set(-2, 1.2, 7);
    mainContainer.rotation.set(0, 0.3, 0);
    sceneGroup.add(mainContainer);

    // Place other containers in the staging area around the main one
    const bgPositions = [
      { x: -2, z: 8.2, ry: 0 },
      { x: -3.5, z: 7.5, ry: 0.5 },
      { x: 4, z: 6, ry: -0.2 },
      { x: 5, z: 7, ry: 0.1 },
      { x: 5.5, z: 5.5, ry: -0.5 }
    ];

    bgPositions.forEach(({ x, z, ry }) => {
      const clone = new THREE.Group();
      const mClone = model.clone();
      clone.add(mClone);
      clone.position.set(x, 0.6, z);
      clone.rotation.set(0, ry, 0);
      // Add background containers to vanishGroup
      vanishGroup.add(clone);
      backgroundContainers.push(clone);
    });

    setupScrollAnimations();

    // Hide preloader
    gsap.to('#preloader', {
      opacity: 0,
      duration: 0.8,
      ease: 'power2.out',
      delay: 0.3,
      onComplete: () => {
        const pl = document.getElementById('preloader');
        if (pl) pl.style.display = 'none';
        document.body.style.overflow = '';
        window.dispatchEvent(new Event('modelLoaded'));
      }
    });
  });

  // ── Scroll Animations ──
  // Start pulled back, looking at the whole warehouse
  const baseCamPos = { x: 55, y: 40, z: 55 };
  
  // Camera focus offsets to easily frame the product on different sides of the screen
  const cameraFocus = { panX: 0, panY: 0 };

  function setupScrollAnimations() {
    if (!mainContainer) return;

    // ─── SCROLL 1: WIDE TO PRODUCT FOCUS ───
    // Pin the hero section to create 1000px of scroll space for the zoom-in effect
    ScrollTrigger.create({
      trigger: '.section-hero',
      start: 'top top',
      end: '+=1000',
      pin: true,
      pinSpacing: true
    });

    const tl1 = gsap.timeline({
      scrollTrigger: {
        trigger: '.section-hero',
        start: 'top top',
        end: '+=1000',
        scrub: 1.5
      }
    });

    // Slow cinematic pan of the warehouse (keeps the view zoomed out)
    tl1.fromTo(baseCamPos, 
      { x: 55, y: 40, z: 55 },
      { x: 45, y: 35, z: 45, ease: 'none' }, 
    0);
    
    // Rotate the product slightly as we pan
    tl1.fromTo(mainContainer.rotation, 
      { x: 0, y: 0.3, z: 0 },
      { x: 0, y: -0.5, z: 0, ease: 'power2.inOut' }, 
    0);

    // Gradually shift the camera focus to the target offset. 
    // Because the camera is far away, this won't visibly push the box off-screen,
    // but it prepares the camera for a perfectly straight dolly-in later!
    tl1.fromTo(cameraFocus, 
      { panX: 0, panY: 0 },
      { panX: -1.5, panY: -0.6, ease: 'power2.inOut' }, 
    0);


    // ─── SCROLL 2: BRAND STATEMENT → SOLUTIONS (MASTER TIMELINE) ───
    // We use a SINGLE master timeline for this entire section to ensure 
    // smooth scrubbing forward and backward without overlapping bugs.
    const tlMaster = gsap.timeline({
      scrollTrigger: {
        trigger: '.section-solutions',
        start: 'top bottom', // Start exactly when section enters
        end: () => "+=" + (window.innerHeight + 3500), // Entry (100vh) + Pin Duration (3500px)
        scrub: 1.5,
        invalidateOnRefresh: true,
        onEnter: () => {
          gsap.to('#main-header', { opacity: 1, y: 0, duration: 0.8, ease: 'power2.out', pointerEvents: 'auto' });
          canvas.classList.add('interactive');
        },
        onLeaveBack: () => {
          gsap.to('#main-header', { opacity: 0, y: -100, duration: 0.4, ease: 'power2.in', pointerEvents: 'none' });
          canvas.classList.remove('interactive');
        }
      }
    });

    // -- THE GRAND TRANSITION (Duration: 1.0, Starts at 0) --
    // A single, beautifully smooth cinematic fly-in.
    // By setting duration to 1.0, we ensure this transition completely finishes EXACTLY as the 
    // 100vh section reaches the top of the screen and pins.
    
    // 1. Warehouse drops smoothly out of frame (no weird shrinking)
    tlMaster.to(vanishGroup.position, { y: -80, ease: 'power2.inOut', duration: 1.0 }, 0);
    tlMaster.to(scene.background, { r: 1, g: 1, b: 1, ease: 'power2.inOut', duration: 1.0 }, 0);
    tlMaster.to(scene.fog.color, { r: 1, g: 1, b: 1, ease: 'power2.inOut', duration: 1.0 }, 0);

    // 2. Camera dollies straight in.
    tlMaster.fromTo(baseCamPos, 
      { x: 45, y: 35, z: 45, immediateRender: false },
      { x: -6, y: -2.4, z: 4.5, ease: 'power2.inOut', duration: 1.0, overwrite: 'auto' }, 
    0);
    tlMaster.fromTo(mainContainer.rotation, 
      { x: 0, y: -0.5, z: 0, immediateRender: false },
      { y: Math.PI * 0.8, ease: 'power2.inOut', duration: 1.0, overwrite: 'auto' }, 
    0);

    // -- IDLE / FREE SCROLL (Duration: 4.0 -> stretches timeline to match total scroll distance) --
    // This allows the user to scroll for a long time while the box just sits beautifully on screen.
    tlMaster.to(mainContainer.rotation, { y: Math.PI * 0.8, duration: 4.0 }, 1.0);

    // ─── PIN SOLUTIONS SECTION ───
    // Let the user scroll in place to admire the 3D product perfectly framed next to the copy
    ScrollTrigger.create({
      trigger: '.section-solutions',
      start: 'top top', // Pin when the 100vh section hits the top of the screen
      end: '+=3500', // Massive pin duration (approx 22-30 scrolls)
      pin: true,
      pinSpacing: true
    });

    // ─── SCROLL 3: SOLUTIONS → STATS ───
    const tl3 = gsap.timeline({
      scrollTrigger: {
        trigger: '.section-stats',
        start: 'top bottom',
        end: 'top center',
        scrub: 1.5
      }
    });

    // Gently rotate the product to show a different angle, but KEEP IT HUGE!
    // We intentionally do NOT change baseCamPos here so it stays zoomed in.
    tl3.to(mainContainer.rotation, { 
      y: Math.PI * 1.2, 
      ease: 'power2.inOut',
      immediateRender: false
    }, 0);
  }

  // ── Drag to Rotate Product ──
  let isDragging = false;
  let previousMousePosition = { x: 0, y: 0 };
  let targetDragRotation = { x: 0, y: 0 };

  // Use mousedown on the entire document, then check if it's over the 3D area
  document.addEventListener('mousedown', (e) => {
    // Only start drag if not clicking on a button, link, or other interactive HTML
    const tag = e.target.tagName.toLowerCase();
    if (tag === 'a' || tag === 'button' || tag === 'input' || tag === 'select' || tag === 'textarea') return;
    if (e.target.closest('.header') || e.target.closest('nav')) return;
    
    isDragging = true;
    previousMousePosition = { x: e.clientX, y: e.clientY };
    canvas.classList.add('dragging');
  });

  document.addEventListener('mouseup', () => {
    isDragging = false;
    canvas.classList.remove('dragging');
  });

  document.addEventListener('mousemove', (e) => {
    if (isDragging && dragGroup) {
      const deltaMove = {
        x: e.clientX - previousMousePosition.x,
        y: e.clientY - previousMousePosition.y
      };

      // Adjust rotation speed
      targetDragRotation.y += deltaMove.x * 0.005;
      targetDragRotation.x += deltaMove.y * 0.005;

      // Clamp X rotation to prevent flipping upside down
      targetDragRotation.x = Math.max(-Math.PI/4, Math.min(Math.PI/4, targetDragRotation.x));

      previousMousePosition = { x: e.clientX, y: e.clientY };
    }
  });

  // ── Render Loop ──
  const clock = new THREE.Clock();

  const tick = () => {
    const dt = clock.getDelta();
    const elapsed = clock.getElapsedTime();

    // No mouse parallax for camera; it stays completely still unless scrolling
    camera.position.x = baseCamPos.x;
    camera.position.y = baseCamPos.y;
    camera.position.z = baseCamPos.z;

    // Apply manual drag rotation smoothly
    if (dragGroup) {
      dragGroup.rotation.y += (targetDragRotation.y - dragGroup.rotation.y) * 0.1;
      dragGroup.rotation.x += (targetDragRotation.x - dragGroup.rotation.x) * 0.1;
    }

    // Always look at the main container's WORLD position
    // Container base is at (-2, 0.6, 7) inside sceneGroup which is at (0, -5, -10)
    // World base is (-2, -4.4, -3). Center of product is roughly Y = -3.8.
    // By looking at Y = -3.4, the camera points slightly above the product, 
    // which pushes the product lower on the screen to avoid the header.
    const targetX = -2 + cameraFocus.panX + (baseCamPos.x * 0.02); // apply pan + subtle movement
    const targetY = -3.4 + cameraFocus.panY; 
    const targetZ = -3; 
    camera.lookAt(targetX, targetY, targetZ);

    // Subtle idle float on main container
    if (mainContainer) {
      mainContainer.children[0].position.y = Math.sin(elapsed * 1.5) * 0.05;
    }

    renderer.render(scene, camera);
    requestAnimationFrame(tick);
  };

  tick();

  // ── Resize ──
  window.addEventListener('resize', () => {
    sizes.width = window.innerWidth;
    sizes.height = window.innerHeight;
    camera.aspect = sizes.width / sizes.height;
    camera.updateProjectionMatrix();
    renderer.setSize(sizes.width, sizes.height);
    renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    ScrollTrigger.refresh();
  });
}
