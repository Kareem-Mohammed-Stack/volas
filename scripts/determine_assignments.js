const fs = require('fs');
const path = require('path');

const list = JSON.parse(fs.readFileSync(path.join(__dirname, 'full_review_dataset.json'), 'utf8'));

// Collections:
// 'Electronics'
// 'Cosmetics'
// 'Pets'
// 'accessories'
// 'Best sellers'
// 'New Arrivals'
// 'All Products'

// Let's create an explicit dictionary for every product by handle or ID
// specifying:
// - targetCollections: array of collection names
// - collectionsToAdd: array
// - collectionsToRemove: array
// - rationale: string
// - needsClarification: boolean + note

const plan = [
  {
    num: 1,
    title: "Volas | Ultimate CC Color-Correcting Tinted Serum",
    handle: "cc-color-correcting-tinted-serum-hydrating-light-coverage-skin-tone-evener-cc-cream",
    category: "Cosmetics",
    rationale: "Skincare and cosmetic tinted serum infused with essence for skin hydration and coverage.",
    preservePromotional: true
  },
  {
    num: 2,
    title: "Volas Shipping Protection",
    handle: "shipping-protection",
    category: "CLARIFICATION_NEEDED",
    rationale: "Unlisted shipping protection service product. Does not belong in retail merchandise categories (Electronics, Pets, Cosmetics, Accessories). Assigned to 'All Products' (or kept unassigned/unlisted pending merchant preference).",
    needsClarification: true,
    clarificationNote: "This is an unlisted shipping protection add-on ($9.99) rather than a physical consumer good. It should not be displayed in retail categories. Left in 'All Products' / unlisted."
  },
  {
    num: 3,
    title: "Volas Step By Step Brightening & Moisturizing Liquid Foundation",
    handle: "step-by-step-brightening-skin-moisturizing-liquid-foundation",
    category: "Cosmetics",
    rationale: "Cosmetic BB cream / liquid foundation for skin brightening and moisturizing.",
    preservePromotional: true
  },
  {
    num: 4,
    title: "Volas Mattress Topper",
    handle: "bamboo-mattress-topper",
    category: "accessories",
    rationale: "Bamboo memory foam mattress topper / bedding lifestyle accessory.",
    preservePromotional: true
  },
  {
    num: 5,
    title: "Volas Waterproof Non-Slip PVC Shoe Covers",
    handle: "waterproof-non-slip-pvc-shoe-covers",
    category: "accessories",
    rationale: "Waterproof protective shoe covers for outdoor and travel use (footwear accessories).",
    preservePromotional: true
  },
  {
    num: 6,
    title: "Volas Breastfeeding",
    handle: "grabora-breastfeeding",
    category: "accessories",
    rationale: "5-in-1 muslin breastfeeding nursing wrap cover (maternity / baby accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 7,
    title: "Volas Vitality™ MagicPro 2.0",
    handle: "sollora-vitality™-magicpro-2-0",
    category: "Electronics",
    rationale: "Electronic pulse/EMS wearable neck massager with control buttons and contact pads.",
    preservePromotional: true
  },
  {
    num: 8,
    title: "Volas Portable USB Rechargeable Bladeless Mini Fan",
    handle: "sollora-portable-usb-rechargeable-bladeless-mini-fan",
    category: "Electronics",
    rationale: "USB rechargeable bladeless electric cooling fan.",
    preservePromotional: true
  },
  {
    num: 9,
    title: "Volas Pet Chew Toy with Food Dispenser",
    handle: "pet-chew-toy-with-food-dispenser",
    category: "Pets",
    rationale: "Interactive food-dispensing pet chew toy.",
    preservePromotional: true
  },
  {
    num: 10,
    title: "Volas Smart Ring",
    handle: "smart-ring",
    category: ["accessories", "Electronics"],
    rationale: "Smart health-monitoring ring with Bluetooth 5.3 (both wearable jewelry accessory and electronic device).",
    preservePromotional: true
  },
  {
    num: 11,
    title: "Volas Silicone Pet Licking Slow Feeder Pad",
    handle: "sollora-silicone-pet-licking-slow-feeder-pad",
    category: "Pets",
    rationale: "Food-grade silicone slow-feeder lick mat for pets.",
    preservePromotional: true
  },
  {
    num: 12,
    title: "Volas Handmade Woven Crossbody Bag",
    handle: "sollora-handmade-woven-crossbody-bag",
    category: "accessories",
    rationale: "Woven crossbody bag / DIY crochet accessory.",
    preservePromotional: true
  },
  {
    num: 13,
    title: "Volas Synthetic Hair Ponytail with Claw Clip",
    handle: "sollora-synthetic-hair-ponytail-with-claw-clip",
    category: "accessories",
    rationale: "Hair extension ponytail with claw clip (fashion hair accessory).",
    preservePromotional: true
  },
  {
    num: 14,
    title: "Volas Medieval Style Rabbit Family Figurine",
    handle: "sollora-medieval-style-rabbit-family-figurine",
    category: "accessories",
    rationale: "Vintage resin decorative rabbit figurine (home decor / interior accessories).",
    preservePromotional: true
  },
  {
    num: 15,
    title: "Volas Retro Digital Camera with HD Filters",
    handle: "sollora-retro-digital-camera-with-hd-filters",
    category: "Electronics",
    rationale: "4K digital camera with LED fill light and digital filters.",
    preservePromotional: true
  },
  {
    num: 16,
    title: "Volas Electric Water Gun with Light Effect",
    handle: "sollora-electric-water-gun-with-light-effect-1",
    category: "Electronics",
    rationale: "Battery-powered automatic water gun with LED flame light effects. Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 17,
    title: "Volas Portable Bluetooth Karaoke Speaker with Microphone",
    handle: "sollora-portable-bluetooth-karaoke-speaker-with-microphone",
    category: "Electronics",
    rationale: "Bluetooth speaker system with wireless microphone.",
    preservePromotional: true
  },
  {
    num: 18,
    title: "Volas Pet Dog Rear Leg Injury Recovery Support Harness",
    handle: "sollora-pet-dog-rear-leg-injury-recovery-support-harness",
    category: "Pets",
    rationale: "Rear leg mobility recovery support harness for dogs.",
    preservePromotional: true
  },
  {
    num: 19,
    title: "Volas EMS Foot Massage Pad with Pulse Technology",
    handle: "sollora-ems-foot-massage-pad-with-pulse-technology",
    category: "Electronics",
    rationale: "Microcurrent EMS electronic pulse foot massager pad.",
    preservePromotional: true
  },
  {
    num: 20,
    title: "Volas Infant Anti-Fall Head Protection Pillow",
    handle: "sollora-infant-anti-fall-head-protection-pillow",
    category: "accessories",
    rationale: "Wearable backpack head protector cushion for toddlers (baby safety accessory).",
    preservePromotional: true
  },
  {
    num: 21,
    title: "Volas Rainbow Teenie Stress Relief Ball",
    handle: "sollora-rainbow-teenie-stress-relief-ball",
    category: "accessories",
    rationale: "Gel-filled sensory squishy stress relief ball (lifestyle / desk accessory).",
    preservePromotional: true
  },
  {
    num: 22,
    title: "Volas Three-Layer Slow-Feeding Pet Bowl",
    handle: "sollora-three-layer-slow-feeding-pet-bowl",
    category: "Pets",
    rationale: "Three-tier interactive slow-feeding bowl for dogs and cats.",
    preservePromotional: true
  },
  {
    num: 23,
    title: "Volas Posture Corrector",
    handle: "sollora-posture-corrector",
    category: "Electronics",
    rationale: "Intelligent electronic vibration sensor posture corrector.",
    preservePromotional: true
  },
  {
    num: 24,
    title: "Volas Hand Massager with Heating and Air Wave Technology",
    handle: "sollora-hand-massager-with-heating-and-air-wave-technology",
    category: "Electronics",
    rationale: "Electric heated air compression hand massager machine.",
    preservePromotional: true
  },
  {
    num: 25,
    title: "Volas Mini USB Rechargeable Portable Juicer Cup",
    handle: "sollora-mini-usb-rechargeable-portable-juicer-cup",
    category: "Electronics",
    rationale: "USB rechargeable 6-blade portable blender appliance.",
    preservePromotional: true
  },
  {
    num: 26,
    title: "Volas Creative Fish Shaped Scale Scraper",
    handle: "sollora-creative-fish-shaped-scale-scraper",
    category: "accessories",
    rationale: "Kitchen fish descaler tool with container (kitchen accessory). Preserved in New Arrivals and Best sellers.",
    preservePromotional: true
  },
  {
    num: 27,
    title: "Volas Wooden Magnetic Fishing Game for Kids",
    handle: "sollora-wooden-magnetic-fishing-game-for-kids",
    category: "accessories",
    rationale: "Montessori wooden magnetic fishing activity playset (educational toy accessory).",
    preservePromotional: true
  },
  {
    num: 28,
    title: "Volas Inflatable Lumbar Reliever, Adjustable Air Bag Waist Support Plate to Relieve Lumbar Disc and Waist Stretching Artifact Wholesale",
    handle: "sollora-inflatable-lumbar-reliever-adjustable-air-bag-waist-support-plate-to-relieve-lumbar-disc-and-waist-stretching-artifact-wholesale",
    category: "accessories",
    rationale: "Adjustable air-inflated lumbar support traction plate (ergonomic wellness accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 29,
    title: "Volas Luminous Drawing Board for Kids",
    handle: "sollora-luminous-drawing-board-for-kids",
    category: "Electronics",
    rationale: "Illuminated glow-in-the-dark LED acrylic drawing board with lighted base.",
    preservePromotional: true
  },
  {
    num: 30,
    title: "Volas Pet Spray Massage Comb Cat Steam Comb Hair Comb",
    handle: "sollora-pet-spray-massage-comb-cat-steam-comb-hair-comb",
    category: ["Pets", "Electronics"],
    rationale: "USB rechargeable electric pet steam mist comb (both pet grooming and electronic appliance). Preserved in Pets.",
    preservePromotional: true
  },
  {
    num: 31,
    title: "Volas Glass Oil Dispenser Bottle",
    handle: "sollora-glass-oil-dispenser-bottle",
    category: "accessories",
    rationale: "Kitchen glass oil pourer and spray bottle (kitchen accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 32,
    title: "Volas LED Desk Lamp",
    handle: "sollora-led-desk-lamp",
    category: "Electronics",
    rationale: "Floating magnetic 15W wireless charging LED desk lamp.",
    preservePromotional: true
  },
  {
    num: 33,
    title: "Volas Neakasa P1 Pro Pet Grooming Clipper",
    handle: "sollora-hair-washing-brush-and-shampoo-comb",
    category: ["Electronics", "Pets"],
    rationale: "Electric pet grooming vacuum and clipper system (belongs in both Electronics and Pets).",
    preservePromotional: true
  },
  {
    num: 34,
    title: "Volas Animal Shape Rechargeable Night Light",
    handle: "sollora-animal-shape-rechargeable-night-light",
    category: "Electronics",
    rationale: "USB rechargeable LED animal night light. Preserved in New Arrivals.",
    preservePromotional: true
  },
  {
    num: 35,
    title: "Volas \"Rotating Starry Sky Projection Night Light \"",
    handle: "sollorarotating-starry-sky-projection-night-light",
    category: "Electronics",
    rationale: "Motorized rotating star projector LED lamp. Preserved in New Arrivals.",
    preservePromotional: true
  },
  {
    num: 36,
    title: "Volas Electric Heating Ankle Protector with Vibration Massage and Graphene Technology",
    handle: "sollora-electric-heating-ankle-protector-with-vibration-massage-and-graphene-technology",
    category: "Electronics",
    rationale: "Graphene electric heating and vibration massage wrap. Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 37,
    title: "Volas LED Nail Lamp with Red Light Technology",
    handle: "sollora-led-nail-lamp-with-red-light-technology",
    category: "Electronics",
    rationale: "Electric LED gel nail dryer lamp with automatic timer.",
    preservePromotional: true
  },
  {
    num: 38,
    title: "Volas Multifunctional Wireless Electric Cleaning Brush with Voice Prompt",
    handle: "sollora-multifunctional-wireless-electric-cleaning-brush-with-voice-prompt",
    category: "Electronics",
    rationale: "Cordless motorized rotating spin scrubber brush with voice prompts.",
    preservePromotional: true
  },
  {
    num: 39,
    title: "Volas Hair-washing brush and shampoo comb",
    handle: "sollora-hair-washing-brush-and-shampoo-comb-1",
    category: "accessories",
    rationale: "Silicone manual scalp shampoo massage brush (bath & personal care accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 40,
    title: "Volas Cinema Immersion TV Backlight",
    handle: "vostora-cinema-immersion-tv-backlight",
    category: "Electronics",
    rationale: "RGB LED immersion bias lighting system for televisions. Preserved in New Arrivals.",
    preservePromotional: true
  },
  {
    num: 41,
    title: "Volas  Soothing Patting Doll Pillow",
    handle: "vostara-soothing-patting-doll-pillow",
    category: "accessories",
    rationale: "Plush comforting infant sleep patting doll pillow (baby sleep accessory). Preserved in New Arrivals and Best sellers.",
    preservePromotional: true
  },
  {
    num: 42,
    title: "Volas ClearVision™ Glass Oil Film Remove",
    handle: "clearvision™-glass-oil-film-remove",
    category: "accessories",
    rationale: "Glass cleaning paste / oil film remover paste for automotive windshields and glass (auto/home maintenance accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 43,
    title: "Volas  Retinol SeruRetinol Serumm",
    handle: "retinol-seruretinol-serumm",
    category: "Cosmetics",
    rationale: "Anti-aging retinol skincare facial serum. Preserved in New Arrivals.",
    preservePromotional: true
  },
  {
    num: 44,
    title: "Volas Portable Adjustable Telescopic Folding Stool",
    handle: "medieval-style-rabbit-family-figurine",
    category: "accessories",
    rationale: "Collapsible telescopic plastic stool for outdoor travel, camping, and home (travel accessory).",
    preservePromotional: true
  },
  {
    num: 45,
    title: "Volas Piece Maltose Stress Relief Toys Set",
    handle: "piece-maltose-stress-relief-toys-set",
    category: "accessories",
    removeCollections: ["Pets"],
    rationale: "8-piece squishy maltose fidget sensory toys for stress relief (fidget/desk accessory). MISASSIGNED TO PETS! Must remove from Pets and add to Accessories.",
    preservePromotional: true
  },
  {
    num: 46,
    title: "Volas Ankle Balance Board",
    handle: "ankle-balance-board",
    category: "accessories",
    removeCollections: ["Electronics"],
    rationale: "Non-electronic wooden/plastic wobble board for physical ankle balance and rehab. MISASSIGNED TO ELECTRONICS! Must remove from Electronics and add to Accessories.",
    preservePromotional: true
  },
  {
    num: 47,
    title: "Volas Women Retro Striped Vest and Wide-Leg Pants Set",
    handle: "womens-retro-striped-vest-and-wide-leg-pants-set",
    category: "accessories",
    rationale: "Women's two-piece striped vest and wide-leg trousers outfit (fashion/apparel). Assigned to Accessories as the closest existing fashion category, flagged for clarification.",
    needsClarification: true,
    clarificationNote: "Two-piece women's apparel outfit. Since the store lacks an 'Apparel' collection, it has been categorized under 'Accessories' (Fashion) to ensure it is not left without a collection.",
    preservePromotional: true
  },
  {
    num: 48,
    title: "Volas TheraWrap",
    handle: "therawrap™",
    category: "Electronics",
    rationale: "Red and near-infrared LED light therapy electronic wrist wrap device.",
    preservePromotional: true
  },
  {
    num: 49,
    title: "Volas NŌX™ — Instant Sinus & Pressure Relief",
    handle: "nox™-instant-sinus-amp-pressure-relief",
    category: "accessories",
    rationale: "Drug-free nasal acupressure magnetic clip device for breathing and sinus pressure (wellness accessory).",
    preservePromotional: true
  },
  {
    num: 50,
    title: "Volas USB Star Projection Lamp",
    handle: "usb-star-projection-lamp",
    category: "Electronics",
    rationale: "USB-powered star laser ambient projection light.",
    preservePromotional: true
  },
  {
    num: 51,
    title: "Volas vitamin",
    handle: "vitamin",
    category: "Cosmetics",
    rationale: "Dietary health vitamin supplement for energy, joints, and sleep support.",
    preservePromotional: true
  },
  {
    num: 52,
    title: "Volas Portable Dual Layer Jewelry Storage Box",
    handle: "portable-dual-layer-jewelry-storage-box",
    category: "accessories",
    rationale: "Compact travel double-layer jewelry storage case (fashion & jewelry accessory).",
    preservePromotional: true
  },
  {
    num: 53,
    title: "Volas Girls Faux Fur Hooded Coat",
    handle: "girls-faux-fur-hooded-coat",
    category: "accessories",
    rationale: "Children's plush winter hooded coat with rabbit ears (kids fashion/apparel). Preserved in Best sellers, categorized in Accessories as the fashion category, flagged for clarification.",
    needsClarification: true,
    clarificationNote: "Children's winter coat. Since no dedicated 'Apparel' collection exists, it is categorized under 'Accessories' (Fashion) alongside 'Best sellers'.",
    preservePromotional: true
  },
  {
    num: 54,
    title: "Volas Advanced Joint Support Formula",
    handle: "advanced-joint-support-formula",
    category: "Cosmetics",
    rationale: "Botanical and probiotic dietary supplement for joint flexibility and mobility. Preserved in New Arrivals.",
    preservePromotional: true
  },
  {
    num: 55,
    title: "Volas Best Nature's Cosmetics Organic Soursop Oil",
    handle: "best-natures-cosmetics-organic-soursop-oil",
    category: "Cosmetics",
    rationale: "Cold-pressed organic soursop botanical oil for skincare and haircare. Preserved in New Arrivals.",
    preservePromotional: true
  },
  {
    num: 56,
    title: "Volas Remote Control Color Changing Jellyfish USB Night Light",
    handle: "remote-control-color-changing-jellyfish-usb-night-light",
    category: "Electronics",
    rationale: "USB-powered LED aquarium night light with wireless remote control.",
    preservePromotional: true
  },
  {
    num: 57,
    title: "Volas Cordless Turbo Jet Leaf Blower",
    handle: "cordless-turbo-jet-leaf-blower",
    category: "Electronics",
    rationale: "High-speed cordless rechargeable electric leaf blower. Preserved in New Arrivals.",
    preservePromotional: true
  },
  {
    num: 58,
    title: "Volas Haisstronica 340PCS Solder",
    handle: "haisstronica-340pcs-solder",
    category: ["Electronics", "accessories"],
    rationale: "Waterproof heat-shrink solder seal electrical wire connectors kit (electrical accessories & electronics hardware). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 59,
    title: "Volas Electric Toothbrush",
    handle: "electric-toothbrush",
    category: "Electronics",
    rationale: "Rechargeable sonic electric toothbrush with pressure sensor.",
    preservePromotional: true
  },
  {
    num: 60,
    title: "Volas Universal 4-in-1 Wireless Fast Charger",
    handle: "universal-4-in-1-wireless-fast-charger",
    category: "Electronics",
    rationale: "Multi-device wireless fast charging dock station for phone, watch, earbuds.",
    preservePromotional: true
  },
  {
    num: 61,
    title: "Volas Foldable Fabric Storage Box with Dividers",
    handle: "foldable-fabric-storage-box-with-dividers",
    category: "accessories",
    rationale: "Foldable dual-lid fabric closet organizer with compartments (home/closet accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 62,
    title: "Volas Fat-Burning Machine",
    handle: "fat-burning-machine",
    category: "Electronics",
    rationale: "Electronic red and near-infrared light therapy body contouring belt pad.",
    preservePromotional: true
  },
  {
    num: 63,
    title: "Volas Solar Powered Outdoor Garden Hanging Light",
    handle: "solar-powered-outdoor-garden-hanging-light",
    category: "Electronics",
    rationale: "Solar-powered rechargeable outdoor LED garden lantern.",
    preservePromotional: true
  },
  {
    num: 64,
    title: "Volas Knee Compression",
    handle: "knee-compression",
    category: "accessories",
    rationale: "Elastic breathable knee compression sleeve (sports/health support accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 65,
    title: "Volas Luminous Magic Beads DIY Educational Craft",
    handle: "luminous-magic-beads-diy-educational-craft",
    category: "accessories",
    rationale: "Glow-in-the-dark DIY water fuse beads craft kit (creative craft accessory).",
    preservePromotional: true
  },
  {
    num: 66,
    title: "Volas Posture Corrector for Shoulder and Back Support",
    handle: "posture-corrector-for-shoulder-and-back-support",
    category: "accessories",
    rationale: "Adjustable ergonomic shoulder and back support posture brace.",
    preservePromotional: true
  },
  {
    num: 67,
    title: "Volas Orthopedic Insoles for Plantar Fasciitis Relief",
    handle: "orthopedic-insoles-for-plantar-fasciitis-relief",
    category: "accessories",
    rationale: "Shock-absorbing arch support shoe inserts (footwear accessories).",
    preservePromotional: true
  },
  {
    num: 68,
    title: "Volas TruHear™ | Invisible Behind The Ears Hearing Aids",
    handle: "truhear™-invisible-behind-the-ears-hearing-aids",
    category: "Electronics",
    rationale: "Rechargeable digital behind-the-ear hearing amplifier device.",
    preservePromotional: true
  },
  {
    num: 69,
    title: "Volas Hanging Sink Drain Basket for Kitchen Use",
    handle: "hanging-sink-drain-basket-for-kitchen-use",
    category: "accessories",
    rationale: "Kitchen sink strainer food waste drain basket (kitchen organizer accessory).",
    preservePromotional: true
  },
  {
    num: 70,
    title: "Volas Rotating Suction Cup Hooks with Adhesive Backing",
    handle: "rotating-suction-cup-hooks-with-adhesive-backing",
    category: "accessories",
    rationale: "360-degree rotating wall suction hooks for kitchen and bathroom (home storage accessory).",
    preservePromotional: true
  },
  {
    num: 71,
    title: "Volas Sunscreen Moisturizing Cream",
    handle: "sunscreen-moisturizing-cream",
    category: "Cosmetics",
    rationale: "Broad-spectrum UV sunscreen and hydrating daily skin moisturizer.",
    preservePromotional: true
  },
  {
    num: 72,
    title: "Volas Eye Red Light Therapy Glasses",
    handle: "grabora-eye-red-light-therapy-glasses",
    category: "Electronics",
    rationale: "7-color LED red light therapy eye care glasses device.",
    preservePromotional: true
  },
  {
    num: 73,
    title: "Volas Handheld Electric Garden Tiller and Weeder",
    handle: "handheld-electric-garden-tiller-and-weeder",
    category: "Electronics",
    rationale: "Cordless rechargeable motorized handheld garden soil tiller.",
    preservePromotional: true
  },
  {
    num: 74,
    title: "Volas Cartoon Silicone AirPods Case Cover",
    handle: "cartoon-silicone-airpods-case-cover",
    category: "accessories",
    rationale: "Silicone protective case cover for Apple AirPods with carabiner.",
    preservePromotional: true
  },
  {
    num: 75,
    title: "Volas Handwoven Storage Basket with Removable Compartments",
    handle: "handwoven-storage-basket-with-removable-compartments",
    category: "accessories",
    rationale: "Handwoven cotton nursery / closet organizer storage caddy (home accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 76,
    title: "Volas Aluminum Alloy Folding Pants Hanger",
    handle: "aluminum-alloy-folding-pants-hanger",
    category: "accessories",
    rationale: "Multi-tier folding aluminum wardrobe pants hanger (closet organization accessory). Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 77,
    title: "Volas Adjustable Heating Massage Neck Pillow with Memory Foam",
    handle: "vostora-adjustable-heating-massage-neck-pillow-with-memory-foam",
    category: ["Electronics", "accessories"],
    rationale: "Memory foam cervical pillow with built-in electronic heating and vibration massage. Preserved in Best sellers.",
    preservePromotional: true
  },
  {
    num: 78,
    title: "Volas pet Carrier Backpack for Small Dogs",
    handle: "pet-carrier-backpack-for-small-dogps",
    category: "Pets",
    rationale: "Mesh ventilated travel carrier backpack for small dogs and cats.",
    preservePromotional: true
  },
  {
    num: 79,
    title: "Volas Round Fluffy Plush Pet Bed",
    handle: "vostara-round-fluffy-plush-pet-bed",
    category: "Pets",
    rationale: "Self-warming round fluffy plush calming bed for cats and small dogs.",
    preservePromotional: true
  },
  {
    num: 80,
    title: "Volas Solar System Pendant Necklace",
    handle: "vostara-solar-system-pendant-necklace",
    category: "accessories",
    rationale: "Glass globe planet solar system astronomy pendant necklace (fashion jewelry).",
    preservePromotional: true
  },
  {
    num: 81,
    title: "Volas Silicone Ice Cube Mold",
    handle: "vostara-silicone-ice-cube-mold",
    category: "accessories",
    rationale: "Food-grade flexible silicone cylindrical ice cube maker mold (kitchen accessory).",
    preservePromotional: true
  },
  {
    num: 82,
    title: "Volas Wireless Hair Straightening Comb with Negative Ion Technology",
    handle: "vostara-wireless-hair-straightening-comb-with-negative-ion-technology-1",
    category: "Electronics",
    rationale: "Cordless rechargeable ceramic heated straightening comb with negative ion generator.",
    preservePromotional: true
  },
  {
    num: 83,
    title: "Volas Professional Hair Dryer with Negative Ion Technology",
    handle: "vostara-professional-hair-dryer-with-negative-ion-technology-1",
    category: "Electronics",
    rationale: "Professional negative ion electric hair blow dryer with nozzle attachments.",
    preservePromotional: true
  },
  {
    num: 84,
    title: "Volas Lightweight Breathable Baby Carrier",
    handle: "vostara-lightweight-breathable-baby-carrier",
    category: "accessories",
    rationale: "Ergonomic breathable wrap baby carrier with sunshade hood (baby travel accessory).",
    preservePromotional: true
  },
  {
    num: 85,
    title: "Volas Westmore Beauty Body Coverage",
    handle: "westmore-beauty-body-coverage",
    category: "Cosmetics",
    rationale: "Body coverage makeup and skin perfector cream enriched with hyaluronic acid, niacinamide, and vitamin E.",
    preservePromotional: true
  }
];

fs.writeFileSync(path.join(__dirname, 'assignment_plan.json'), JSON.stringify(plan, null, 2), 'utf8');
console.log(`Plan contains ${plan.length} products.`);
