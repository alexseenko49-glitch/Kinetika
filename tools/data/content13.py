"""Version 1.3, chemistry: all 118 elements, 28 blocks, 32 compounds and supplies."""
import content11 as v11
from elements import TABLE

BLOCKS = {
 "chemical_reactor": ("Chemical Reactor", "Химический реактор", "Joins elements into compounds: acids, salts, alloys, magnets.\nSome reactions need water.", "Соединяет элементы в вещества: кислоты, соли, сплавы, магниты.\nДля некоторых реакций нужна вода."),
 "electrolyzer": ("Electrolyzer", "Электролизёр", "Splits water, salt and alumina into elements. Needs water.", "Разлагает воду, соль и глинозём на элементы. Нужна вода."),
 "element_separator": ("Element Separator", "Разделитель элементов", "Takes ores, metals and minerals apart into pure elements.\nHas eight output slots.", "Разбирает руды, металлы и минералы на чистые элементы.\nВосемь ячеек для результата."),
 "air_separator": ("Air Separator", "Воздухоразделитель", "Fills empty capsules with gases from the air:\nnitrogen, oxygen, argon and rarer ones.", "Наполняет пустые капсулы газами из воздуха:\nазотом, кислородом, аргоном и более редкими."),
 "particle_accelerator": ("Particle Accelerator", "Ускоритель частиц", "Fuses two elements into a heavier one. Makes everything that\ndoes not occur in nature, up to number 118. Needs a lot of power.", "Сливает два элемента в более тяжёлый. Создаёт всё, чего нет\nв природе, вплоть до номера 118. Нужно очень много мощности."),
 "nuclear_reactor": ("Nuclear Reactor", "Ядерный реактор", "256 RPM and the most power of all generators. A fuel rod lasts\n20 minutes. Needs water; without it the reactor stops safely.", "256 об/мин и самая большая мощность из всех генераторов.\nСтержня хватает на 20 минут. Нужна вода: без неё реактор просто остановится."),
 "radioisotope_generator": ("Radioisotope Generator", "Радиоизотопный генератор", "32 RPM for two hours from one radioisotope battery.", "32 об/мин в течение двух часов от одной радиоизотопной батареи."),
 "periodic_table": ("Periodic Table", "Таблица Менделеева", "Right click: all 118 elements. Those you carry are framed,\na click opens the page of an element.", "ПКМ: все 118 элементов. Те, что у вас с собой, обведены рамкой,\nщелчок открывает страницу элемента."),
 "rock_salt": ("Rock Salt", "Каменная соль", "Large lumps underground. Sodium, chlorine and more.", "Крупные пласты под землёй. Натрий, хлор и не только."),
 "sulfur_ore": ("Sulfur Ore", "Серная руда", "Sulfur, with traces of selenium and tellurium.", "Сера с примесью селена и теллура."),
 "fluorite_ore": ("Fluorite Ore", "Флюоритовая руда", "Fluorine and calcium.", "Фтор и кальций."),
 "sphalerite_ore": ("Sphalerite Ore", "Сфалеритовая руда", "Zinc, lead, silver, cadmium, indium, gallium, germanium.", "Цинк, свинец, серебро, кадмий, индий, галлий, германий."),
 "cinnabar_ore": ("Cinnabar Ore", "Киноварная руда", "Mercury, antimony, bismuth, arsenic.", "Ртуть, сурьма, висмут, мышьяк."),
 "titanium_ore": ("Titanium Ore", "Титановая руда", "Titanium, zirconium, vanadium, niobium, tantalum, hafnium.", "Титан, цирконий, ванадий, ниобий, тантал, гафний."),
 "pegmatite_ore": ("Pegmatite", "Пегматит", "Lithium, beryllium, boron, rubidium, caesium.", "Литий, бериллий, бор, рубидий, цезий."),
 "monazite_ore": ("Monazite Ore", "Монацитовая руда", "The source of all rare earths, and of thorium.", "Источник всех редкоземельных элементов и тория."),
 "platinum_ore": ("Platinum Ore", "Платиновая руда", "Rare and deep. Platinum, palladium, rhodium, iridium, osmium.", "Редкая и глубокая. Платина, палладий, родий, иридий, осмий."),
 "uranium_ore": ("Uranium Ore", "Урановая руда", "Rare and deep, glows faintly. A Geiger counter finds it.", "Редкая и глубокая, слабо светится. Её находит счётчик Гейгера."),
 "helium_lamp": ("Helium Lamp", "Гелиевая лампа", None, None), "neon_gas_lamp": ("Neon Gas Lamp", "Лампа с неоном", None, None), "argon_lamp": ("Argon Lamp", "Аргоновая лампа", None, None),
 "krypton_lamp": ("Krypton Lamp", "Криптоновая лампа", None, None), "xenon_lamp": ("Xenon Lamp", "Ксеноновая лампа", None, None),
 "titanium_block": ("Block of Titanium", "Титановый блок", None, None), "titanium_plating": ("Titanium Plating", "Титановая обшивка", None, None),
 "lead_bricks": ("Lead Bricks", "Свинцовые кирпичи", "Explosion-proof.", "Не боятся взрывов."), "lead_glass": ("Lead Glass", "Свинцовое стекло", "Explosion-proof.", "Не боится взрывов."),
 "lab_tiles": ("Laboratory Tiles", "Лабораторная плитка", None, None),
}
ITEMS = {
 "element_capsule": ("Element Capsule", "Капсула для элементов", "The air separator fills it with gases, the electrolyzer\nwith hydrogen and oxygen.", "Воздухоразделитель наполняет её газами, электролизёр\nводородом и кислородом."),
 "sulfuric_acid": ("Sulfuric Acid", "Серная кислота", "H₂SO₄. Leaches raw metals: three crushed pieces from each.", "H₂SO₄. Выщелачивает рудные металлы: по три дроблёных куска из каждого."),
 "hydrochloric_acid": ("Hydrochloric Acid", "Соляная кислота", "HCl. Etches circuit boards.", "HCl. Травит печатные платы."),
 "nitric_acid": ("Nitric Acid", "Азотная кислота", "HNO₃. With silver and glass it makes lenses.", "HNO₃. С серебром и стеклом даёт линзы."),
 "sodium_hydroxide": ("Sodium Hydroxide", "Гидроксид натрия", "NaOH. For soap, and for much more alumina from bauxite.", "NaOH. Для мыла и для лучшего выхода глинозёма из боксита."),
 "ammonia": ("Ammonia", "Аммиак", "NH₃. For fertilizer and nitric acid.", "NH₃. Для удобрения и азотной кислоты."),
 "carbon_dioxide": ("Carbon Dioxide", "Углекислый газ", "CO₂. The fluid mixer makes three bottles of carbonated water with it.", "CO₂. В смешивателе жидкостей даёт три бутылки газированной воды."),
 "methane": ("Methane", "Метан", "CH₄. Good furnace fuel, and a source of plastic.", "CH₄. Хорошее топливо для печи и сырьё для пластика."),
 "hydrogen_peroxide": ("Hydrogen Peroxide", "Перекись водорода", "H₂O₂. Bleaches wool of any colour.", "H₂O₂. Отбеливает шерсть любого цвета."),
 "table_salt": ("Table Salt", "Поваренная соль", "NaCl. Makes more chips and fries from a potato.", "NaCl. С ней из картошки выходит больше чипсов и картошки фри."),
 "baking_soda": ("Baking Soda", "Пищевая сода", "NaHCO₃. Raises dough: five from three flour.", "NaHCO₃. Поднимает тесто: пять порций из трёх муки."),
 "titanium_ingot": ("Titanium Ingot", "Титановый слиток", "Ti-6Al-4V: titanium with a little aluminium and vanadium.", "Сплав Ti-6Al-4V: титан с добавкой алюминия и ванадия."),
 "superalloy_ingot": ("Superalloy Ingot", "Слиток суперсплава", "Nickel, cobalt, chromium and a rare heat-resistant metal.", "Никель, кобальт, хром и редкий жаропрочный металл."),
 "catalyst": ("Catalyst", "Катализатор", "Platinum, palladium and rhodium. Speeds up bulk reactions.", "Платина, палладий и родий. Для реакций больших партий."),
 "semiconductor": ("Semiconductor", "Полупроводник", "GaAs or doped germanium. Two processor chips instead of one.", "GaAs или легированный германий. Два процессора вместо одного."),
 "neodymium_magnet": ("Neodymium Magnet", "Неодимовый магнит", "Nd₂Fe₁₄B or SmCo₅. The strongest permanent magnets.", "Nd₂Fe₁₄B или SmCo₅. Самые сильные постоянные магниты."),
 "lithium_battery": ("Lithium Battery", "Литиевый аккумулятор", "LiCoO₂. Powers the Geiger counter and precise machines.", "LiCoO₂. Для счётчика Гейгера и точных машин."),
 "superconductor": ("Superconductor", "Сверхпроводник", "YBa₂Cu₃O₇. The heart of the particle accelerator.", "YBa₂Cu₃O₇. Сердце ускорителя частиц."),
 "laser_crystal": ("Laser Crystal", "Лазерный кристалл", "Garnet with a pinch of a rare earth, like Nd:YAG.", "Гранат с щепоткой редкоземельного элемента, как Nd:YAG."),
 "thermoelement": ("Thermoelement", "Термоэлемент", "Bi₂Te₃. Turns heat into current.", "Bi₂Te₃. Превращает тепло в ток."),
 "lead_box": ("Lead Box", "Свинцовый контейнер", "Keep it in your inventory and radioactive items do no harm.", "Пока он в инвентаре, радиоактивные предметы не вредят."),
 "light_rare_earths": ("Light Rare Earths", "Лёгкие редкие земли", "Separate again: lanthanum to gadolinium.", "Разделите ещё раз: от лантана до гадолиния."),
 "heavy_rare_earths": ("Heavy Rare Earths", "Тяжёлые редкие земли", "Separate again: terbium to lutetium, yttrium.", "Разделите ещё раз: от тербия до лютеция, иттрий."),
 "fuel_rod": ("Fuel Rod", "Топливный стержень", "Uranium or thorium in a zirconium tube, for the nuclear reactor.", "Уран или торий в циркониевой трубке, для ядерного реактора."),
 "depleted_fuel_rod": ("Depleted Fuel Rod", "Отработанный стержень", "Separate it: plutonium, technetium, caesium and more.", "Разделите его: плутоний, технеций, цезий и другое."),
 "radioisotope_battery": ("Radioisotope Battery", "Радиоизотопная батарея", "Two hours of power for the radioisotope generator.", "Два часа работы радиоизотопного генератора."),
 "fertilizer": ("Mineral Fertilizer", "Минеральное удобрение", "Bone meal for a field of 5x5.", "Костная мука сразу на поле 5x5."),
 "soap": ("Soap", "Мыло", "Washes off every effect, good and bad.", "Смывает все эффекты, и хорошие, и плохие."),
 "medicine": ("Medicine", "Лекарство", "Heals five hearts, cures poison, wither and radiation.", "Лечит пять сердец, снимает яд, иссушение и облучение."),
 "glow_stick": ("Glow Powder", "Светящийся порошок", "Strontium aluminate. Night vision for five minutes.", "Алюминат стронция. Ночное зрение на пять минут."),
 "helium_balloon": ("Helium Balloon", "Гелиевый шарик", "Lifts you up, then lets you down gently for a minute.", "Поднимает вверх, а потом минуту мягко опускает."),
 "geiger_counter": ("Geiger Counter", "Счётчик Гейгера", "Right click: shows the nearest uranium ore within 24 blocks.", "ПКМ: показывает ближайшую урановую руду в пределах 24 блоков."),
}
CATEGORIES = {"nonmetal": ("Nonmetal", "Неметалл"), "noble": ("Noble gas", "Благородный газ"), "alkali": ("Alkali metal", "Щелочной металл"), "alkaline": ("Alkaline earth metal", "Щёлочноземельный металл"),
              "transition": ("Transition metal", "Переходный металл"), "post": ("Post-transition metal", "Постпереходный металл"), "metalloid": ("Metalloid", "Полуметалл"), "halogen": ("Halogen", "Галоген"),
              "lanthanide": ("Lanthanide", "Лантаноид"), "actinide": ("Actinide", "Актиноид"), "unknown": ("Properties unknown", "Свойства неизвестны")}
