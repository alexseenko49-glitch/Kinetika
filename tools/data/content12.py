"""Version 1.2: tungsten and aluminium, 46 functional blocks, 178 building blocks, 60 items. Extends the tables of content11."""
import content11 as v11

MACHINES = {
 "treadmill": ("Treadmill", "Беговая дорожка", "Run on it: 32 RPM walking, 64 RPM sprinting.\nAn animal led onto the belt stays and runs for you.", "Бегите по ней: шагом 32 об/мин, бегом 64.\nЖивотное, которое завели на ленту, останется и будет бежать за вас."),
 "lightning_dynamo": ("Lightning Dynamo", "Грозовой генератор", "Put a lightning rod on top. One strike gives\ntwo minutes at 256 RPM. Stores up to five strikes.", "Поставьте сверху громоотвод. Один удар молнии даёт\nдве минуты на 256 об/мин. Запасает до пяти ударов."),
 "biofuel_generator": ("Biofuel Generator", "Биогенератор", "48 RPM from seeds, leaves, crops and everything else a\ncomposter takes. Biomass burns longest.", "48 об/мин из семян, листвы, урожая и всего, что берёт\nкомпостница. Дольше всего горит биомасса."),
 "spring_accumulator": ("Spring Accumulator", "Пружинный аккумулятор", "Battery for rotation. Winds up from the shaft; with a redstone\nsignal it turns the shaft at 64 RPM for up to three minutes.", "Батарея для вращения. Заводится от вала, а по сигналу редстоуна\nсама крутит вал: 64 об/мин до трёх минут."),
 "steel_flywheel": ("Steel Flywheel", "Стальной маховик", "Like the flywheel, but carries an overload for two minutes.", "Как маховик, но держит перегрузку две минуты."),
 "bronze_cogwheel": ("Bronze Cogwheel", "Бронзовая шестерня", "Works like the wooden cogwheel and meshes with it.", "Работает как деревянная шестерня и сцепляется с ней."),
 "large_bronze_cogwheel": ("Large Bronze Cogwheel", "Большая бронзовая шестерня", "Works like the large wooden cogwheel and meshes with it.", "Работает как большая деревянная шестерня и сцепляется с ней."),
 "universal_gearbox": ("Universal Gearbox", "Универсальный редуктор", "Shafts on all six sides, all turning the same way.", "Валы со всех шести сторон, все крутятся в одну сторону."),
 "quad_overdrive": ("Quad Overdrive", "Четверной ускоритель", "The front shaft turns four times as fast.", "Передний вал крутится в четыре раза быстрее."),
 "quad_reducer": ("Quad Reducer", "Четверной замедлитель", "The front shaft turns at a quarter of the speed.", "Передний вал крутится в четыре раза медленнее."),
 "inverted_clutch": ("Inverted Clutch", "Обратная муфта", "Passes rotation on only while it gets a redstone signal.", "Передаёт вращение, только пока есть сигнал редстоуна."),
 "glass_encased_shaft": ("Glass Encased Shaft", "Вал в стеклянном корпусе", "A shaft you can watch turning inside a wall.", "Вал в стене, на который можно смотреть."),
 "wooden_encased_shaft": ("Wooden Encased Shaft", "Вал в деревянном корпусе", "A shaft that fits into walls.", "Вал, который можно встроить в стену."),
 "lathe": ("Lathe", "Токарный станок", "Turns rods, bearings and lots of sticks.", "Точит стержни, подшипники и много палок."),
 "polisher": ("Polisher", "Полировальный станок", "Polishes stone and grinds lenses.", "Полирует камень и шлифует линзы."),
 "compactor": ("Compactor", "Компактор", "Squeezes loose items into dense ones: biomass, blocks, even diamonds.", "Сжимает рыхлое в плотное: биомассу, блоки и даже алмазы."),
 "sifter": ("Sifter", "Просеиватель", "Finds nuggets, seeds and gems in gravel, sand, dirt and dust.", "Находит самородки, семена и камни в гравии, песке, земле и пыли."),
 "crystallizer": ("Crystallizer", "Кристаллизатор", "Grows crystals out of dust and water: quartz, amethyst, prismarine.", "Растит кристаллы из пыли и воды: кварц, аметист, призмарин."),
 "molding_press": ("Molding Press", "Формовочный пресс", "Shapes bricks, tiles, ceramic plates and rubber.", "Формует кирпич, плитку, керамику и резину."),
 "mechanical_loom": ("Mechanical Loom", "Механический ткацкий станок", "Weaves wool, carpets, cables and string.", "Ткёт шерсть, ковры, кабели и нити."),
 "painting_machine": ("Painting Machine", "Покрасочная машина", "One dye paints sixteen blocks: twice as many as by hand.", "Одного красителя хватает на шестнадцать блоков: вдвое больше, чем вручную."),
 "assembler": ("Assembler", "Сборочный автомат", "Builds precise parts from up to nine ingredients:\nprocessor chips, drive units, mechanisms.", "Собирает точные детали из девяти слотов:\nпроцессоры, электроприводы, механизмы."),
 "fermenter": ("Fermenter", "Ферментатор", "Makes yogurt, kefir and kvass. Slow, but needs little power.\nSome recipes need water.", "Делает йогурт, кефир и квас. Работает медленно, но почти\nне нагружает сеть. Для части рецептов нужна вода."),
 "brewing_machine": ("Tea and Coffee Machine", "Чайно-кофейная машина", "Brews tea, coffee and latte. Needs water: bucket or pipe.", "Заваривает чай, кофе и латте. Нужна вода: ведром или трубой."),
 "deep_fryer": ("Deep Fryer", "Фритюрница", "Fries nuggets, chips, fish sticks and more without fuel.", "Жарит наггетсы, чипсы, рыбные палочки и другое без топлива."),
 "cobble_generator": ("Cobblestone Generator", "Генератор булыжника", "Endless cobblestone. Drops it into the block below.", "Бесконечный булыжник. Сам отдаёт его в блок снизу."),
 "tunnel_borer": ("Tunnel Borer", "Проходческий щит", "Cuts a 3x3 tunnel eight blocks deep. Puts the drops into\ncontainers beside it. Redstone stops it.", "Прорубает тоннель 3x3 на восемь блоков вперёд. Добычу кладёт\nв соседние сундуки. Редстоун останавливает."),
 "milking_machine": ("Milking Machine", "Доильный аппарат", "Fill it with buckets and keep a cow or goat in front of it.\nWith bowls it takes stew from mooshrooms.", "Положите вёдра и держите перед ним корову или козу.\nС мисками берёт грибной суп у грибных коров."),
 "shearing_machine": ("Shearing Machine", "Стригальная машина", "Shears sheep within three blocks. Wool goes into chests beside it.", "Стрижёт овец в трёх блоках вокруг. Шерсть идёт в соседние сундуки."),
 "animal_feeder": ("Animal Feeder", "Автокормушка", "Feeds animals within four blocks: they breed and grow up sooner.\nStops breeding at 24 animals.", "Кормит животных в четырёх блоках: они размножаются и быстрее растут.\nПри 24 животных разведение останавливается."),
 "growth_lamp": ("Growth Lamp", "Фитолампа", "Hang it above a field: plants in 9x9 grow faster, no water needed.", "Повесьте над грядками: растения 9x9 растут быстрее, вода не нужна."),
 "xp_collector": ("Experience Collector", "Сборщик опыта", "Draws in experience orbs. Empty hand: take the points.\nGlass bottle: fill it with experience.", "Притягивает сферы опыта. Пустой рукой: забрать опыт.\nСтеклянной бутылкой: набрать пузырёк опыта."),
 "healing_station": ("Healing Station", "Станция лечения", "Heals players and animals within five blocks.", "Лечит игроков и животных в пяти блоках вокруг."),
 "tesla_coil": ("Tesla Coil", "Катушка Теслы", "Shoots lightning at the nearest monster within seven blocks.\nLeaves animals and players alone. Redstone switches it off.", "Бьёт молнией ближайшего монстра в семи блоках.\nЖивотных и игроков не трогает. Редстоун выключает."),
 "music_box": ("Music Box", "Музыкальная шкатулка", "Click for the next of five melodies. The speed sets the tempo,\nthe block below sets the instrument.", "Клик переключает пять мелодий. Скорость вала задаёт темп,\nблок снизу задаёт инструмент."),
 "elevator": ("Elevator", "Лифт", "Put one above the other, up to 48 blocks apart. Jump to go up,\nsneak to go down. The one you stand on must turn.", "Ставьте один над другим, до 48 блоков. Прыжок поднимает,\nприседание опускает. Крутиться должен тот, на котором стоите."),
 "launch_pad": ("Launch Pad", "Батут-катапульта", "Throws you up; faster is higher. The landing doesn't hurt.\nSneak to stay on the ground.", "Подбрасывает вверх: чем быстрее вал, тем выше. Падать не больно.\nПрисядьте, чтобы остаться на месте."),
 "siren": ("Siren", "Сирена", "Howls when a monster comes within twelve blocks\nor when it gets a redstone signal.", "Воет, когда монстр ближе двенадцати блоков\nили когда есть сигнал редстоуна."),
 "lift_chute": ("Lift Chute", "Подъёмный жёлоб", "Lifts items from the container or floor below it.\nStack them: rotation passes from one to the next.", "Поднимает предметы из сундука или с пола под ним.\nСтавьте друг на друга: вращение передаётся вверх."),
 "steel_vault": ("Steel Vault", "Стальное хранилище", "108 slots, blast-proof. Sneak with an empty hand\nto open the second half.", "108 слотов, не боится взрывов. Вторая половина открывается\nс приседанием и пустой рукой."),
 "wooden_crate": ("Wooden Crate", "Деревянный ящик", "Cheap storage with 27 slots. Can be stacked to the ceiling.", "Дешёвое хранилище на 27 слотов. Можно ставить до потолка."),
 "fast_extractor": ("Fast Extractor", "Скоростной экстрактор", "Like the extractor, but moves whole stacks, ten a second.\nClick with an item to filter.", "Как экстрактор, но носит целыми стаками, десять в секунду.\nКлик предметом ставит фильтр."),
 "bronze_fluid_tank": ("Bronze Fluid Tank", "Бронзовый бак", "Holds 32 buckets.", "Вмещает 32 ведра."),
 "oil_drum": ("Oil Drum", "Бочка для нефти", "Holds eight buckets of any fluid. Pipes and buckets fit.", "Вмещает восемь вёдер любой жидкости. Подходят трубы и вёдра."),
 "glass_fluid_pipe": ("Glass Fluid Pipe", "Стеклянная труба", "Works like the fluid pipe and joins it.", "Работает как обычная труба и соединяется с ней."),
 "bronze_mechanical_pump": ("Bronze Mechanical Pump", "Бронзовый насос", "Three times as strong as the mechanical pump.", "Втрое сильнее механического насоса."),
 "rain_collector": ("Rain Collector", "Дождесборник", "A free bucket of water every ten seconds of rain.\nRuns into the tank or machine below by itself.", "Бесплатное ведро воды за каждые десять секунд дождя.\nСам наполняет бак или машину под собой."),
 "pulse_generator": ("Pulse Generator", "Генератор импульсов", "One redstone pulse per turn of the shaft: 60 RPM is one a second.", "Один импульс редстоуна за оборот вала: 60 об/мин это раз в секунду."),
}
_n = lambda en, ru, a=None, b=None: (en, ru, a, b)
DECOR = {
 "tungsten_ore": _n("Tungsten Ore", "Вольфрамовая руда", "Rare, deep underground. Crush it.", "Редкая руда глубоко под землёй. Лучше всего её дробить."), "deepslate_tungsten_ore": _n("Deepslate Tungsten Ore", "Вольфрамовая руда в глубинном сланце", "Rare, deep underground. Crush it.", "Редкая руда глубоко под землёй. Лучше всего её дробить."),
 "raw_tungsten_block": _n("Block of Raw Tungsten", "Блок рудного вольфрама"), "tungsten_block": _n("Block of Tungsten", "Вольфрамовый блок"), "aluminium_block": _n("Block of Aluminium", "Алюминиевый блок"),
 "bauxite": _n("Bauxite", "Боксит", "Rusty rock found in large lumps. Crush it for alumina.", "Рыжий камень, залегает большими пластами. Дробится в глинозём."), "polished_bauxite": _n("Polished Bauxite", "Полированный боксит"),
 "bauxite_bricks": _n("Bauxite Bricks", "Бокситовые кирпичи"), "bauxite_brick_stairs": _n("Bauxite Brick Stairs", "Ступени из бокситовых кирпичей"), "bauxite_brick_slab": _n("Bauxite Brick Slab", "Плита из бокситовых кирпичей"), "bauxite_brick_wall": _n("Bauxite Brick Wall", "Ограда из бокситовых кирпичей"),
 "aluminium_plating": _n("Aluminium Plating", "Алюминиевая обшивка"), "aluminium_plating_stairs": _n("Aluminium Plating Stairs", "Ступени из алюминиевой обшивки"), "aluminium_plating_slab": _n("Aluminium Plating Slab", "Плита из алюминиевой обшивки"),
 "tungsten_plating": _n("Tungsten Plating", "Вольфрамовая обшивка"), "tungsten_plating_stairs": _n("Tungsten Plating Stairs", "Ступени из вольфрамовой обшивки"), "tungsten_plating_slab": _n("Tungsten Plating Slab", "Плита из вольфрамовой обшивки"),
 "aluminium_casing": _n("Aluminium Casing", "Алюминиевый корпус", "Body of light machines.", "Основа лёгких машин."), "tungsten_casing": _n("Tungsten Casing", "Вольфрамовый корпус", "Body of the strongest machines.", "Основа самых мощных машин."),
 "aluminium_door": _n("Aluminium Door", "Алюминиевая дверь"), "aluminium_trapdoor": _n("Aluminium Trapdoor", "Алюминиевый люк"), "aluminium_grate": _n("Aluminium Grate", "Алюминиевая решётка"), "aluminium_catwalk": _n("Aluminium Catwalk", "Алюминиевый мостик"),
 "aluminium_bars": _n("Aluminium Bars", "Алюминиевые прутья"), "bronze_railing": _n("Bronze Railing", "Бронзовые перила"), "aluminium_railing": _n("Aluminium Railing", "Алюминиевые перила"), "bronze_ladder": _n("Bronze Ladder", "Бронзовая лестница"),
 "pallet": _n("Pallet", "Поддон"), "steel_barrel": _n("Steel Barrel", "Стальная бочка"), "cable_spool": _n("Cable Spool", "Катушка кабеля"), "radiator": _n("Radiator", "Радиатор"), "exhaust_vent": _n("Exhaust Vent", "Вытяжка"),
 "server_rack": _n("Server Rack", "Серверная стойка"), "monitor_wall": _n("Monitor Wall", "Стена мониторов"), "switchboard": _n("Switchboard", "Электрощит"), "tool_shelf": _n("Tool Shelf", "Полка с инструментами"),
 "pipe_bundle": _n("Pipe Bundle", "Связка труб"), "copper_pipe_bundle": _n("Copper Pipe Bundle", "Связка медных труб"), "chimney_bricks": _n("Chimney Bricks", "Трубный кирпич"), "aluminium_lantern": _n("Aluminium Lantern", "Алюминиевый фонарь"),
 "tungsten_lamp": _n("Tungsten Lamp", "Вольфрамовая лампа"), "red_hazard_block": _n("Red Hazard Block", "Красный сигнальный блок"), "reinforced_glass": _n("Reinforced Glass", "Армированное стекло", "Withstands explosions.", "Выдерживает взрывы."),
 "rubber_block": _n("Rubber Block", "Резиновый блок", "Bounces.", "Пружинит."), "plastic_block": _n("Plastic Block", "Пластиковый блок"), "silicon_block": _n("Silicon Block", "Кремниевый блок"), "metro_tiles": _n("Metro Tiles", "Плитка «метро»"), "chocolate_block": _n("Chocolate Block", "Шоколадный блок"),
}
_plate = lambda c: (v11.COLORS[c][0], v11.COLORS[c][1])
# masculine, plural and neuter forms are avoided: the colour goes into brackets
for c, (en, ru) in v11.COLORS.items():
    low = {"Голубая": "голубой", "Жёлтая": "жёлтый", "Лаймовая": "лаймовый", "Розовая": "розовый", "Серая": "серый", "Светло-серая": "светло-серый", "Синяя": "синий", "Зелёная": "зелёный",
           "Бирюзовая": "бирюзовый", "Белая": "белый", "Оранжевая": "оранжевый", "Пурпурная": "пурпурный", "Фиолетовая": "фиолетовый", "Коричневая": "коричневый", "Красная": "красный", "Чёрная": "чёрный"}[ru]
    DECOR |= {f"colored_bricks_{c}": _n(f"{en} Factory Bricks", f"Цветной кирпич ({low})"), f"colored_bricks_{c}_stairs": _n(f"{en} Factory Brick Stairs", f"Ступени из цветного кирпича ({low})"),
              f"colored_bricks_{c}_slab": _n(f"{en} Factory Brick Slab", f"Плита из цветного кирпича ({low})"), f"painted_plating_{c}_stairs": _n(f"{en} Plating Stairs", f"Ступени из обшивки ({low})"),
              f"painted_plating_{c}_slab": _n(f"{en} Plating Slab", f"Плита из обшивки ({low})"), f"corrugated_metal_{c}": _n(f"{en} Corrugated Metal", f"Профнастил ({low})"),
              f"neon_lamp_{c}": _n(f"{en} Neon Lamp", f"Неоновая лампа ({low})"), f"industrial_glass_{c}": _n(f"{en} Industrial Glass", f"Цветное промышленное стекло ({low})")}

