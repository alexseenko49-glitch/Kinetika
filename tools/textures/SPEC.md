# Kinetika — texture specification

Minecraft Java 1.21.11 mod about rotational machinery (theme similar to Create, but our own look and
our own materials). Output dirs: `src/main/resources/assets/kinetika/textures/block/*.png` and
`.../textures/item/*.png`. All PNG RGBA. 16x16 unless a size is given.

## Art direction
- Vanilla-compatible pixel art: hard pixels, light from top-left, 4–7 shade ramps with HUE SHIFT
  (shadows cooler/purpler, highlights warmer), no blur, no gradients, no pure random noise, no anti-alias,
  alpha is only 0 or 255 (exception: glass and tank window may be translucent).
- Material palettes: **tuff alloy** = warm grey-green stone metal; **tin** = pale bluish silver;
  **bronze** = rich orange-gold brown (clearly different from vanilla copper & gold); **copper** = vanilla-like
  copper; **steel** = dark blue-grey; accents: dark spruce wood, red/teal enamel, amber glow for lit states.
- Family consistency: every machine texture is built on one of 4 casings (tuff / copper / bronze / steel)
  = 1px darker frame, bevel, corner rivets, inner panel. Off/on pairs differ only in the lit part.

## Block textures
Materials (tileable cubes): tin_ore, deepslate_tin_ore, raw_tin_block, tin_block, bronze_block, steel_block, tuff_alloy_block

Casings (full faces): tuff_casing, copper_casing, bronze_casing, steel_casing.
Same casings with a dark round bearing hole in the centre 6x6 px (a 4x4 px shaft comes out of it):
tuff_port, copper_port, bronze_port, steel_port

Moving parts:
- shaft: side of the rod; columns 6..9 are the visible 4px wide rod running vertically, seamless vertically;
  fill the entire 16 columns with a repeating rod pattern so that any crop is OK. Asymmetric marks (e.g. a groove
  that differs per side) so rotation is visible.
- shaft_end: the 4x4 centre is the end of the rod (cross / slot mark), rest same metal.
- cogwheel_face 16x16: wheel seen from its axis: wooden/bronze wheel disc with rim, 4 spokes, hub. The central
  12x12 area is used by an octagonal disc; outside of it fill with rim colours (opaque everywhere).
- cogwheel_teeth 16x16: metal/wood tooth material, tileable, with bright edges.
- large_cogwheel_face 32x32: the same for the large wheel (16 teeth), 8 spokes; opaque everywhere.
- flywheel_face 32x32 (heavy steel wheel w/ bronze hub, opaque), flywheel_rim 16x16 (rim tread)
- chain 16x16 (vertical chain, transparent bg, columns 6..9), chain_drive_side 16x16 (steel casing with sprocket window)
- clutch_side, clutch_side_on, reverser_side, reverser_side_on (tuff casing with symbolic marks: disconnect / two
  arrows; _on = lit red lamp), overdrive_side (steel, up-chevrons, small gear), reducer_side (tuff, down-chevrons)
