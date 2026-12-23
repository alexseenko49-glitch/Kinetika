"""Version 1.1: names and descriptions of the new blocks and items, and the handbook."""
COLORS = {"white": ("White", "Белая"), "orange": ("Orange", "Оранжевая"), "magenta": ("Magenta", "Пурпурная"), "light_blue": ("Light Blue", "Голубая"),
          "yellow": ("Yellow", "Жёлтая"), "lime": ("Lime", "Лаймовая"), "pink": ("Pink", "Розовая"), "gray": ("Gray", "Серая"), "light_gray": ("Light Gray", "Светло-серая"),
          "cyan": ("Cyan", "Бирюзовая"), "purple": ("Purple", "Фиолетовая"), "blue": ("Blue", "Синяя"), "brown": ("Brown", "Коричневая"), "green": ("Green", "Зелёная"),
          "red": ("Red", "Красная"), "black": ("Black", "Чёрная")}
_n = lambda en, ru: (en, ru, None, None)
MACHINES = {
 "steel_cogwheel": ("Steel Cogwheel", "Стальная шестерня", "Works like the wooden cogwheel and meshes with it.", "Работает как деревянная шестерня и сцепляется с ней."),
 "large_steel_cogwheel": ("Large Steel Cogwheel", "Большая стальная шестерня", "Works like the large wooden cogwheel and meshes with it.", "Работает как большая деревянная шестерня и сцепляется с ней."),
 "curved_shaft": ("Curved Shaft", "Закруглённый вал", "Leads rotation around a corner, for example from below to the right.\nJoins the shafts beside it by itself. The wrench changes the bend.", "Ведёт вращение за угол, например снизу направо.\nСам соединяет соседние валы. Ключ меняет изгиб."),
 "bronze_curved_shaft": ("Bronze Curved Shaft", "Бронзовый закруглённый вал", "Leads rotation around a corner, for example from below to the right.\nThe wrench changes the bend.", "Ведёт вращение за угол, например снизу направо.\nКлюч меняет изгиб."),
 "copper_encased_shaft": ("Copper Encased Shaft", "Вал в медном корпусе", "A shaft that fits into walls.", "Вал, который можно встроить в стену."),
 "steel_encased_shaft": ("Steel Encased Shaft", "Вал в стальном корпусе", "A shaft that fits into walls.", "Вал, который можно встроить в стену."),
 "solar_panel": ("Solar Panel", "Солнечная панель", "Turns at 16 RPM by day, at half speed in rain.\nMakes nothing at night, but saves a quarter of the day's\nenergy and gives it out in the dark.", "Днём крутит 16 об/мин, в дождь вдвое медленнее.\nНочью не вырабатывает, но хранит четверть\nдневного заряда и отдаёт её в темноте."),
 "bronze_solar_panel": ("Bronze Solar Panel", "Бронзовая солнечная панель", "Like the solar panel, but 32 RPM by day.", "Как солнечная панель, но днём 32 об/мин."),
 "steel_solar_panel": ("Steel Solar Panel", "Стальная солнечная панель", "The best panel: 64 RPM by day.", "Лучшая панель: днём 64 об/мин."),
 "oil_refinery": ("Oil Refinery", "Нефте-Генератор", "Cleans crude oil into refined oil. Now and then leaves coal dust.\nPasses the oil on to a diesel machine beside it.", "Очищает сырую нефть. Иногда оставляет угольную пыль.\nСам передаёт очищенную нефть дизельной машине рядом."),
 "diesel_machine": ("Diesel Machine", "Дизельная машина", "Makes diesel out of refined oil. Take it with a bucket, a canister\nor a pipe. Fills a diesel generator beside it by itself.", "Делает дизель из очищенной нефти. Забирайте ведром,\nканистрой или трубой. Сама заправляет генератор рядом."),
 "diesel_generator": ("Diesel Generator", "Дизельный генератор", "128 RPM, the strongest engine. Right click with a diesel canister\nor bucket. A canister lasts ten minutes. Redstone stops it.", "128 об/мин, самый мощный. ПКМ канистрой или ведром дизеля.\nКанистры хватает на десять минут. Редстоун останавливает."),
 "fluid_mixer": ("Fluid Mixer", "Смешиватель жидкостей", "Makes juices, sodas and cocoa. Put the ingredients in\nand take the bottles out. Some juices need water.", "Делает соки, газировку и какао. Положите ингредиенты\nи заберите бутылки. Для части соков нужна вода."),
 "carbonator": ("Carbonator", "Машина газирования", "Turns water bottles into carbonated water.", "Газирует воду: положите пузырёк воды."),
 "industrial_oven": ("Industrial Oven", "Промышленная печь", "Bakes pizza, buns, donuts and more without fuel.", "Печёт пиццу, булочки, пончики и другое без топлива."),
 "candy_cooker": ("Candy Cooker", "Варочный котёл", "Boils jelly, caramel, chocolate, marshmallow and cheese.", "Варит желе, карамель, шоколад, маршмеллоу и сыр."),
 "freezer": ("Freezer", "Морозильная машина", "Makes ice cream out of milk, sugar and snowballs.", "Делает мороженое из молока, сахара и снежков."),
 "express_conveyor": ("Express Conveyor", "Экспресс-конвейер", "Four times as fast as the plain conveyor.", "Вчетверо быстрее обычного конвейера."),
 "incinerator": ("Incinerator", "Мусоросжигатель", "Destroys every item that is put in or falls on it.", "Уничтожает всё, что в него положили или уронили сверху."),
 "steel_fluid_tank": ("Steel Tank", "Стальной бак", "Holds 64 buckets. Stacked tanks fill from the bottom.", "Вмещает 64 ведра. Поставленные друг на друга заполняются снизу."),
}
DECOR = {
 "copper_plating": _n("Copper Plating", "Медная обшивка"), "copper_plating_stairs": _n("Copper Plating Stairs", "Ступени из медной обшивки"), "copper_plating_slab": _n("Copper Plating Slab", "Плита из медной обшивки"),
 "tin_tiles": _n("Tin Tiles", "Оловянная плитка"), "tin_tile_stairs": _n("Tin Tile Stairs", "Ступени из оловянной плитки"), "tin_tile_slab": _n("Tin Tile Slab", "Плита из оловянной плитки"),
 "hazard_stairs": _n("Hazard Stairs", "Ступени с предупреждающей разметкой"), "hazard_slab": _n("Hazard Slab", "Плита с предупреждающей разметкой"),
 "factory_brick_stairs": _n("Factory Brick Stairs", "Ступени из заводского кирпича"), "factory_brick_slab": _n("Factory Brick Slab", "Плита из заводского кирпича"), "factory_brick_wall": _n("Factory Brick Wall", "Ограда из заводского кирпича"),
 "dark_factory_bricks": _n("Dark Factory Bricks", "Тёмный заводской кирпич"), "dark_factory_brick_stairs": _n("Dark Factory Brick Stairs", "Ступени из тёмного кирпича"), "dark_factory_brick_slab": _n("Dark Factory Brick Slab", "Плита из тёмного кирпича"), "dark_factory_brick_wall": _n("Dark Factory Brick Wall", "Ограда из тёмного кирпича"),
 "kitchen_tiles": _n("Kitchen Tiles", "Кухонная плитка"), "kitchen_tile_stairs": _n("Kitchen Tile Stairs", "Ступени из кухонной плитки"), "kitchen_tile_slab": _n("Kitchen Tile Slab", "Плита из кухонной плитки"), "checkered_tiles": _n("Checkered Tiles", "Шахматная плитка"),
 "reinforced_concrete": ("Reinforced Concrete", "Железобетон", "Withstands explosions like obsidian.", "Выдерживает взрывы, как обсидиан."), "reinforced_concrete_stairs": _n("Reinforced Concrete Stairs", "Ступени из железобетона"), "reinforced_concrete_slab": _n("Reinforced Concrete Slab", "Плита из железобетона"),
 "asphalt": ("Asphalt", "Асфальт", "Walking on it is a little faster.", "Ходить по нему немного быстрее."), "asphalt_slab": _n("Asphalt Slab", "Асфальтовая плита"),
 "steel_beam": _n("Steel Beam", "Стальная балка"), "steel_truss": _n("Steel Truss", "Стальная ферма"), "bronze_pillar": _n("Bronze Pillar", "Бронзовая колонна"), "vent_block": _n("Vent", "Вентиляция"), "control_panel": _n("Control Panel", "Пульт управления"),
 "steel_framed_glass": _n("Steel Framed Glass", "Стекло в стальной раме"), "industrial_glass_pane": _n("Industrial Glass Pane", "Панель промышленного стекла"), "framed_bronze_glass_pane": _n("Bronze Framed Glass Pane", "Стеклянная панель в бронзовой раме"),
 "bronze_grate": _n("Bronze Grate", "Бронзовая решётка"), "bronze_catwalk": _n("Bronze Catwalk", "Бронзовый мостик"), "bronze_bars": _n("Bronze Bars", "Бронзовые прутья"), "steel_ladder": _n("Steel Ladder", "Стальная лестница"), "steel_railing": _n("Steel Railing", "Стальные перила"),
 "steel_door": _n("Steel Door", "Стальная дверь"), "steel_trapdoor": _n("Steel Trapdoor", "Стальной люк"), "bronze_door": _n("Bronze Door", "Бронзовая дверь"), "bronze_trapdoor": _n("Bronze Trapdoor", "Бронзовый люк"),
 "warning_lamp": _n("Warning Lamp", "Сигнальная лампа"), "cool_lamp": _n("Cool Lamp", "Лампа холодного света"), "bronze_lantern": _n("Bronze Lantern", "Бронзовый фонарь"),
 "jelly_block": ("Jelly Block", "Блок желе", "Bouncy!", "Пружинит!"), "sugar_block": _n("Block of Sugar", "Блок сахара"), "flour_sack": _n("Flour Sack", "Мешок муки"), "soda_crate": _n("Soda Crate", "Ящик газировки"),
 "coal_dust_block": ("Block of Coal Dust", "Блок угольной пыли", "Burns as long as a block of coal.", "Горит столько же, сколько блок угля."),
} | {f"painted_plating_{c}": _n(f"{en} Painted Plating", f"{ru} крашеная обшивка") for c, (en, ru) in COLORS.items()}
BLOCKS = MACHINES | DECOR
ITEMS = {
 "crude_oil_bucket": ("Crude Oil Bucket", "Ведро сырой нефти", "Very rare little oil lakes lie in caves.\nPour it into the oil refinery.", "Очень редкие нефтяные озёрца прячутся в пещерах.\nВылейте в Нефте-Генератор."),
 "refined_oil_bucket": ("Refined Oil Bucket", "Ведро очищенной нефти", "From the oil refinery. Pour it into the diesel machine.", "Из Нефте-Генератора. Вылейте в дизельную машину."),
 "diesel_bucket": ("Diesel Bucket", "Ведро дизеля", "From the diesel machine. Fuel for the diesel generator.", "Из дизельной машины. Топливо для дизельного генератора."),
 "canister": ("Canister", "Канистра", "Right click a diesel machine or tank: takes two buckets of diesel.", "ПКМ по дизельной машине или баку: набирает два ведра дизеля."),
 "diesel_canister": ("Diesel Canister", "Канистра дизеля", "Right click a diesel generator to fill it: ten minutes of work.", "ПКМ по дизельному генератору: заправка на десять минут."),
 "blueprint_guide": ("Blueprint Guide", "Чертёж-гайд", "Right click: how to connect everything and what each thing does.", "ПКМ: как всё подключать и что делает каждый предмет."),
 "silicon": ("Silicon", "Кремний", "Furnace: nether quartz. Alloy Smelter: sand + coal dust.", "Печь: кварц. Сплавная печь: песок + угольная пыль."),
 "solar_cell": ("Solar Cell", "Солнечный элемент", "The heart of every solar panel.", "Сердце любой солнечной панели."),
 "circuit_board": ("Circuit Board", "Печатная плата", "For better solar panels and kitchen machines.", "Для хороших солнечных панелей и кухонных машин."),
 "copper_coil": ("Copper Coil", "Медная катушка", "For the diesel generator and kitchen machines.", "Для дизельного генератора и кухонных машин."),
 "fuel_injector": ("Fuel Injector", "Форсунка", "For machines that work with oil and diesel.", "Для машин, работающих с нефтью и дизелем."),
 "rubber": ("Rubber", "Резина", "Mixer: coal dust + a quarter bucket of crude oil.", "Миксер: угольная пыль + четверть ведра сырой нефти."),
 "plastic": ("Plastic", "Пластик", "Mixer: coal dust + a quarter bucket of refined oil.", "Миксер: угольная пыль + четверть ведра очищенной нефти."),
 "carbonated_water": ("Carbonated Water", "Газированная вода", "Carbonator: water bottle. The base of every soda.", "Машина газирования: пузырёк воды. Основа любой газировки."),
 "sweet_soda": ("Sweet Soda", "Сладкая газировка", "Fluid Mixer: carbonated water, sugar, 2 black dyes and jelly.\nMakes you faster.", "Смешиватель: газированная вода, сахар, 2 чёрных красителя\nи желе. Ускоряет."),
 "apple_juice": ("Apple Juice", "Яблочный сок", "Fluid Mixer: 2 apples + glass bottle.", "Смешиватель: 2 яблока + пузырёк."),
 "berry_juice": ("Berry Juice", "Ягодный сок", "Fluid Mixer: 4 sweet berries + glass bottle + water.", "Смешиватель: 4 сладкие ягоды + пузырёк + вода."),
 "melon_juice": ("Melon Juice", "Арбузный сок", "Fluid Mixer: 4 melon slices + glass bottle.", "Смешиватель: 4 ломтика арбуза + пузырёк."),
 "carrot_juice": ("Carrot Juice", "Морковный сок", "Fluid Mixer: 3 carrots + glass bottle + water.\nGood for the eyes.", "Смешиватель: 3 моркови + пузырёк + вода.\nПолезен для зрения."),
 "berry_soda": ("Berry Soda", "Ягодная газировка", "Fluid Mixer: carbonated water, sugar and 3 sweet berries.\nMakes you jump higher.", "Смешиватель: газированная вода, сахар и 3 сладкие ягоды.\nПрыжки выше."),
 "honey_soda": ("Honey Soda", "Медовая газировка", "Fluid Mixer: carbonated water + honey bottle.\nHeals a little.", "Смешиватель: газированная вода + бутылочка мёда.\nНемного лечит."),
 "energy_drink": ("Energy Drink", "Энергетик", "Fluid Mixer: carbonated water, 2 sugar, glowstone and redstone dust.\nSpeed and haste.", "Смешиватель: газированная вода, 2 сахара, светопыль и редстоун.\nСкорость и спешка."),
 "cocoa": ("Cocoa", "Какао", "Fluid Mixer: milk bucket, 2 cocoa beans and 3 glass bottles.\nToughens you up.", "Смешиватель: ведро молока, 2 какао-боба и 3 пузырька.\nДелает крепче."),
 "milkshake": ("Milkshake", "Молочный коктейль", "Fluid Mixer: milk bucket, ice cream and 3 glass bottles.", "Смешиватель: ведро молока, мороженое и 3 пузырька."),
 "gelatin": ("Gelatin", "Желатин", "Candy Cooker: bone.", "Варочный котёл: кость."),
 "jelly": ("Jelly", "Желе", "Candy Cooker: gelatin, sugar and sweet berries. Goes into sweet soda.", "Варочный котёл: желатин, сахар и сладкие ягоды.\nНужно для сладкой газировки."),
 "caramel": ("Caramel", "Карамель", "Candy Cooker: 4 sugar.", "Варочный котёл: 4 сахара."),
 "cocoa_powder": ("Cocoa Powder", "Какао-порошок", "Millstone: cocoa beans.", "Жернов: какао-бобы."),
 "chocolate_bar": ("Chocolate Bar", "Плитка шоколада", "Candy Cooker: 2 cocoa powder, sugar and a milk bucket.", "Варочный котёл: 2 какао-порошка, сахар и ведро молока."),
 "marshmallow": ("Marshmallow", "Маршмеллоу", "Candy Cooker: gelatin + 2 sugar.", "Варочный котёл: желатин + 2 сахара."),
 "lollipop": ("Lollipop", "Леденец", "Craft it from caramel, a stick and red dye.", "Собирается из карамели, палки и красного красителя."),
 "ice_cream": ("Ice Cream", "Мороженое", "Freezer: milk bucket, sugar and 2 snowballs.", "Морозильная машина: ведро молока, сахар и 2 снежка."),
 "chocolate_ice_cream": ("Chocolate Ice Cream", "Шоколадное мороженое", "Freezer: ice cream ingredients + cocoa powder.", "Морозильная машина: всё для мороженого + какао-порошок."),
 "berry_ice_cream": ("Berry Ice Cream", "Ягодное мороженое", "Freezer: ice cream ingredients + 2 sweet berries.", "Морозильная машина: всё для мороженого + 2 сладкие ягоды."),
 "cheese": ("Cheese", "Сыр", "Candy Cooker: milk bucket.", "Варочный котёл: ведро молока."),
 "donut": ("Donut", "Пончик", "Oven: dough, sugar and sweet berries.", "Промышленная печь: тесто, сахар и сладкие ягоды."),
 "croissant": ("Croissant", "Круассан", "Oven: 2 dough + egg.", "Промышленная печь: 2 теста + яйцо."),
 "waffle": ("Waffle", "Вафля", "Oven: 2 flour, egg and sugar.", "Промышленная печь: 2 муки, яйцо и сахар."),
 "pancakes": ("Pancakes", "Блинчики", "Oven: 3 flour, egg and a milk bucket.", "Промышленная печь: 3 муки, яйцо и ведро молока."),
 "burger_bun": ("Burger Bun", "Булочка для бургера", "Oven: dough + wheat seeds.", "Промышленная печь: тесто + семена пшеницы."),
 "burger": ("Burger", "Бургер", "Bun, cooked beef, cheese and dried kelp. Very filling.", "Булочка, жареная говядина, сыр и сушёная ламинария.\nОчень сытный."),
 "french_fries": ("French Fries", "Картошка фри", "Oven: 2 potatoes.", "Промышленная печь: 2 картофелины."),
 "pizza": ("Pizza", "Пицца", "Oven: dough, cheese and beetroot. Makes three slices.", "Промышленная печь: тесто, сыр и свёкла. Выходит три куска."),
}
# older things that had no description; the handbook explains all of them
EXTRA = {
 "deepslate_tin_ore": ("Tin ore from the deep. Give it to a crusher.", "Оловянная руда с глубины. Лучше всего её дробить."), "raw_tin": ("Dropped by tin ore. Smelt or mill it.", "Выпадает из оловянной руды. Переплавьте или смелите."),
 "tin_ingot": ("Needed for bronze and machine parts.", "Нужен для бронзы и деталей машин."), "tin_nugget": ("A ninth of a tin ingot. Also makes tuff alloy.", "Девятая часть слитка. Годится и для туфового сплава."),
 "bronze_nugget": ("A ninth of a bronze ingot.", "Девятая часть бронзового слитка."), "steel_nugget": ("A ninth of a steel ingot.", "Девятая часть стального слитка."),
 "small_gear": ("Part of simple machines.", "Деталь простых механизмов."), "bronze_gear": ("Part of precise machines.", "Деталь точных механизмов."), "steel_gear": ("Part of heavy machines.", "Деталь тяжёлых машин."),
 "propeller": ("Part of the mechanical fan.", "Деталь вентилятора."), "saw_blade": ("Part of the mechanical saw.", "Деталь механической пилы."), "drill_head": ("Part of drills.", "Деталь буров."),
 "conveyor_belt": ("Part of conveyors. Made of leather, kelp or rubber.", "Деталь конвейеров. Из кожи, ламинарии или резины."), "engine_piston": ("Part of steam and diesel engines.", "Деталь парового и дизельного двигателей."),
 "precision_mechanism": ("Heart of the clockwork drill.", "Сердце заводного бура."),
}
OTHER = {
 "block.kinetika.crude_oil": ("Crude Oil", "Сырая нефть"), "block.kinetika.refined_oil": ("Refined Oil", "Очищенная нефть"), "block.kinetika.diesel": ("Diesel", "Дизель"),
 "hud.kinetika.tank_in": ("In: ", "Вход: "), "hud.kinetika.tank_out": ("Out: ", "Выход: "),
 "hud.kinetika.time_left": ("Fuel for %s min %s s", "Топлива на %s мин %s с"),
 "hud.kinetika.solar_charge": ("Night charge: %s%%", "Заряд на ночь: %s%%"),
 "hud.kinetika.needs_sun": ("Needs daylight and open sky", "Нужны день и открытое небо"),
 "guide.kinetika.title": ("Kinetika: blueprint guide", "Kinetika: чертёж-гайд"),
 "guide.kinetika.connect": ("How to connect", "Как подключить"), "guide.kinetika.recipe": ("Recipe %s of %s", "Рецепт %s из %s"), "guide.kinetika.no_recipe": ("Cannot be crafted", "Не создаётся"),
 "guide.kinetika.used_in": ("Used in:", "Нужен для:"), "guide.kinetika.decor": ("Decorative building block. Needs no rotation.", "Декоративный блок для построек. Вращение не нужно."),
 "guide.kinetika.kind.crafting": ("Crafting table", "Верстак"), "guide.kinetika.kind.smelting": ("Furnace", "Печь"), "guide.kinetika.kind.stonecutting": ("Stonecutter", "Камнерез"),
 "guide.kinetika.kind.fluid": ("Fluid", "Жидкость"), "guide.kinetika.kind.world": ("Found in caves", "Найти в пещерах"),
 "guide.kinetika.time": ("%s s at 64 RPM", "%s с при 64 об/мин"), "guide.kinetika.chance": ("%s%%", "%s%%"), "guide.kinetika.water": ("+ %s mB: %s", "+ %s mB: %s"),
}
ADVANCEMENTS = {
 "solar": ("hand_crank", "solar_panel", "solar_panel", "task", "Here Comes the Sun", "Craft a solar panel", "Солнце в розетке", "Создайте солнечную панель"),
 "crude_oil": ("bronze", "crude_oil_bucket", "crude_oil_bucket", "goal", "Black Gold", "Find a crude oil lake and fill a bucket", "Чёрное золото", "Найдите озеро сырой нефти и наберите ведро"),
 "diesel": ("crude_oil", "diesel_canister", "diesel_canister", "goal", "Fill It Up", "Fill a canister with diesel", "Полный бак", "Наполните канистру дизелем"),
 "soda": ("millstone", "sweet_soda", "sweet_soda", "task", "Pssst!", "Mix a sweet soda", "Пшшш!", "Смешайте сладкую газировку"),
 "burger": ("soda", "burger", "burger", "challenge", "Fast Food", "Make a burger entirely by machine power", "Фастфуд", "Соберите бургер из продуктов своих машин"),
}