ITEMS = {
 "clockwork_chainsaw": ("Clockwork Chainsaw", "Заводная бензопила", "Fells the whole tree. Sneak to cut a single log.\nWind it up with a mainspring: right click.", "Валит дерево целиком. С приседанием пилит одно бревно.\nЗаводится пружиной: правый клик."),
 "item_magnet": ("Item Magnet", "Магнит для предметов", "Pulls items within seven blocks to you. Right click: on and off.", "Притягивает к вам предметы в семи блоках. Правый клик: вкл и выкл."),
 "tungsten_pickaxe": ("Tungsten Pickaxe", "Вольфрамовая кирка", "Faster and more durable than diamond.", "Быстрее и прочнее алмазной."), "tungsten_axe": ("Tungsten Axe", "Вольфрамовый топор", "Faster and more durable than diamond.", "Быстрее и прочнее алмазного."),
 "tungsten_shovel": ("Tungsten Shovel", "Вольфрамовая лопата", "Faster and more durable than diamond.", "Быстрее и прочнее алмазной."), "tungsten_sword": ("Tungsten Sword", "Вольфрамовый меч", "Sharper and more durable than diamond.", "Острее и прочнее алмазного."),
 "tungsten_hoe": ("Tungsten Hoe", "Вольфрамовая мотыга", "Faster and more durable than diamond.", "Быстрее и прочнее алмазной."), "tungsten_helmet": ("Tungsten Helmet", "Вольфрамовый шлем", "Between diamond and netherite.", "Между алмазом и незеритом."),
 "tungsten_chestplate": ("Tungsten Chestplate", "Вольфрамовый нагрудник", "Between diamond and netherite.", "Между алмазом и незеритом."), "tungsten_leggings": ("Tungsten Leggings", "Вольфрамовые поножи", "Between diamond and netherite.", "Между алмазом и незеритом."),
 "tungsten_boots": ("Tungsten Boots", "Вольфрамовые ботинки", "Between diamond and netherite.", "Между алмазом и незеритом."),
 "raw_tungsten": ("Raw Tungsten", "Рудный вольфрам", "Too hard for a furnace: alloy smelter with coal dust, or crush it first.", "Обычная печь не справится: плавильня сплавов с угольной пылью, а лучше сначала раздробить."),
 "tungsten_ingot": ("Tungsten Ingot", "Вольфрамовый слиток", "Alloy Smelter: crushed tungsten + coal dust.", "Плавильня сплавов: дроблёный вольфрам + угольная пыль."),
 "tungsten_nugget": ("Tungsten Nugget", "Кусочек вольфрама", "A ninth of a tungsten ingot.", "Девятая часть вольфрамового слитка."), "tungsten_sheet": ("Tungsten Sheet", "Вольфрамовый лист", "Mechanical Press: tungsten ingot.", "Механический пресс: вольфрамовый слиток."),
 "tungsten_rod": ("Tungsten Rod", "Вольфрамовый стержень", "Lathe: tungsten ingot.", "Токарный станок: вольфрамовый слиток."), "tungsten_gear": ("Tungsten Gear", "Вольфрамовая шестерёнка", "Part of the strongest machines.", "Деталь самых мощных машин."),
 "crushed_tungsten": ("Crushed Tungsten", "Дроблёный вольфрам", "Crusher: tungsten ore or raw tungsten.", "Дробилка: вольфрамовая руда или рудный вольфрам."),
 "alumina": ("Alumina", "Глинозём", "Crusher: bauxite. Melts into aluminium with coal dust.", "Дробилка: боксит. С угольной пылью плавится в алюминий."),
 "aluminium_ingot": ("Aluminium Ingot", "Алюминиевый слиток", "Alloy Smelter: 2 alumina + coal dust.", "Плавильня сплавов: 2 глинозёма + угольная пыль."), "aluminium_nugget": ("Aluminium Nugget", "Кусочек алюминия", "A ninth of an aluminium ingot.", "Девятая часть алюминиевого слитка."),
 "aluminium_sheet": ("Aluminium Sheet", "Алюминиевый лист", "Mechanical Press: aluminium ingot.", "Механический пресс: алюминиевый слиток."), "aluminium_can": ("Aluminium Can", "Алюминиевая банка", "Rolling Mill: aluminium sheet. A cheap way to pack energy drinks.", "Прокатный стан: алюминиевый лист. Для энергетиков без стекла."),
 "quartz_dust": ("Quartz Dust", "Кварцевая пыль", "Millstone: quartz. Seed of new crystals.", "Жернов: кварц. Из неё растут новые кристаллы."), "stone_dust": ("Stone Dust", "Каменная пыль", "Crusher: stone. Sift it or press it.", "Дробилка: камень. Просейте или спрессуйте."),
 "lens": ("Lens", "Линза", "Polisher: glass.", "Полировальный станок: стекло."), "bearing": ("Bearing", "Подшипник", "Lathe: steel ingot.", "Токарный станок: стальной слиток."),
 "processor_chip": ("Processor Chip", "Процессор", "Assembler: circuit board, silicon, gold sheet, redstone.", "Сборочный автомат: микросхема, кремний, золотой лист, редстоун."),
 "heating_element": ("Heating Element", "Нагревательный элемент", "Part of fryers and other hot machines.", "Деталь фритюрницы и других горячих машин."), "ceramic_plate": ("Ceramic Plate", "Керамическая пластина", "Molding Press: clay ball + alumina.", "Формовочный пресс: глина + глинозём."),
 "cable": ("Cable", "Кабель", "Mechanical Loom: copper wire + rubber.", "Ткацкий станок: медный провод + резина."), "biomass": ("Biomass", "Биомасса", "Compactor: leaves, seeds or crops. Best fuel for the biofuel generator.", "Компактор: листва, семена или урожай. Лучшее топливо для биогенератора."),
 "drive_unit": ("Drive Unit", "Электропривод", "Assembler: coil, bearing, aluminium sheet, cable.", "Сборочный автомат: катушка, подшипник, алюминиевый лист, кабель."),
 "tea_leaves": ("Tea Leaves", "Чайные листья", "Millstone: ferns or any leaves.", "Жернов: папоротник или любая листва."), "roasted_grain": ("Roasted Grain", "Обжаренное зерно", "Industrial Oven: wheat.", "Промышленная печь: пшеница."),
 "tea": ("Tea", "Чай", "Tea and Coffee Machine: tea leaves, bottle, water. Heals a little.", "Чайно-кофейная машина: чайные листья, бутылка, вода. Немного лечит."),
 "berry_tea": ("Berry Tea", "Ягодный чай", "Tea and Coffee Machine: tea leaves, 2 sweet berries, bottle, water.", "Чайно-кофейная машина: чайные листья, 2 ягоды, бутылка, вода."),
 "grain_coffee": ("Grain Coffee", "Зерновой кофе", "Tea and Coffee Machine: roasted grain, bottle, water. You dig faster.", "Чайно-кофейная машина: обжаренное зерно, бутылка, вода. Ускоряет работу."),
 "latte": ("Latte", "Латте", "Tea and Coffee Machine: 3 grain coffee + milk bucket.", "Чайно-кофейная машина: 3 зерновых кофе + ведро молока."),
 "kefir": ("Kefir", "Кефир", "Fermenter: milk bucket + 3 bottles.", "Ферментатор: ведро молока + 3 бутылки."), "kvass": ("Kvass", "Квас", "Fermenter: bread, sugar, 3 bottles, water.", "Ферментатор: хлеб, сахар, 3 бутылки, вода."),
 "yogurt": ("Yogurt", "Йогурт", "Fermenter: milk bucket + 2 sweet berries.", "Ферментатор: ведро молока + 2 сладкие ягоды."), "butter": ("Butter", "Сливочное масло", "Centrifuge: milk bucket.", "Центрифуга: ведро молока."),
 "ketchup": ("Ketchup", "Кетчуп", "Candy Cooker: 2 beetroots + sugar.", "Варочный котёл: 2 свёклы + сахар."), "toast": ("Toast", "Тост", "Oven: bread. Makes two.", "Промышленная печь: хлеб. Выходит два."),
 "berry_jam": ("Berry Jam", "Ягодное варенье", "Candy Cooker: 3 sweet berries + 2 sugar.", "Варочный котёл: 3 сладкие ягоды + 2 сахара."), "jam_toast": ("Jam Toast", "Тост с вареньем", "Toast, butter and berry jam.", "Тост, масло и ягодное варенье."),
 "fried_egg": ("Fried Egg", "Яичница", "Deep Fryer: egg.", "Фритюрница: яйцо."), "chicken_nuggets": ("Chicken Nuggets", "Куриные наггетсы", "Deep Fryer: raw chicken + flour.", "Фритюрница: сырая курятина + мука."),
 "potato_chips": ("Potato Chips", "Чипсы", "Deep Fryer: potato + aluminium nugget for the bag.", "Фритюрница: картофель + кусочек алюминия на пачку."), "fish_sticks": ("Fish Sticks", "Рыбные палочки", "Deep Fryer: cod or salmon + flour.", "Фритюрница: треска или лосось + мука."),
 "sausage": ("Sausage", "Сосиска", "Candy Cooker: raw porkchop or beef.", "Варочный котёл: сырая свинина или говядина."), "hot_dog": ("Hot Dog", "Хот-дог", "Bun, sausage and ketchup.", "Булочка, сосиска и кетчуп."),
 "sandwich": ("Sandwich", "Сэндвич", "2 toasts, cheese and cooked chicken.", "2 тоста, сыр и жареная курятина."), "shawarma": ("Shawarma", "Шаурма", "Dough, cooked chicken, ketchup, carrot and kefir.", "Тесто, жареная курятина, кетчуп, морковь и кефир."),
 "sushi": ("Sushi", "Суши", "Assembler: raw salmon, dried kelp, wheat. Makes four.", "Сборочный автомат: сырой лосось, сушёная ламинария, пшеница. Выходит четыре."),
 "dumplings": ("Dumplings", "Пельмени", "Candy Cooker: dough + raw beef. Makes three.", "Варочный котёл: тесто + сырая говядина. Выходит три."), "borscht": ("Borscht", "Борщ", "Candy Cooker: 3 beetroots, potato, carrot and a bowl.", "Варочный котёл: 3 свёклы, картофель, морковь и миска."),
 "syrniki": ("Syrniki", "Сырники", "Deep Fryer: 2 cheese, egg and flour. Makes three.", "Фритюрница: 2 сыра, яйцо и мука. Выходит три."), "cupcake": ("Cupcake", "Капкейк", "Oven: dough, butter, sugar and berries. Makes two.", "Промышленная печь: тесто, масло, сахар и ягоды. Выходит два."),
}
v11.BLOCKS |= MACHINES | DECOR
v11.ITEMS |= ITEMS
v11.OTHER |= {
 "itemGroup.kinetika": ("Kinetika: Machines", "Kinetika: механизмы"), "itemGroup.kinetika.decor": ("Kinetika: Building Blocks", "Kinetika: декор"), "itemGroup.kinetika.items": ("Kinetika: Items", "Kinetika: предметы"),
 "hud.kinetika.needs_lightning": ("Waiting for lightning to strike the rod above", "Ждёт удара молнии в громоотвод сверху"), "hud.kinetika.points": ("Experience: %s", "Опыт: %s"),
 "hud.kinetika.tune": ("Melody: %s", "Мелодия: %s"), "hud.kinetika.pulse": ("A pulse every %s s", "Импульс каждые %s с"),
 "tune.kinetika.ode": ("Beethoven: Ode to Joy", "Бетховен: Ода к радости"), "tune.kinetika.elise": ("Beethoven: Für Elise", "Бетховен: К Элизе"), "tune.kinetika.korobeiniki": ("Korobeiniki", "Коробейники"),
 "tune.kinetika.bells": ("Jingle Bells", "Jingle Bells"), "tune.kinetika.star": ("Twinkle, Twinkle, Little Star", "Ты мигай, звезда ночная"),
 "message.kinetika.magnet_on": ("Magnet on", "Магнит включён"), "message.kinetika.magnet_off": ("Magnet off", "Магнит выключен"),
}
v11.ADVANCEMENTS |= {
 "aluminium": ("bronze", "aluminium_ingot", "aluminium_ingot", "task", "Light Metal", "Smelt aluminium out of bauxite", "Лёгкий металл", "Выплавьте алюминий из боксита"),
 "tungsten": ("aluminium", "tungsten_ingot", "tungsten_ingot", "goal", "Hard as Tungsten", "Smelt a tungsten ingot", "Твёрже некуда", "Выплавьте вольфрамовый слиток"),
 "tungsten_armor": ("tungsten", "tungsten_chestplate", "tungsten_chestplate", "goal", "Heavy Industry", "Craft a tungsten chestplate", "Тяжёлая промышленность", "Создайте вольфрамовый нагрудник"),
 "assembler": ("aluminium", "processor_chip", "processor_chip", "goal", "Made by Robots", "Build a processor chip in the assembler", "Сделано роботами", "Соберите процессор в сборочном автомате"),
 "tunnel_borer": ("tungsten", "tunnel_borer", "tunnel_borer", "challenge", "Metro Builder", "Craft a tunnel borer", "Метростроевец", "Создайте проходческий щит"),
 "borscht": ("soda", "borscht", "borscht", "task", "Just Like Grandma's", "Cook borscht by machine", "Как у бабушки", "Сварите борщ машиной"),
}
v11.CONNECT_TEXT |= {
 "six": ("Shafts on all six sides.", "Валы со всех шести сторон."),
 "lift": ("Shaft on the left or right of any chute in the column.", "Вал слева или справа к любому жёлобу в колонне."),
}
_c = v11._c
_l = str.split
GEN = "treadmill lightning_dynamo biofuel_generator spring_accumulator"
WORK = "lathe polisher compactor sifter crystallizer molding_press mechanical_loom painting_machine assembler cobble_generator"
FARM = "milking_machine shearing_machine animal_feeder xp_collector healing_station music_box elevator launch_pad siren"
KITCHEN = "fermenter brewing_machine deep_fryer"
STORE = "steel_vault wooden_crate fast_extractor bronze_fluid_tank oil_drum glass_fluid_pipe rain_collector"
v11.CONNECT |= (_c("sides_gen", GEN) | _c("through", "steel_flywheel quad_overdrive quad_reducer inverted_clutch glass_encased_shaft wooden_encased_shaft") | _c("cog", "bronze_cogwheel large_bronze_cogwheel")
                | _c("six", "universal_gearbox") | _c("sides", f"{WORK} {FARM} {KITCHEN} pulse_generator") | _c("back", "tunnel_borer") | _c("all", "growth_lamp") | _c("below", "tesla_coil")
                | _c("lift", "lift_chute") | _c("gear_ring", "bronze_mechanical_pump") | _c("none", STORE))
