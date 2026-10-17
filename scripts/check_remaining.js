const fs = require('fs');
const path = require('path');

const list = JSON.parse(fs.readFileSync(path.join(__dirname, 'audit_list.json'), 'utf8'));

// Clearly Electronics:
// - Devices with battery, motors, USB, electronics, heating elements, microcurrent, sensors, audio, light bulbs/LEDs, etc.
// Clearly Cosmetics:
// - Serums, makeup, creams, oils, supplements, vitamins
// Clearly Pets:
// - Pet toys, bowls, licking pads, pet beds, dog harnesses, pet backpacks

// Let's filter out products that are NOT clearly Electronics, Cosmetics, or Pets:
const nutritionHandles = [
  'cc-color-correcting-tinted-serum-hydrating-light-coverage-skin-tone-evener-cc-cream',
  'step-by-step-brightening-skin-moisturizing-liquid-foundation',
  'retinol-seruretinol-serumm',
  'vitamin',
  'advanced-joint-support-formula',
  'best-natures-cosmetics-organic-soursop-oil',
  'sunscreen-moisturizing-cream',
  'westmore-beauty-body-coverage'
];

const petHandles = [
  'pet-chew-toy-with-food-dispenser',
  'sollora-silicone-pet-licking-slow-feeder-pad',
  'sollora-pet-dog-rear-leg-injury-recovery-support-harness',
  'sollora-three-layer-slow-feeding-pet-bowl',
  'sollora-pet-spray-massage-comb-cat-steam-comb-hair-comb',
  'sollora-hair-washing-brush-and-shampoo-comb', // Neakasa P1 Pro Pet Grooming Clipper
  'pet-carrier-backpack-for-small-dogps',
  'vostara-round-fluffy-plush-pet-bed'
];

const electronicsHandles = [
  'sollora-vitality™-magicpro-2-0',
  'sollora-portable-usb-rechargeable-bladeless-mini-fan',
  'smart-ring',
  'sollora-retro-digital-camera-with-hd-filters',
  'sollora-electric-water-gun-with-light-effect-1',
  'sollora-portable-bluetooth-karaoke-speaker-with-microphone',
  'sollora-ems-foot-massage-pad-with-pulse-technology',
  'sollora-posture-corrector',
  'sollora-hand-massager-with-heating-and-air-wave-technology',
  'sollora-mini-usb-rechargeable-portable-juicer-cup',
  'sollora-led-desk-lamp',
  'sollora-hair-washing-brush-and-shampoo-comb', // clipper
  'sollora-animal-shape-rechargeable-night-light',
  'sollorarotating-starry-sky-projection-night-light',
  'sollora-electric-heating-ankle-protector-with-vibration-massage-and-graphene-technology',
  'sollora-led-nail-lamp-with-red-light-technology',
  'sollora-multifunctional-wireless-electric-cleaning-brush-with-voice-prompt',
  'vostora-cinema-immersion-tv-backlight',
  'therawrap™',
  'usb-star-projection-lamp',
  'remote-control-color-changing-jellyfish-usb-night-light',
  'cordless-turbo-jet-leaf-blower',
  'haisstronica-340pcs-solder',
  'electric-toothbrush',
  'universal-4-in-1-wireless-fast-charger',
  'fat-burning-machine',
  'solar-powered-outdoor-garden-hanging-light',
  'truhear™-invisible-behind-the-ears-hearing-aids',
  'grabora-eye-red-light-therapy-glasses',
  'handheld-electric-garden-tiller-and-weeder',
  'vostora-adjustable-heating-massage-neck-pillow-with-memory-foam',
  'vostara-wireless-hair-straightening-comb-with-negative-ion-technology-1',
  'vostara-professional-hair-dryer-with-negative-ion-technology-1'
];

const remaining = list.filter(p => 
  !nutritionHandles.includes(p.handle) && 
  !petHandles.includes(p.handle) && 
  !electronicsHandles.includes(p.handle)
);

console.log('Remaining products count:', remaining.length);
remaining.forEach(p => {
  console.log(`[#${p.num}] ${p.title} (${p.handle})`);
  console.log(`  Current collections: ${p.currentCollections.join(', ') || 'NONE'}`);
  console.log(`  Desc: ${p.desc.slice(0, 100)}...`);
});