- speed_gauge_face, stress_gauge_face (casing with dial, NO needle), gauge_needle (16x16: solid red metal texture)
- kinetic_sensor_side, kinetic_sensor_side_on
Generators:
- crank_handle (dark wood w/ metal), water_wheel_planks (wet dark planks w/ iron strips), water_wheel_paddle
- windmill_sail (off-white canvas, with wooden lattice, tileable vertically), windmill_hub
- steam_engine_front, steam_engine_front_on (furnace door glowing), steam_engine_side (copper with pressure pipes), steam_engine_top
- thermal_engine_side, thermal_engine_side_on, thermal_engine_bottom (grille for heat)
- spring_motor_side, spring_motor_side_on (spiral spring window), spring_motor_top
- creative_motor_side (magenta/purple exotic)
Machines:
- millstone_top (casing w/ round funnel hole), millstone_side, millstone_stone (granite grinding stone w/ grooves)
- crusher_side, crusher_top (open jaw frame), crusher_roller (spiked steel drum, tileable)
- press_side, press_head (heavy steel head, bottom/side)
- mixer_side, mixer_whisk (metal rods)
- basin_side, basin_inside
- depot_top, depot_side
- saw_side, saw_top (slot for the blade), saw_blade (round toothed blade, transparent outside of a 16px circle)
- drill_side, drill_bit (steel spiral, tileable)
- fan_side, fan_grate (front grille, transparent holes), fan_blades (4 blades, transparent bg)
- placer_front (mechanical claw / hole), placer_side
- harvester_side, harvester_blade (tileable tine bar)
- magnet_side (red/white-tipped horseshoe), magnet_top
- blade_rotor_side, blade_rotor_blade (sharp blade; opaque)
- alloy_smelter_front, alloy_smelter_front_on, alloy_smelter_side, alloy_smelter_top
- centrifuge_side, centrifuge_top, centrifuge_drum
- rolling_mill_side, rolling_mill_top, rolling_mill_roller (polished steel, visible marks)
- sprinkler_side, sprinkler_head
- fisher_front, fisher_side
- winder_side, winder_top (coil spring in a cradle)
Logistics:
- conveyor_belt (16x16, top view, travel direction = UP (north, v=0). dark rubber, chevrons, seamless vertically),
  conveyor_belt_moving (16x256 strip of 16 frames: frame i = conveyor_belt scrolled UP by i px) + conveyor_belt_moving.png.mcmeta
  {"animation":{"frametime":1}} ; conveyor_side
- fast_conveyor_belt, fast_conveyor_belt_moving (+ mcmeta; frames scroll by 2px each, 8 frames, 16x128), fast_conveyor_side (bronze)
- splitter_top (three arrows), splitter_side
- chute_side, chute_top (open duct: dark hole), filter_chute_side
- extractor_front (output mouth), extractor_back (intake), extractor_side
- vault_front (big hatch), vault_side, vault_top
- ejector_top (spring plate), ejector_side
Fluids:
- fluid_pipe (copper pipe, tileable; darker flange rows 0-1 and 14-15), fluid_pipe_end (flange with dark hole)
- tank_side (copper frame 2px, transparent/translucent window with level marks), tank_top
- pump_side, pump_front (arrow showing flow direction UP on side)
Decor:
- kinetic_lamp, kinetic_lamp_on, industrial_lamp (always lit, caged amber lamp)
- steel_plating, bronze_tiles, factory_bricks, hazard_block (yellow/black stripes, worn), gear_panel (decorative gears relief)
- steel_grate (see-through holes), steel_catwalk (see-through walk grid), steel_bars (like iron bars, transparent bg)
- industrial_glass, framed_bronze_glass (glass)

## Item textures (transparent bg, 1px darker outline like vanilla, diagonal composition where fitting)
raw_tin, tin_ingot, tin_nugget, bronze_ingot, bronze_nugget, steel_ingot, steel_nugget, tuff_alloy,
crushed_iron, crushed_gold, crushed_copper, crushed_tin, coal_dust, wheat_flour, dough,
iron_sheet, copper_sheet, gold_sheet, bronze_sheet, steel_sheet, tin_sheet, copper_wire (coil), steel_rod,
small_gear, bronze_gear, steel_gear, spring (loose), mainspring (tightly wound spiral, glowing blue accent), propeller,
saw_blade, drill_head, conveyor_belt (rolled belt), precision_mechanism (open clockwork), engine_piston, item_filter,
bronze_blend (two-tone powder), machine_oil (small oil can)

Tools (handheld, grip bottom-left, head top-right): wrench, clockwork_drill (hand drill with bronze body & wind-up key)

Mod icon: `src/main/resources/assets/kinetika/icon.png` 128x128 (pixel art gear emblem, upscaled from 32x32 or 64x64).