for chapter, names in {"power": GEN + " steel_flywheel", "machines": WORK, "world": "tunnel_borer growth_lamp tesla_coil " + FARM,
                       "transmission": "bronze_cogwheel large_bronze_cogwheel universal_gearbox quad_overdrive quad_reducer inverted_clutch glass_encased_shaft wooden_encased_shaft pulse_generator",
                       "logistics": "lift_chute bronze_mechanical_pump " + STORE,
                       "kitchen": KITCHEN + " tea_leaves tea berry_tea roasted_grain grain_coffee latte kefir kvass yogurt butter ketchup toast berry_jam jam_toast fried_egg chicken_nuggets potato_chips fish_sticks sausage hot_dog sandwich shawarma sushi dumplings borscht syrniki cupcake"}.items():
    v11.CHAPTERS[chapter][3].extend(_l(names))
v11.LESSONS |= {
 "metals": ("tungsten_ingot", "Aluminium and tungsten", "Алюминий и вольфрам", ["bauxite > crusher > alumina", "alumina + coal_dust > alloy_smelter > aluminium_ingot", ".", "tungsten_ore > crusher > crushed_tungsten", "crushed_tungsten + coal_dust > alloy_smelter > tungsten_ingot"],
  "Bauxite is a rusty rock that lies in large lumps in the upper half of the underground. A crusher turns it into alumina, the alloy smelter melts it into aluminium.\nTungsten ore is rare and lies deep, near the diamonds. A furnace is too cold for it: crush it and use the alloy smelter with coal dust.",
  "Боксит это рыжий камень, он лежит большими пластами в верхней половине подземелья. Дробилка делает из него глинозём, плавильня сплавов плавит глинозём в алюминий.\nВольфрамовая руда редкая и лежит глубоко, рядом с алмазами. Обычная печь для неё слишком холодная: раздробите руду и плавьте в плавильне сплавов с угольной пылью."),
 "storage": ("spring_accumulator", "Saving energy", "Запас энергии", ["water_wheel shaft inverted_clutch shaft spring_accumulator", ". . . . shaft", ". . . . crusher"],
  "A spring accumulator is a battery. While it gets no signal it winds itself up from the shaft. Switch on a lever beside it and it drives the shaft itself, three minutes when full.\nThe inverted clutch is the counterpart of the clutch: it joins the shafts only while it is powered.",
  "Пружинный аккумулятор работает как батарея. Пока сигнала нет, он заводится от вала. Включите рычаг рядом, и он сам крутит вал: полного заряда хватает на три минуты.\nОбратная муфта противоположна обычной: она соединяет валы, только пока на неё подан сигнал."),
 "farm": ("milking_machine", "Automatic farm", "Автоматическая ферма", ["shaft milking_machine shearing_machine animal_feeder", ". item_vault . .", ".", "growth_lamp shaft shaft"],
  "Machines with side shafts stand in a row and share one shaft. The feeder breeds the animals around it, the shearing machine puts wool into a neighbouring chest, the milking machine needs buckets and an animal in front of it.\nHang a growth lamp over the field and let a harvester collect the crops.",
  "Машины с боковыми валами ставьте в ряд: им хватает одного вала. Кормушка разводит животных вокруг, стригальная машина складывает шерсть в соседний сундук, доильному аппарату нужны вёдра и животное перед ним.\nНад грядками повесьте фитолампу, а урожай пусть собирает комбайн."),
 "lift": ("elevator", "Up and down", "Вверх и вниз", ["elevator . item_vault", ". . lift_chute", ". . lift_chute shaft", "elevator shaft item_vault"],
  "Elevators stand exactly above each other. Give each of them a shaft, then jump to ride up and sneak to ride down.\nFor items there is the lift chute: a column of them carries everything from the chest below to the chest above. One shaft is enough for the whole column.",
  "Лифты ставьте точно друг над другом. К каждому подведите вал, и тогда прыжок поднимает, а приседание опускает.\nДля предметов есть подъёмный жёлоб: колонна таких желобов поднимает всё из нижнего сундука в верхний. На всю колонну хватает одного вала."),
}