# ---------------------------------------------------------------- handbook
CONNECT_TEXT = {
 "through": ("The shaft runs straight through, in at one end and out at the other.", "Вал проходит насквозь: с одного конца вошёл, с другого вышел."),
 "cog": ("Teeth to teeth with other cogwheels, or a shaft through the middle.", "Зубьями к другой шестерне или валом через середину."),
 "sides": ("Shaft on the left or right side (seen from the front). Machines in a row pass rotation on.", "Вал слева или справа, если смотреть спереди. Машины в ряду передают вращение друг другу."),
 "below": ("Shaft from below.", "Вал подводится снизу."), "back": ("Shaft at the back, the working side points forward.", "Вал сзади, рабочая сторона смотрит вперёд."),
 "front": ("Generator: the shaft comes out of the front.", "Генератор: вал выходит спереди."), "back_gen": ("Generator: its shaft leaves at the back, where it is attached.", "Генератор: вал выходит сзади, со стороны крепления."),
 "sides_gen": ("Generator: shafts come out on the left and on the right.", "Генератор: валы выходят слева и справа."),
 "wheel_gen": ("Generator: the shaft goes through its middle.", "Генератор: вал проходит через середину."),
 "solar": ("Shaft from below. Panels side by side share one shaft.", "Вал снизу. Панелям, стоящим рядом, хватает одного общего вала."),
 "four": ("Shafts on four sides, the two closed sides have no hole.", "Валы с четырёх сторон; две стороны без отверстий закрыты."),
 "bend": ("Two shafts on sides that meet at a corner.", "Два вала на соседних сторонах, сходящихся углом."), "chain": ("Shaft through the middle; put chain drives side by side.", "Вал через середину; ставьте цепные передачи вплотную."),
 "all": ("Shaft on any side.", "Вал с любой стороны."), "gear_ring": ("Put a cogwheel beside it: it has teeth of its own, no shaft.", "Поставьте рядом шестерню: у него свои зубья, вал не нужен."),
 "belt": ("Shaft from the side into any tile of the row.", "Вал сбоку в любую плитку ряда."), "none": ("Needs no rotation.", "Вращение не нужно."),
}
_c = lambda kind, names: {n: kind for n in names.split()}
CONNECT = (_c("through", "shaft encased_shaft bronze_encased_shaft copper_encased_shaft steel_encased_shaft clutch reverser overdrive reducer flywheel kinetic_sensor")
 | _c("cog", "cogwheel large_cogwheel steel_cogwheel large_steel_cogwheel") | _c("four", "gearbox") | _c("bend", "curved_shaft bronze_curved_shaft") | _c("chain", "chain_drive")
 | _c("sides", "speed_gauge stress_gauge crusher mechanical_press mechanical_mixer alloy_smelter rolling_mill mechanical_harvester auto_fisher ejector oil_refinery diesel_machine fluid_mixer carbonator industrial_oven candy_cooker freezer")
 | _c("sides_gen", "steam_engine thermal_engine diesel_generator") | _c("back_gen", "hand_crank windmill") | _c("wheel_gen", "water_wheel") | _c("front", "spring_motor creative_motor") | _c("solar", "solar_panel bronze_solar_panel steel_solar_panel")
 | _c("below", "millstone centrifuge sprinkler winding_station") | _c("back", "mechanical_saw mechanical_drill mechanical_fan mechanical_placer mechanical_magnet blade_rotor")
 | _c("belt", "conveyor fast_conveyor express_conveyor") | _c("gear_ring", "mechanical_pump") | _c("all", "kinetic_lamp")
 | _c("none", "basin depot splitter chute filter_chute extractor item_vault incinerator fluid_pipe fluid_tank steel_fluid_tank"))