SOURCE = {"nature": ("Occurs in nature: take ores and minerals apart in the element separator, electrolyzer or air separator.", "Встречается в природе: разбирайте руды и минералы в разделителе, электролизёре или воздухоразделителе."),
          "made": ("Hardly occurs in nature. The particle accelerator makes it.", "В природе почти не встречается. Его создаёт ускоритель частиц."),
          "spent": ("Forms in the nuclear reactor: separate spent fuel rods. The particle accelerator makes it too.", "Образуется в ядерном реакторе: разделяйте отработанные стержни. Его создаёт и ускоритель частиц.")}
MADE = {85, 87, *range(95, 119)}
SPENT = {43, 61, 93, 94}
for e in TABLE:
    en, ru = SOURCE["made" if e["n"] in MADE else "spent" if e["n"] in SPENT else "nature"]
    ITEMS[e["id"]] = (f'{e["en"]} ({e["symbol"]})', f'{e["ru"]} ({e["symbol"]})', f'{CATEGORIES[e["category"]][0]} No. {e["n"]}, atomic mass {e["mass"]}.\n{en}', f'{CATEGORIES[e["category"]][1]} № {e["n"]}, атомная масса {e["mass"]}.\n{ru}')
OTHER = {
 "itemGroup.kinetika.chemistry": ("Kinetika: Chemistry", "Kinetika: химия"),
 "chemistry.kinetika.radioactive": ("Radioactive: carry a lead box", "Радиоактивен: носите свинцовый контейнер"),
 "chemistry.kinetika.number": ("No. %s, mass %s", "№ %s, масса %s"), "chemistry.kinetika.click": ("Click for recipes", "Щёлкните, чтобы увидеть рецепты"),
 "chemistry.kinetika.owned": ("With you: %s of %s", "С собой: %s из %s"),
 "chemistry.kinetika.state.gas": ("gas", "газ"), "chemistry.kinetika.state.liquid": ("liquid", "жидкость"), "chemistry.kinetika.state.solid": ("solid", "твёрдый"), "chemistry.kinetika.state.unknown": ("state unknown", "состояние неизвестно"),
 "message.kinetika.geiger": ("Uranium %s blocks away: X %s, Y %s, Z %s", "Уран в %s блоках: X %s, Y %s, Z %s"), "message.kinetika.geiger_none": ("No uranium within %s blocks", "В пределах %s блоков урана нет"),
} | {"chemistry.kinetika.category." + n: t for n, t in CATEGORIES.items()}
ADVANCEMENTS = {
 "separator": ("steel", "element_separator", "element_separator", "task", "Elementary", "Craft an element separator", "Элементарно", "Создайте разделитель элементов"),
 "chemist": ("separator", "sulfuric_acid", "sulfuric_acid", "task", "Do Not Drink", "Make sulfuric acid", "Не пить", "Получите серную кислоту"),
 "uranium": ("separator", "element_uranium", "element_uranium", "goal", "Glowing Personality", "Obtain uranium", "Светлая личность", "Получите уран"),
 "nuclear_reactor": ("uranium", "nuclear_reactor", "nuclear_reactor", "goal", "Peaceful Atom", "Craft a nuclear reactor", "Мирный атом", "Создайте ядерный реактор"),
 "accelerator": ("uranium", "particle_accelerator", "particle_accelerator", "goal", "Faster, Particles!", "Craft a particle accelerator", "Быстрее, частицы!", "Создайте ускоритель частиц"),
 "oganesson": ("accelerator", "element_oganesson", "element_oganesson", "challenge", "End of the Table", "Create oganesson, element 118", "Край таблицы", "Создайте оганесон, элемент 118"),
 "all_elements": ("separator", "periodic_table", None, "challenge", "Mendeleev Would Be Proud", "Obtain all 118 elements", "Менделеев гордился бы", "Соберите все 118 элементов"),
}
_l = str.split
CHEM = "element_separator air_separator electrolyzer chemical_reactor particle_accelerator"
v11.CONNECT |= {n: "sides" for n in _l(CHEM)} | {"nuclear_reactor": "sides_gen", "radioisotope_generator": "sides_gen"}
v11.CHAPTERS["power"][3].extend(["nuclear_reactor", "radioisotope_generator"])
_rest = [n for n, t in BLOCKS.items() if "ore" in n.split("_") or n == "rock_salt"]
_new = {"chemistry": ("chemical_reactor", "Chemistry", "Химия", ["periodic_table", *_l(CHEM), *_rest, *[n for n in ITEMS if not n.startswith("element_") or n == "element_capsule"]]),
        "elements": ("element_uranium", "Elements", "Элементы", [e["id"] for e in TABLE])}
