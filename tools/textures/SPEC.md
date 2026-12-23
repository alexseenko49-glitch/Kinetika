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

# Version 1.1 additions

Same art direction and palettes. New material accents: **oil** = near-black with violet/teal iridescent glints;
**refined oil** = dark amber brown; **diesel** = clear golden amber; **solar** = deep navy cells with cyan glints, silver busbars;
**kitchen** = cream enamel with teal trim; **soda/candy** = cheerful but not neon. Every `X` / `X_on` pair differs only in the lit part.

## Block textures (16x16 opaque unless noted)
Energy:
- solar_panel_top (tuff frame, 2x2 cells), bronze_solar_panel_top (bronze frame, 3x3 cells), steel_solar_panel_top (steel frame, 4x4 finer cells, brightest glints).
  Frame 1 px only, so that neighbouring panels read as one field.
- diesel_generator_front, diesel_generator_front_on (steel casing, engine grille + round fuel gauge; on = amber glow), diesel_generator_side (cylinder ribs, red stripe), diesel_generator_top (exhaust, bolts)
- oil_refinery_front, oil_refinery_front_on (copper casing, sight glass with black oil and a flame window), oil_refinery_side (coiled pipes), oil_refinery_top
- diesel_machine_front, diesel_machine_front_on (bronze casing, sight glass with amber diesel, fuel drop emblem), diesel_machine_side, diesel_machine_top
- steel_tank_side (translucent window like tank_side but steel frame with 4 level marks), steel_tank_top
Transmission:
- curved_shaft_sleeve (ribbed tuff alloy flexible hose, tileable both ways), bronze_curved_shaft_sleeve (the same in bronze)
- steel_cogwheel_face, steel_cogwheel_teeth, large_steel_cogwheel_face (32x32): layouts exactly like the wooden ones, in steel with bronze hub
Kitchen machines (horizontal blocks; the shaft goes in at the left and right side, which use the existing ports):
- fluid_mixer_front, fluid_mixer_front_on (copper casing, round porthole with swirling teal/pink liquid), fluid_mixer_side, fluid_mixer_top (glass-like lid ring with dark opening)
- carbonator_front, carbonator_front_on (tin-coloured casing, bubble porthole and pressure dial), carbonator_side, carbonator_top (gas valve)
- industrial_oven_front, industrial_oven_front_on (steel casing, wide oven window), industrial_oven_side, industrial_oven_top
- candy_cooker_front, candy_cooker_front_on (bronze casing, kettle window with red syrup), candy_cooker_side, candy_cooker_top (open pot of syrup)
- freezer_front, freezer_front_on (white-blue enamel, snowflake; on = cyan light), freezer_side, freezer_top
Logistics:
- incinerator_side (steel, ember slots), incinerator_top (dark hatch with glowing embers)
- express_conveyor_belt (like conveyor_belt but steel/teal chevrons, must be seamless vertically with period 16), express_conveyor_belt_moving (strip of 4 frames scrolling UP 4 px each, 16x64, + mcmeta frametime 1), express_conveyor_side (steel)
Decoration:
- painted_plating_white, painted_plating_orange, painted_plating_magenta, painted_plating_light_blue, painted_plating_yellow, painted_plating_lime, painted_plating_pink, painted_plating_gray,
  painted_plating_light_gray, painted_plating_cyan, painted_plating_purple, painted_plating_blue, painted_plating_brown, painted_plating_green, painted_plating_red, painted_plating_black
  (enamelled riveted steel plate with a few chips showing steel; vanilla dye hues)
- copper_plating, tin_tiles, dark_factory_bricks (soot-dark variant of factory_bricks), kitchen_tiles (cream glazed 4x4 wall tiles), checkered_tiles (black/cream floor), asphalt (dark, fine aggregate, low contrast), reinforced_concrete (light grey with form lines and a few rebar dots)
- steel_framed_glass (translucent pane, dark steel cross frame), industrial_glass_pane_top, framed_bronze_glass_pane_top (edge strip like vanilla glass_pane_top: columns 7..8 matter; fill everything opaque)
- warning_lamp (red caged, lit), cool_lamp (cyan-white tube light, lit), bronze_lantern (bronze metal sheet, tileable), bronze_lantern_glow (bright amber glass)
- steel_door_top, steel_door_bottom, bronze_door_top, bronze_door_bottom (vanilla door layout, handle at the same place as oak door; small see-through window with alpha 0 allowed in _top), steel_trapdoor, bronze_trapdoor (cutout allowed)
- bronze_grate, bronze_catwalk, bronze_bars (cutout, layouts exactly like the steel ones), steel_ladder (cutout, vanilla ladder layout)
- steel_railing (opaque tileable steel tube), steel_beam_side (vertical I-beam with rivets, tileable vertically), steel_beam_end, steel_truss (cutout X bracing with a full frame), bronze_pillar_side, bronze_pillar_end
- control_panel_front (switches, small gauges, tiny coloured lights), vent_block (louvres)
- jelly_block (translucent red-pink, brighter rim), sugar_block (white crystals), flour_sack_side, flour_sack_top (burlap, tied), coal_dust_block, soda_crate_side, soda_crate_top (wooden crate; top shows 9 bottle caps of dark soda)
Fluids (vertical frame strips, seamless loop, + .png.mcmeta):
- crude_oil_still, refined_oil_still, diesel_still: 16x256 (16 frames, frametime 4), tileable
- crude_oil_flow, refined_oil_flow, diesel_flow: 32x512 (16 frames of 32x32, frametime 3), flowing DOWN, tileable
  crude and refined opaque, diesel alpha 200.

## Item textures (16x16, transparent bg)
crude_oil_bucket, refined_oil_bucket, diesel_bucket (vanilla bucket with the fluid), canister (empty red jerry can, lying cap), diesel_canister (the same red can with amber level window and drop emblem),
blueprint_guide (rolled-open blue blueprint with white gear drawing; must read well, it is the first thing a player gets),
silicon, solar_cell, circuit_board, copper_coil, fuel_injector, rubber (black slab), plastic (translucent-looking white granule sheet, alpha still 0/255),
carbonated_water (vanilla glass bottle shape, clear with bubbles), sweet_soda (dark cola glass bottle, red label), apple_juice, berry_juice, melon_juice, carrot_juice, berry_soda, honey_soda, energy_drink (bottles with clearly different colours; sodas have bubbles and a crown cap), cocoa (mug), milkshake (tall glass with straw),
gelatin, jelly (wobbly red jelly on a plate), caramel, cocoa_powder, chocolate_bar, marshmallow, ice_cream, chocolate_ice_cream, berry_ice_cream (cones), donut (pink icing), croissant, pizza (slice), burger, burger_bun, french_fries, pancakes, waffle, cheese, lollipop,
steel_door, bronze_door (door item icons like vanilla)