# id: (icon, en, ru, [members])
_l = str.split
CHAPTERS = {
 "power": ("solar_panel", "Generators", "Генераторы", _l("hand_crank water_wheel windmill solar_panel bronze_solar_panel steel_solar_panel thermal_engine spring_motor steam_engine diesel_generator creative_motor")),
 "transmission": ("cogwheel", "Transmission", "Передача", _l("shaft cogwheel large_cogwheel steel_cogwheel large_steel_cogwheel curved_shaft bronze_curved_shaft gearbox chain_drive encased_shaft copper_encased_shaft bronze_encased_shaft steel_encased_shaft clutch reverser overdrive reducer flywheel speed_gauge stress_gauge kinetic_sensor kinetic_lamp")),
 "machines": ("crusher", "Processing", "Обработка", _l("millstone crusher mechanical_press depot mechanical_mixer basin alloy_smelter rolling_mill centrifuge winding_station")),
 "world": ("mechanical_drill", "Work in the world", "Работа в мире", _l("mechanical_drill mechanical_saw mechanical_placer mechanical_harvester mechanical_fan mechanical_magnet blade_rotor sprinkler auto_fisher")),
 "logistics": ("conveyor", "Items and fluids", "Предметы и жидкости", _l("conveyor fast_conveyor express_conveyor extractor splitter chute filter_chute item_vault ejector incinerator fluid_pipe mechanical_pump fluid_tank steel_fluid_tank")),
 "oil": ("diesel_canister", "Oil and diesel", "Нефть и дизель", _l("crude_oil_bucket oil_refinery refined_oil_bucket diesel_machine diesel_bucket canister diesel_canister diesel_generator rubber plastic fuel_injector")),
 "kitchen": ("sweet_soda", "Kitchen", "Кухня", _l("carbonator fluid_mixer candy_cooker industrial_oven freezer carbonated_water sweet_soda apple_juice berry_juice melon_juice carrot_juice berry_soda honey_soda energy_drink cocoa milkshake gelatin jelly caramel cocoa_powder chocolate_bar marshmallow lollipop ice_cream chocolate_ice_cream berry_ice_cream cheese wheat_flour dough donut croissant waffle pancakes burger_bun burger french_fries pizza")),
 "parts": ("bronze_gear", "Materials and tools", "Материалы и инструменты", None),  # every other item
 "decor": ("steel_plating", "Building blocks", "Декор", None),  # every other block
}
# id: (icon, en, ru, scheme, text en, text ru). Scheme: rows of ids, '.' empty, '>' arrow, '+' plus, 'v' and '^' arrows
LESSONS = {
 "start": ("tuff_alloy", "First steps", "Первые шаги", ["minecraft:tuff + minecraft:iron_nugget > tuff_alloy", "tuff_alloy > shaft + cogwheel", ".", "millstone", "hand_crank"],
  "Everything runs on rotation. Craft tuff alloy, then shafts, a cogwheel, a tuff casing and a hand crank.\nPlace a millstone one block above the ground and fix the crank to its underside. Put ore into the millstone and hold right click on the crank: you get more metal than from a furnace.",
  "Всё работает от вращения. Сделайте туфовый сплав, из него валы, шестерню, туфовый корпус и ручную рукоять.\nПоставьте жернов на блок выше земли и прикрепите рукоять к нему снизу. Положите в жернов руду и удерживайте ПКМ на рукояти: металла выйдет больше, чем из печи."),
 "rotation": ("large_cogwheel", "Shafts and gears", "Валы и шестерни", ["water_wheel shaft shaft gearbox shaft crusher", ". . . shaft . .", ". . . millstone . ."],
  "A shaft carries rotation straight on. A gearbox splits it to four sides.\nTwo small cogwheels side by side turn in opposite directions at the same speed. A small cogwheel diagonally next to a large one turns twice as fast, the other way round twice as slow.\nIf two shafts that turn differently meet, the network jams.",
  "Вал передаёт вращение по прямой. Редуктор раздаёт его на четыре стороны.\nДве малые шестерни рядом крутятся навстречу с одной скоростью. Малая по диагонали от большой крутится вдвое быстрее, большая от малой — вдвое медленнее.\nЕсли соединить валы, которые крутятся по-разному, сеть заклинит."),
 "curve": ("curved_shaft", "Around the corner", "Вращение за угол", ["curved_shaft shaft crusher", "shaft . .", "creative_motor . ."],
  "The curved shaft joins two shafts at a right angle: from below to the right, from the left to the back and so on.\nPlace the straight shafts first, then the curved one between them: it finds both by itself. The wrench turns it to the next bend.",
  "Закруглённый вал соединяет два вала под прямым углом: снизу направо, слева назад и так далее.\nСначала поставьте прямые валы, потом закруглённый между ними: он сам найдёт оба. Гаечный ключ переключает изгиб."),
 "stress": ("stress_gauge", "Power and overload", "Мощность и перегрузка", ["windmill shaft stress_gauge mechanical_press", "windmill shaft flywheel crusher"],
  "Each generator provides some load units (SU) per RPM, each machine uses some. If the machines need more than there is, everything stops.\nAdd generators to the same shaft, slow the network down, or use a flywheel for short peaks. Hold a wrench and look at any part: you see speed, load and the reason why it stands still.",
  "Каждый генератор даёт единицы нагрузки (ЕН) на каждый об/мин, каждая машина их тратит. Если машинам нужно больше, всё останавливается.\nДобавьте генераторов на тот же вал, замедлите сеть или поставьте маховик на короткие пики. Возьмите гаечный ключ и посмотрите на механизм: видны скорость, нагрузка и причина остановки."),
 "solar": ("solar_panel", "Solar panels", "Солнечные панели", ["solar_panel solar_panel solar_panel", "shaft . .", "curved_shaft shaft crusher"],
  "Put panels side by side under open sky, with one shaft below any of them. They work by day, at half speed in rain.\nAt night they make nothing, but a quarter of the day's energy is saved: the shaft keeps turning at a quarter of the speed until the charge runs out.",
  "Поставьте панели вплотную под открытым небом и подведите один вал снизу к любой из них. Днём они работают, в дождь вполсилы.\nНочью они ничего не вырабатывают, но четверть дневного заряда сохраняется: вал крутится на четверти скорости, пока заряд не кончится."),
 "oil": ("crude_oil_bucket", "From oil to diesel", "От нефти до дизеля", ["crude_oil_bucket > oil_refinery diesel_machine diesel_generator", "canister > diesel_machine > diesel_canister", "diesel_canister > diesel_generator"],
  "1. Very rarely caves hold a small lake of crude oil. Take a bucket.\n2. Pour it into the oil refinery: refined oil comes out.\n3. The diesel machine turns refined oil into diesel.\n4. Right click it with a canister or bucket, then right click the diesel generator.\nRefinery, diesel machine and generator side by side pass the liquid on by themselves. The first two need rotation, for example from solar panels.",
  "1. Очень редко в пещерах встречаются озёрца сырой нефти. Наберите ведро.\n2. Вылейте в Нефте-Генератор: получится очищенная нефть.\n3. Дизельная машина делает из неё дизель.\n4. ПКМ по ней канистрой или ведром, затем ПКМ по дизельному генератору.\nПоставьте все три вплотную, и жидкость пойдёт сама. Первым двум нужно вращение, например от солнечных панелей."),
 "soda": ("sweet_soda", "Soda and juice", "Газировка и соки", ["minecraft:potion > carbonator > carbonated_water", "carbonated_water + minecraft:sugar + minecraft:black_dye + jelly", "v", "fluid_mixer > sweet_soda", "minecraft:milk_bucket + minecraft:cocoa_beans > fluid_mixer > cocoa"],
  "Put a water bottle into the carbonator, then carbonated water, sugar, two black dyes and jelly into the fluid mixer: sweet soda!\nJelly is boiled in the candy cooker. Apples and a glass bottle make juice, milk, cocoa beans and bottles make cocoa.\nRight click with an item to put it in, with an empty hand to take the result.",
  "Положите пузырёк воды в машину газирования. Потом газированную воду, сахар, два чёрных красителя и желе — в смешиватель: выйдет сладкая газировка!\nЖеле варится в варочном котле. Из яблок и пузырька получается сок, из молока, какао-бобов и пузырьков — какао.\nПКМ предметом — положить, пустой рукой — забрать готовое."),
 "line": ("conveyor", "Assembly line", "Поточная линия", [". . mechanical_press . .", ". . . . .", "extractor conveyor depot extractor item_vault"],
  "An extractor pulls items out of the container behind it. Conveyors carry them; a single shaft from the side drives the whole row.\nThe press works on the depot two blocks below it (leave one block free), the mixer in the same way on a basin. A second extractor takes the result away.",
  "Экстрактор вытягивает предметы из хранилища позади него. Конвейеры везут их; на весь ряд хватает одного вала сбоку.\nПресс работает по подставке двумя блоками ниже (между ними один пустой блок), миксер так же — по чану. Второй экстрактор забирает готовое."),
 "fluids": ("mechanical_pump", "Pipes and pumps", "Трубы и насосы", [". cogwheel .", "fluid_pipe mechanical_pump fluid_pipe fluid_tank", "minecraft:water_bucket . . ."],
  "The pump moves liquid the way its arrow points and is driven by a cogwheel beside it.\nAn open pipe end in a water source never runs dry. In lava or crude oil it uses the lake up block by block. Tanks on top of each other fill from the bottom.",
  "Насос качает жидкость по стрелке, его крутит шестерня сбоку.\nОткрытый конец трубы в источнике воды не иссякает. Лаву и сырую нефть он вычерпывает блок за блоком. Баки друг на друге заполняются снизу."),
}
CHAPTER_LESSONS = ("lessons", "Connecting", "Подключение")