_old = dict(v11.CHAPTERS)
v11.CHAPTERS.clear()
for _k, _v in _old.items():
    if _k == "parts":
        v11.CHAPTERS.update(_new)
    v11.CHAPTERS[_k] = _v
v11.LESSONS |= {
 "chemistry": ("periodic_table", "Chemistry", "Химия", ["rock_salt > electrolyzer > element_sodium element_chlorine", "sulfur_ore > element_separator > element_sulfur", "element_capsule > air_separator > element_oxygen", ".", "element_sodium + element_chlorine > chemical_reactor", ". . . v", ". . . table_salt"],
  "Everything consists of elements. The element separator takes ores, metals, gems and even bones apart. The air separator fills capsules with gases, the electrolyzer splits water and salt.\nThe chemical reactor joins elements into compounds by their real formulas: sodium and chlorine give table salt.\nHang up a periodic table and right click it: it shows what you have and how to get the rest.",
  "Всё состоит из элементов. Разделитель разбирает на них руды, металлы, самоцветы и даже кости. Воздухоразделитель наполняет капсулы газами, электролизёр разлагает воду и соль.\nХимический реактор соединяет элементы по настоящим формулам: натрий и хлор дают поваренную соль.\nПовесьте таблицу Менделеева и щёлкните по ней ПКМ: она покажет, что у вас есть и как добыть остальное."),
 "nuclear": ("nuclear_reactor", "Uranium and new elements", "Уран и новые элементы", ["uranium_ore > element_separator > element_uranium", "element_uranium + element_zirconium > fuel_rod", "fuel_rod > nuclear_reactor > depleted_fuel_rod", ".", "element_californium + element_calcium", ". . v", ". particle_accelerator > element_oganesson"],
  "Uranium ore lies deep. A Geiger counter shows the way to it. Carry a lead box: radioactive items make you weak and hungry.\nThe nuclear reactor needs fuel rods and water. If the water runs out it simply stops.\nSpent rods still contain plutonium, technetium and caesium. The particle accelerator builds the rest of the table step by step, by the reactions that real laboratories used.",
  "Урановая руда лежит глубоко, дорогу к ней показывает счётчик Гейгера. Носите свинцовый контейнер: радиоактивные предметы вызывают слабость и голод.\nЯдерному реактору нужны топливные стержни и вода. Если вода кончится, он просто остановится.\nВ отработанных стержнях остаются плутоний, технеций и цезий. Остальную таблицу шаг за шагом достраивает ускоритель частиц, теми же реакциями, что и в настоящих лабораториях."),
}
