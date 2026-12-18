import random
import datetime
import xml.etree.ElementTree as ET

template = open("template.html", "r").read()

birds = [
{
    "name": "Alexandrine Parakeet",
    "scientific": "Psittacula eupatria",
    "description": "A large, long-tailed green parakeet with a heavy red bill, the Alexandrine is among the most imposing members of its genus. Adult males have a broad black-and-rose collar, while both sexes show the conspicuous maroon shoulder patch that is especially useful in flight. It uses open forest, woodland edges, plantations and cultivated country, often visiting fruiting trees and grain fields. Flocks are noisy and conspicuous, and the birds use their powerful bills to crack hard seeds and nuts.",
    "image": "AlexandrineParakeet1.jpg",
    "quick_facts": {
        "family": "Psittaculidae",
        "size": "About 56–62 cm in total length, including the long tail",
        "weight": "About 250–260 g",
        "wingspan": "A consistently reliable species-wide range was not located",
        "diet": "Seeds, nuts, fruits, berries, flowers, buds and cultivated grains",
        "habitat": "Open forest, woodland, forest edges, plantations, farmland and wooded settlements",
        "behaviour": "Usually seen in pairs or noisy flocks; climbs through branches and uses its strong bill to handle hard food",
        "activity": "Diurnal",
        "nesting": "Uses natural cavities in large trees; the female lays eggs in the hollow with little or no elaborate nest lining",
        "breeding_season": "Varies geographically; much of the Indian range breeds during the cooler dry season, broadly November–April",
        "clutch_size": "Usually 2–4 eggs",
        "call": "Loud, harsh screeches and repeated ringing contact calls",
        "lifespan": "Wild lifespan is not well established in a consistent range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South Asia: parts of India, Pakistan, Nepal, Bangladesh and Sri Lanka; east through Myanmar and mainland Southeast Asia, with island populations in the region",
    },
    "similar_birds": "The Rose-ringed Parakeet is smaller and lacks the Alexandrine's large maroon shoulder patch. The Alexandrine also has a heavier bill and a more substantial build, with a longer-looking head and body. Plum-headed Parakeets are smaller and show a coloured head rather than the Alexandrine's mostly green head and broad male collar. In mixed flocks, size and the maroon wing patch are usually more dependable than the neck markings alone.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/alexandrine-parakeet-palaeornis-eupatria",
        "https://parrots.org/encyclopedia/alexandrine-parakeet/",
    ],
},

{
    "name": "American Goldfinch",
    "scientific": "Spinus tristis",
    "description": "This small North American finch has a short conical bill, long pointed wings and a notched tail. Breeding males are brilliant yellow with a black forehead and black wings marked by white bars; females and winter birds are much duller olive or brownish-yellow. It favours weedy fields, floodplains and gardens rich in thistles, asters and other seed-bearing plants. Its buoyant flight and constant twittering calls often reveal a flock before the birds settle on seedheads.",
    "image": "AmericanGoldfinch1.jpg",
    "quick_facts": {
        "family": "Fringillidae",
        "size": "11–13 cm",
        "weight": "11–20 g",
        "wingspan": "19–22 cm",
        "diet": "Seeds, especially thistle, sunflower, aster and other composite-plant seeds; insects are also taken, particularly during the breeding season",
        "habitat": "Weedy fields, open floodplains, roadsides, orchards, scrub, parks and suburban gardens",
        "behaviour": "Acrobatic; clings to seedheads and often gathers in flocks outside the breeding season",
        "activity": "Diurnal",
        "nesting": "The female builds a tightly woven cup of plant fibres and rootlets, lined with plant down, in a shrub or small tree",
        "breeding_season": "Usually summer, commonly June–August in much of the northern range; timing varies with latitude",
        "clutch_size": "Usually 2–7 eggs",
        "call": "A bright, rolling twitter and distinctive flight calls; song is a lively sequence of warbles and trills",
        "lifespan": "Wild birds can live for more than a decade, though most do not reach the maximum recorded age",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Canada and the United States; also occurs in parts of Mexico. Many northern birds move south for winter",
    },
    "similar_birds": "The Lesser Goldfinch is generally smaller and has a different pattern of yellow and black, with regional variation in the male's cap and back. Pine Siskins are more heavily streaked and have a sharper, more pointed bill; their yellow wing markings are usually less extensive. Female and winter American Goldfinches can look plain, but their clean, unstreaked body and characteristic flight call help. The American Goldfinch's strongly undulating flight is also useful when plumage is hard to see.",
    "sources": [
        "https://www.allaboutbirds.org/guide/American_Goldfinch/lifehistory",
    ],
},

{
    "name": "American Robin",
    "scientific": "Turdus migratorius",
    "description": "A fairly large thrush with a rounded body, long legs and a relatively long tail, the American Robin is grey-brown above with warm orange underparts. Adult males usually have a darker head than females, while both sexes show a broken white eye-ring and pale markings around the lower belly and undertail. It occupies an unusually broad range of habitats, from lawns and parks to woodland, tundra and forest edges. On open ground it runs a few steps, pauses upright, and watches for earthworms before making another dash.",
    "image": "AmericanRobin1.jpg",
    "quick_facts": {
        "family": "Turdidae",
        "size": "20–28 cm",
        "weight": "77–85 g",
        "wingspan": "31–40 cm",
        "diet": "Earthworms, insects and other invertebrates in warmer months; berries and other fruit become important in autumn and winter",
        "habitat": "Lawns, parks, gardens, fields, woodland, forest edges, shrubland and northern tundra",
        "behaviour": "Often forages on lawns by running and pausing; forms large feeding and roosting flocks in winter",
        "activity": "Diurnal",
        "nesting": "The female builds a sturdy cup of grass and twigs reinforced with mud, usually in a tree, shrub or on a human-made structure",
        "breeding_season": "Spring and summer; often April–August in much of the United States and southern Canada",
        "clutch_size": "Usually 3–5 eggs",
        "call": "A clear, rolling series of musical phrases; sharp alarm notes and chuck calls are also given",
        "lifespan": "Wild lifespan varies considerably; individuals surviving the early years may live for several years, and older records exceed a decade",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Canada, the United States and Mexico; breeds across much of Canada and the United States, with wintering birds extending farther south",
    },
    "similar_birds": "The Varied Thrush has a bold orange breast band and dark breast markings, rather than the American Robin's largely plain orange breast. Eastern Bluebirds are smaller, have a shorter bill and show blue upperparts in males. The female robin is duller than the male but remains larger and longer-legged than most similar garden thrushes. Its habit of running across lawns and its familiar fluting song are useful supporting clues.",
    "sources": [
        "https://www.allaboutbirds.org/guide/American_Robin/lifehistory",
    ],
},

{
    "name": "Ashy Drongo",
    "scientific": "Dicrurus leucophaeus",
    "description": "The Ashy Drongo is a slender, medium-sized drongo whose plumage ranges from pale ash-grey to dark slate-grey across its many geographic forms. Adults have a distinctly forked tail, a strong dark bill and, in many forms, striking red eyes; the grey body separates it from the glossy black plumage of several familiar drongos. It breeds in wooded hills and forest, then some populations move to lower elevations or southward for the non-breeding season. From an exposed perch it makes quick sallies after flying insects, often returning to the same lookout.",
    "image": "AshyDrongo1.jpg",
    "quick_facts": {
        "family": "Dicruridae",
        "size": "About 28–30 cm",
        "weight": "A dependable range covering all subspecies was not located",
        "wingspan": "A dependable species-wide range was not located",
        "diet": "Flying insects and other arthropods",
        "habitat": "Hill forest, broadleaved woodland, forest edges, plantations and well-wooded lowlands",
        "behaviour": "Frequently hunts by sallying from a perch; some populations move seasonally between highlands and lowlands",
        "activity": "Diurnal",
        "nesting": "Builds a small cup-shaped nest of fine twigs, usually in a tree; both sexes take part in parental care",
        "breeding_season": "Mainly spring and summer in the Himalayan breeding range; timing varies among populations",
        "clutch_size": "Usually 2–4 eggs",
        "call": "A varied series of whistles, harsh notes and chattering calls",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South and Southeast Asia: Himalayan foothills and northeastern India, with seasonal movements into other parts of the Indian subcontinent; also Myanmar and farther east through Southeast Asia",
    },
    "similar_birds": "The Black Drongo is glossy black, usually has a more deeply forked tail and often shows a small white spot near the gape. The White-bellied Drongo is smaller and has a sharply contrasting white belly and vent. The Ashy Drongo is best identified by its grey body, red eye in many forms and the particular combination of tail shape and facial pattern. Its seasonal movements and preference for wooded habitats can also help separate it from more open-country drongos.",
    "sources": [
        "https://gbpihed.gov.in/PDF/Publication/ENVIS_Bird_Identification_Ornithology.pdf#page=60",
        "https://en.wikipedia.org/wiki/Ashy_drongo",
    ],
},

{
    "name": "Ashy Prinia",
    "scientific": "Prinia socialis",
    "description": "A small, active warbler with a slender pointed bill and a characteristically long, often cocked tail, the Ashy Prinia is usually grey-brown above and pale below. Northern populations can show a stronger contrast between grey breeding plumage and browner non-breeding plumage, while southern birds may look more subdued. It inhabits hedges, scrub, grassland, gardens, wetland margins and cultivated fields, rarely remaining still for long. Its loud, repetitive song is often heard from a low bush before the bird appears.",
    "image": "AshyPrinia1.jpg",
    "quick_facts": {
        "family": "Cisticolidae",
        "size": "About 13 cm",
        "weight": "About 6–10 g; regional figures vary",
        "wingspan": "A reliable standard range was not located",
        "diet": "Small insects, spiders and other tiny invertebrates",
        "habitat": "Hedges, scrub, grassland, gardens, agricultural fields, wetland edges and tall crops",
        "behaviour": "Keeps close to dense low cover, flicks and raises its tail, and sings from exposed stems or shrubs",
        "activity": "Diurnal",
        "nesting": "A small, neat cup woven into grass, a shrub or other low vegetation; leaves may be drawn around or incorporated into the nest",
        "breeding_season": "Varies regionally; in northern India commonly during the monsoon, while southern populations may breed over a longer period",
        "clutch_size": "Usually 3–5 eggs",
        "call": "A loud, repetitive, metallic or ringing song, often delivered in short repeated phrases",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Indian subcontinent, including much of India, Nepal, Bangladesh and Sri Lanka; locally common in suitable scrub and garden habitat",
    },
    "similar_birds": "Plain Prinia is usually browner and less grey, and its plumage tends to be more uniform. Zitting Cisticolas are smaller and more streaked, with a distinctive display flight and a different song. Ashy Prinia often shows a more obvious contrast between its grey head and upperparts and its pale underparts, especially in breeding plumage. Tail posture is useful, but should be considered alongside plumage and voice rather than used alone.",
    "sources": [
        "https://gbpihed.gov.in/PDF/Publication/ENVIS_Bird_Identification_Ornithology.pdf#page=60",
        "https://en.wikipedia.org/wiki/Ashy_prinia",
    ],
},

{
    "name": "Asian Brown Flycatcher",
    "scientific": "Muscicapa dauurica",
    "description": "This small, unobtrusive flycatcher is brownish-grey above and pale below, with a fine dark bill and conspicuously large dark eyes. A pale throat and pale eye-ring give the face a soft, open expression, while the breast is usually lightly washed grey-brown rather than strongly streaked. It breeds in wooded parts of East Asia and the Himalayas, then migrates to warmer parts of South and Southeast Asia. It typically waits quietly on a branch before making a short, direct flight to catch an insect.",
    "image": "AsianBrownFlycatcher1.jpg",
    "quick_facts": {
        "family": "Muscicapidae",
        "size": "About 13 cm",
        "weight": "Usually around 10–15 g; published values vary",
        "wingspan": "A consistent species-wide range was not located",
        "diet": "Flies, moths, beetles and other small flying insects",
        "habitat": "Woodland, forest edges, shaded gardens, plantations and wooded parks",
        "behaviour": "Often perches quietly and makes short sallies to catch insects in the air; may return to the same perch",
        "activity": "Diurnal",
        "nesting": "Builds a small cup nest on a branch or in a sheltered fork, using moss, fibres and other fine plant material",
        "breeding_season": "Breeds mainly in late spring and summer in its northern range; winters in South and Southeast Asia",
        "clutch_size": "Usually 3–5 eggs",
        "call": "A thin, high-pitched contact note and a soft, subdued song",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Breeds in the Himalayas and East Asia; winters across southern India, Sri Lanka and Southeast Asia, including wooded areas and gardens",
    },
    "similar_birds": "The Dark-sided Flycatcher is generally darker and more heavily streaked on the breast and flanks. Brown-breasted Flycatcher has a warmer brown breast and can show a different facial pattern; careful attention to the throat and eye-ring is useful. The Asian Brown Flycatcher is often paler below and cleaner-throated than these streakier species. Rusty-tailed Flycatcher is separated by its conspicuous rufous tail and more contrasting tail colour.",
    "sources": [
        "https://www.bto.org/learn/about-birds/birdfacts/asian-brown-flycatcher",
        "https://en.wikipedia.org/wiki/Asian_brown_flycatcher",
    ],
},

{
    "name": "Asian Fairy-bluebird",
    "scientific": "Irena puella",
    "description": "A medium-sized canopy bird with a stout bill and a fairly long tail, the Asian Fairy-bluebird is especially striking in good light. The male is glossy deep blue with a black head, wings and tail, while the female is mainly greenish-blue and lacks the male's sharply contrasting black areas. It lives in evergreen and other mature forests, where it searches the canopy for fruit and occasionally takes insects. Pairs or small groups move through the foliage, and their clear whistles can carry a long way through the forest.",
    "image": "AsianFairy-Bluebird1.jpg",
    "quick_facts": {
        "family": "Irenidae",
        "size": "About 24–27 cm",
        "weight": "Roughly 50–80 g; values vary among references",
        "wingspan": "A dependable standard range was not located",
        "diet": "Mainly figs and other soft fruits; also takes some insects and other small invertebrates",
        "habitat": "Lowland and foothill evergreen forest, mature secondary forest and well-wooded areas",
        "behaviour": "Usually forages in the canopy, singly, in pairs or small groups; visits fruiting trees",
        "activity": "Diurnal",
        "nesting": "A cup-shaped nest placed in a tree; detailed nesting information varies across its wide range",
        "breeding_season": "Season varies geographically, often associated with local rainy or warmer periods",
        "clutch_size": "Usually 2 eggs",
        "call": "Clear, ringing whistles and short melodious phrases",
        "lifespan": "Reliable wild lifespan figures are limited",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South and Southeast Asia, from the Indian subcontinent and Himalayan foothills east through Myanmar, Thailand, Malaysia and parts of Indonesia",
    },
    "similar_birds": "Asian Glossy Starlings are generally smaller and have a different body shape, with a shorter tail and a more starling-like bill. Male Fairy-bluebirds show a much deeper blue body with a contrasting black head and wings, while females are greener and less sharply patterned. Black-naped Blue Flycatchers are much smaller and have the proportions of a flycatcher rather than a canopy fruit-eater. The Fairy-bluebird's habit of feeding high in fruiting trees is a useful ecological clue.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/asian-fairy-bluebird-irena-puella",
        "https://en.wikipedia.org/wiki/Asian_fairy-bluebird",
    ],
},

{
    "name": "Asian Koel",
    "scientific": "Eudynamys scolopaceus",
    "description": "The Asian Koel is a large, long-tailed cuckoo with a distinctive difference between the sexes. Adult males are glossy black with a pale greenish bill and red eye, whereas females are brown, heavily spotted and barred with pale markings. It is common in gardens, orchards, woodland and towns where fruiting trees are available, and its loud rising calls are a familiar sound in the breeding season. Like other cuckoos in its group, it is a brood parasite and lays its eggs in the nests of other birds, especially crows.",
    "image": "AsianKoel1.jpg",
    "quick_facts": {
        "family": "Cuculidae",
        "size": "About 39–46 cm",
        "weight": "About 190–300 g; reported values vary by sex and population",
        "wingspan": "A reliable standard range was not located",
        "diet": "Adults eat mainly fruit and berries; insects, caterpillars, eggs and small vertebrates are also taken",
        "habitat": "Open woodland, gardens, orchards, plantations, farmland and urban areas with trees",
        "behaviour": "Usually solitary or in pairs; a brood parasite that lays in the nests of crows and other host birds",
        "activity": "Diurnal",
        "nesting": "Does not build its own nest; lays eggs in host nests, most often those of House Crow and other corvids",
        "breeding_season": "In South Asia mainly March–August, with local variation",
        "clutch_size": "Usually one egg per host nest visit; more than one may be laid in a host nest in some cases",
        "call": "Male gives a loud, repeated rising 'ku-oo' or 'koo-oo'; female gives sharp kik-kik-kik notes",
        "lifespan": "Wild lifespan is not well established",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Indian subcontinent, including India, Sri Lanka, Bangladesh and Nepal, east through southern China and Southeast Asia",
    },
    "similar_birds": "The female Asian Koel can be mistaken for other large cuckoos, but its heavy spotting and barring, red eye and greenish bill are useful clues. The male is unmistakable at close range because of its glossy black plumage and red eye, unlike the brown or barred males of many other cuckoos. Greater Coucal is much bulkier, with chestnut wings and a heavy arched tail. The Koel's loud rising song and association with fruiting trees are often the first clues to its presence.",
    "sources": [
        "https://india.birding.day/v2checklist.php?l=en",
        "https://en.wikipedia.org/wiki/Asian_koel",
    ],
},

{
    "name": "Asian-Green Bee-eater",
    "scientific": "Merops orientalis",
    "description": "A small, slim bee-eater with predominantly green plumage, a black eye-stripe and a narrow black throat band, this species is often seen on wires or exposed twigs. Adults have elongated central tail feathers, while juveniles have a shorter, square-ended tail. It favours open country, scrub, farmland and dry grassland, where it watches for insects from a low perch. After catching a bee or wasp, it commonly returns to a perch and beats the prey before swallowing it, reducing the risk from the sting.",
    "image": "Asian-GreenBee-Eater1.jpg",
    "quick_facts": {
        "family": "Meropidae",
        "size": "About 16–18 cm, including elongated central tail feathers",
        "weight": "About 15–20 g; reported values vary",
        "wingspan": "A dependable standard range was not located",
        "diet": "Bees, wasps, dragonflies, butterflies, beetles and other flying insects",
        "habitat": "Open country, dry scrub, grassland, farmland, riverbanks and lightly wooded areas",
        "behaviour": "Hunts from exposed perches and often gathers in loose groups; beats stinging insects against a perch before eating",
        "activity": "Diurnal",
        "nesting": "Nests in a tunnel excavated in a sandy bank or other suitable soft earth; both sexes take part in excavation",
        "breeding_season": "Varies across its wide range; in much of India commonly spring to early summer, with regional differences",
        "clutch_size": "Usually 4–7 eggs",
        "call": "A short, rolling, high-pitched trill or liquid chatter, often given in flight",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Indian subcontinent and parts of the Middle East, with a broad range through South and Southeast Asia",
    },
    "similar_birds": "Blue-tailed Bee-eater is larger and has a chestnut throat, blue rump and blue tail, whereas the Asian Green Bee-eater is smaller and mostly green. Chestnut-headed Bee-eater is also larger and has a conspicuous chestnut crown and nape. The Green Bee-eater's elongated central tail feathers are prominent in adults, but juveniles lack them, so the black throat band and small size are useful additional marks. Its habit of perching in open dry country also helps separate it from forest-dwelling bee-eaters.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/asian-green-bee-eater-merops-orientalis",
        "https://en.wikipedia.org/wiki/Asian_green_bee-eater",
    ],
},

{
    "name": "Australian Brush-turkey",
    "scientific": "Alectura lathami",
    "description": "The Australian Brush-turkey is a large, ground-dwelling megapode with a mostly black body, a long laterally flattened tail and a bare red head. Adults have a conspicuous yellow throat wattle, although its colour can vary geographically. It inhabits rainforest, wet sclerophyll forest, scrub and suburban gardens along eastern Australia, where it scratches through leaf litter for food. Rather than incubating eggs by sitting on them, the male builds a huge mound of decomposing vegetation whose heat incubates eggs laid by several females.",
    "image": "AustralianBrush-Turkey1.jpg",
    "quick_facts": {
        "family": "Megapodiidae",
        "size": "60–75 cm",
        "weight": "About 1.5–2.5 kg; varies with sex and region",
        "wingspan": "A standard wingspan range was not located",
        "diet": "Insects, seeds, fallen fruits and other small invertebrates",
        "habitat": "Rainforest, wet sclerophyll forest, dry scrub, forest edges and suburban gardens",
        "behaviour": "Spends much time scratching leaf litter; males maintain and regulate large incubation mounds",
        "activity": "Diurnal",
        "nesting": "Eggs are buried in a large mound of warm, decomposing vegetation; the male adjusts the mound's temperature by adding or removing material",
        "breeding_season": "Can extend through much of the year in suitable conditions; timing varies across eastern Australia",
        "clutch_size": "Several females may lay eggs in one mound; an individual female lays repeatedly rather than producing one small conventional clutch",
        "call": "Low clucks, grunts and harsh calls, particularly around the mound",
        "lifespan": "Wild lifespan is not well established in a single reliable range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Eastern Australia, from Cape York Peninsula in Queensland south through coastal and near-coastal New South Wales",
    },
    "similar_birds": "The Malleefowl is another mound-building megapode, but it is smaller, mottled brown and adapted to arid mallee country rather than the brush-turkey's wetter eastern forests. Orange-footed Scrubfowl is smaller and has a different head and body pattern, with orange legs and feet. The Brush-turkey's black body, bare red head and yellow wattle make adults easy to recognise. Its habit of constructing enormous leaf-litter mounds is a particularly distinctive behavioural clue.",
    "sources": [
        "https://australian.museum/learn/animals/birds/australian-brush-turkey/",
        "https://birdlife.org.au/bird-profiles/australian-brush-turkey/",
    ],
},

{
    "name": "Australian Darter",
    "scientific": "Anhinga novaehollandiae",
    "description": "A long-necked waterbird with a dagger-like bill, the Australian Darter has a narrow body and a long tail that gives it a cormorant-like outline. Adults are dark, with pale streaking and silvery markings on the wings; males are generally darker and more uniform than females. It swims low in the water with much of its body submerged, then spears fish with its bill. After fishing it often rests with its wings spread to dry, a familiar sight beside lakes and slow-moving rivers.",
    "image": "AustralianDarter1.jpg",
    "quick_facts": {
        "family": "Anhingidae",
        "size": "About 85–90 cm",
        "weight": "Approximately 1.0–1.4 kg",
        "wingspan": "About 1.1–1.3 m",
        "diet": "Mainly fish, with some aquatic animals",
        "habitat": "Freshwater lakes, rivers, swamps, reservoirs and sheltered coastal waterways",
        "behaviour": "A skilled underwater pursuit hunter; swims with body submerged and neck held above water, then spreads wings to dry",
        "activity": "Diurnal",
        "nesting": "Nests colonially in trees or shrubs near water, using a platform of sticks; both sexes participate in care of the young",
        "breeding_season": "Varies with rainfall and region; breeding may occur in different months across Australia",
        "clutch_size": "Usually 3–5 eggs",
        "call": "Usually quiet; gives croaks, grunts and hissing sounds around colonies",
        "lifespan": "Wild lifespan is not well documented in a consistent range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Australia, including eastern, northern and southern freshwater systems; also occurs in New Guinea and nearby islands",
    },
    "similar_birds": "Little Pied Cormorant is smaller and has a shorter neck and bill, with a much more compact body. Great Cormorant is larger and heavier, with a thicker neck and a broader bill. The Darter's exceptionally slender neck and pointed bill are distinctive, especially when it swims with only the neck and head visible. Its habit of spreading its wings to dry resembles cormorants, so the long, snake-like neck is the better field mark.",
    "sources": [
        "https://en.wikipedia.org/wiki/Australasian_darter",
        "https://avibase.bsc-eoc.org/checklist.jsp?lang=EN&region=AU",
    ],
},

{
    "name": "Australian Golden Whistler",
    "scientific": "Pachycephala pectoralis",
    "description": "The male Australian Golden Whistler is a compact, thick-necked songbird with a black head, bright yellow underparts and a clean white throat bordered by black. Females and young birds are much duller, with olive-brown and grey tones that can make them less conspicuous in foliage. It occurs in forests, woodlands and dense scrub across much of Australia, often feeding in the lower and middle layers of vegetation. Its powerful, clear whistled song is one of the easiest ways to locate it.",
    "image": "AustralianGoldenWhistler1.jpg",
    "quick_facts": {
        "family": "Pachycephalidae",
        "size": "16–18 cm",
        "weight": "About 25–35 g; varies among populations",
        "wingspan": "A dependable standard range was not located",
        "diet": "Insects, spiders and other small invertebrates; also takes some fruit",
        "habitat": "Eucalypt forest, rainforest margins, woodland, scrub and well-vegetated gardens",
        "behaviour": "Forages among foliage and leaf litter, often alone or in pairs; males sing from concealed or semi-exposed perches",
        "activity": "Diurnal",
        "nesting": "Builds a shallow cup of twigs, grass and bark bound with spider web, usually in a fork or low branch",
        "breeding_season": "Generally September–January in southern Australia; timing varies by region",
        "clutch_size": "Usually 2–3 eggs",
        "call": "Loud, clear, ringing whistles and short musical phrases",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Across much of Australia, with regional forms also occurring in nearby islands and parts of the southwest Pacific",
    },
    "similar_birds": "The Rufous Whistler is generally browner and shows rufous tones rather than the Golden Whistler male's bright yellow underparts. Olive Whistler is darker and more olive-brown, and is associated with wetter forest. Female Golden Whistlers are more difficult to identify, but their compact shape, heavy head and whistled song are useful. The male's black head, white throat and yellow belly form a particularly clear combination.",
    "sources": [
        "https://en.wikipedia.org/wiki/Golden_whistler",
        "https://avibase.bsc-eoc.org/checklist.jsp?lang=EN&region=AU",
    ],
},

{
    "name": "Australian Ibis",
    "scientific": "Threskiornis molucca",
    "description": "The Australian Ibis, often called the Australian White Ibis, is a large wader with a white body, black bare head and neck, long dark legs and a long down-curved bill. In flight, black flight feathers contrast with the pale body, and a red patch beneath the wing can become more conspicuous in breeding condition. It feeds in wetlands and shallow water but has also adapted well to parks, sports grounds and urban refuse sites. Its long bill is used to probe mud and soft ground for hidden prey.",
    "image": "AustralianIbis1.jpg",
    "quick_facts": {
        "family": "Threskiornithidae",
        "size": "About 65–76 cm",
        "weight": "About 1.4–2.5 kg, with sex and population differences",
        "wingspan": "About 100–120 cm",
        "diet": "Insects, worms, crustaceans, frogs, fish, small reptiles, eggs and carrion; urban birds also take discarded food",
        "habitat": "Freshwater wetlands, floodplains, estuaries, mudflats, parks, urban waterways and rubbish tips",
        "behaviour": "Often feeds in groups, probing mud with its bill; may form large communal roosts and nesting colonies",
        "activity": "Diurnal",
        "nesting": "Builds a rough stick platform in trees or shrubs, often in colonies over or near water",
        "breeding_season": "Varies geographically and with rainfall; in southern Australia often winter to spring, with other regions breeding at different times",
        "clutch_size": "Usually 2–5 eggs",
        "call": "Generally quiet away from colonies; gives grunts, croaks and raspy calls at nesting sites",
        "lifespan": "Can exceed 20 years; longer records have been reported",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Australia, especially eastern and southern regions; also occurs in parts of New Guinea",
    },
    "similar_birds": "Straw-necked Ibis has dark iridescent wings and breast, pale underparts and straw-like feathers on the neck, unlike the Australian Ibis's largely white body. Glossy Ibis is smaller and dark chestnut with an iridescent sheen, and has a slimmer, more uniformly dark appearance. The Australian Ibis's bare black head and long down-curved bill are unmistakable at close range. In urban areas, its size and white body distinguish it from smaller herons and egrets.",
    "sources": [
        "https://australian.museum/learn/animals/birds/australian-white-ibis/",
        "https://en.wikipedia.org/wiki/Australian_white_ibis",
    ],
},

{
    "name": "Australian King-Parrot",
    "scientific": "Alisterus scapularis",
    "description": "A large forest parrot with a long, broad tail, the Australian King-Parrot is one of the few Australian parrots in which the adult male is almost entirely red below and green above. Females are mainly green, with a red belly patch and a different wing pattern. It moves through rainforest, wet forest, woodland and suburban gardens along eastern Australia, feeding quietly in the canopy. Its strong bill and climbing feet allow it to work through branches while handling seeds, fruits and flowers.",
    "image": "AustralianKing-Parrot1.jpg",
    "quick_facts": {
        "family": "Psittaculidae",
        "size": "About 41–43 cm",
        "weight": "About 174–285 g, varying by sex and subspecies",
        "wingspan": "Wing chord about 18.5–22.7 cm; full wingspan range is not consistently reported",
        "diet": "Seeds, fruits, berries, nuts, flowers and buds",
        "habitat": "Rainforest, wet sclerophyll forest, woodland, forest edges and tree-lined gardens",
        "behaviour": "Usually seen singly, in pairs or small groups; climbs through canopy and may visit gardens and feeders",
        "activity": "Diurnal",
        "nesting": "Nests in deep tree hollows, often high in mature trees",
        "breeding_season": "Usually September–January, with regional variation",
        "clutch_size": "Usually 3–6 eggs",
        "call": "Loud, shrill flight calls and harsh metallic screeches; perched birds also give softer whistles",
        "lifespan": "Can live for decades; a precise wild average is not established",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Eastern Australia, from northeastern Queensland through New South Wales and the Australian Capital Territory to Victoria",
    },
    "similar_birds": "Crimson Rosella is more brightly patterned, with blue cheeks and blue wings, and does not show the King-Parrot male's solid red head and underparts. Female King-Parrots are mostly green and can be confused with other large green parrots, but their red belly patch and long tail help. Red-winged Parrot is more slender and has a prominent red wing patch rather than the King-Parrot's red head and body. The King-Parrot's large size and forest association are useful additional clues.",
    "sources": [
        "https://en.wikipedia.org/wiki/Australian_king_parrot",
        "https://avibase.bsc-eoc.org/checklist.jsp?lang=EN&region=AU",
    ],
},

{
    "name": "Australian Magpie",
    "scientific": "Gymnorhina tibicen",
    "description": "The Australian Magpie is a robust, long-legged songbird with bold black-and-white plumage and a strong pale bill. Adult males and females differ in the pattern of white on the nape and back, while young birds are browner and less sharply marked. It is especially common in open woodland, grassland, farmland, parks and suburban lawns where it can forage on the ground. Its rich, flute-like warbling song is distinctive, and breeding adults may defend the area around their nest with swooping displays.",
    "image": "AustralianMagpie1.jpg",
    "quick_facts": {
        "family": "Artamidae",
        "size": "About 36–44 cm",
        "weight": "About 220–350 g; varies with sex and population",
        "wingspan": "About 65–85 cm",
        "diet": "Insects, earthworms, spiders, small reptiles, small mammals, eggs and some seeds",
        "habitat": "Open woodland, grassland, farmland, parks, sports fields and suburban gardens",
        "behaviour": "Often forages on the ground in family groups; maintains territories and has complex social relationships",
        "activity": "Diurnal",
        "nesting": "The female builds a bowl-shaped stick nest high in a tree; both parents feed the young",
        "breeding_season": "Usually winter to spring in southern Australia, with timing varying regionally",
        "clutch_size": "Usually 2–5 eggs",
        "call": "Rich, melodious warbling phrases, often given by several birds in a group",
        "lifespan": "Wild individuals can live for more than 20 years",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Across most of Australia, including Tasmania; absent from the most arid central regions",
    },
    "similar_birds": "The Magpie-lark is much smaller, with a thinner bill and a different black-and-white pattern on the face and wings. Pied Butcherbird has a heavier hooked bill and a different arrangement of black and white, with a more compact body. The Australian Magpie is larger and more ground-oriented than both, often walking across lawns while searching for prey. Its rich, complex warbling song is a particularly useful clue.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/australian-magpie-gymnorhina-tibicen",
        "https://en.wikipedia.org/wiki/Australian_magpie",
    ],
},

{
    "name": "Australian Pelican",
    "scientific": "Pelecanus conspicillatus",
    "description": "The Australian Pelican is a huge waterbird with a long bill, an enormous expandable throat pouch and broad black-and-white wings. Its pale body and striking black flight feathers make it easy to identify both at rest and in flight. It occurs on inland lakes, rivers, estuaries and coastal waters, often gathering in large groups where fish are plentiful. It catches fish by dipping its bill into the water and using the pouch as a scoop, then drains the water before swallowing the prey.",
    "image": "AustralianPelican1.jpg",
    "quick_facts": {
        "family": "Pelecanidae",
        "size": "About 1.6–1.9 m long",
        "weight": "About 4–8.2 kg",
        "wingspan": "About 2.3–2.5 m",
        "diet": "Mainly fish; also takes aquatic invertebrates and occasionally other small animals",
        "habitat": "Freshwater lakes, rivers, reservoirs, estuaries, coastal lagoons and sheltered marine waters",
        "behaviour": "Highly social; often feeds cooperatively and travels in flocks, sometimes soaring for long periods",
        "activity": "Diurnal",
        "nesting": "Nests in colonies on islands or secluded ground, using a shallow scrape or simple nest lined with vegetation",
        "breeding_season": "Opportunistic and strongly influenced by rainfall and water levels; large inland colonies may form after floods",
        "clutch_size": "Usually 1–3 eggs",
        "call": "Usually quiet away from colonies; gives low grunts and croaks at breeding sites",
        "lifespan": "Can live for several decades; wild longevity records exceed 20 years",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Throughout Australia, including inland waterways and coastal regions; also New Guinea and nearby islands",
    },
    "similar_birds": "The Spot-billed Pelican is smaller and has spotted markings on the upper mandible, with a different distribution centred on South and Southeast Asia. The Great White Pelican is also large but has a different wing pattern and does not share the Australian Pelican's characteristic black-and-white contrast. Cormorants are much slimmer, have narrower bills and lack the huge throat pouch. The Australian Pelican's enormous size and pink bill are strong identification features.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/australian-pelican-pelecanus-conspicillatus",
        "https://australian.museum/learn/animals/birds/australian-pelican/",
    ],
},

{
    "name": "Australian Raven",
    "scientific": "Corvus coronoides",
    "description": "A large, glossy black corvid with a heavy bill, pale eyes and long throat feathers, the Australian Raven is often recognised by the shaggy hackles that flare when it calls. It inhabits woodland, forest, farmland and urban areas across much of southern and eastern Australia. The species is an adaptable omnivore, feeding on invertebrates, carrion, seeds, fruit and small animals, often searching on the ground. Pairs defend territories and build large stick nests in trees.",
    "image": "AustralianRaven1.jpg",
    "quick_facts": {
        "family": "Corvidae",
        "size": "About 46–53 cm",
        "weight": "About 430–820 g, with regional and sex differences",
        "wingspan": "About 1 m",
        "diet": "Insects, earthworms, carrion, eggs, nestlings, small vertebrates, seeds, fruit and human food scraps",
        "habitat": "Woodland, forest, farmland, coastal areas, parks and suburbs",
        "behaviour": "Usually seen in pairs or family groups; territorial and highly adaptable, with much foraging on the ground",
        "activity": "Diurnal",
        "nesting": "Builds a large, untidy bowl or platform of sticks in a tree, lined with grasses, bark or feathers",
        "breeding_season": "Usually late winter to spring, varying with region",
        "clutch_size": "Usually 3–6 eggs",
        "call": "A characteristic slow, descending series of resonant 'ah-ah-ah-aaaah' notes; throat hackles are flared while calling",
        "lifespan": "Wild longevity records exceed 20 years",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Much of southern and eastern Australia, including Tasmania; less common in the far north and arid interior",
    },
    "similar_birds": "Little Raven is smaller and has a shorter, less shaggy throat, while its call differs in rhythm and tone. Torresian Crow is more typical of northern Australia and has different voice and throat-feather proportions. Australian Raven's long hackles are especially obvious when the bird calls, but size and eye colour alone are not sufficient for reliable identification. Range and vocalisations should be considered together when separating Australian corvids.",
    "sources": [
        "https://birdlife.org.au/bird-profiles/australian-raven",
        "https://australian.museum/learn/animals/birds/australian-raven/",
    ],
},

{
    "name": "Australian Wood Duck",
    "scientific": "Chenonetta jubata",
    "description": "Also called the Maned Duck, the Australian Wood Duck is a grazing duck with a relatively upright stance and a short, dark bill. The male has a dark brown head with a small mane-like crest, a grey body and a black belly; the female has a paler head with pale stripes through the face. It spends much of its time on grassland and open fields near freshwater, rather than feeding exclusively on the water. It nests in tree hollows, and newly hatched ducklings may leap from the hollow to the ground and follow their parents.",
    "image": "AustralianWoodDuck1.jpg",
    "quick_facts": {
        "family": "Anatidae",
        "size": "44–50 cm",
        "weight": "About 500–900 g",
        "wingspan": "About 75–85 cm",
        "diet": "Grasses, clover, herbs, seeds and some insects and other small invertebrates",
        "habitat": "Open grassland, flooded pasture, wetlands, dams, farm paddocks, parks and open woodland",
        "behaviour": "Often grazes in pairs or flocks on land; forms lasting pair bonds and uses tree hollows for nesting",
        "activity": "Diurnal",
        "nesting": "Nests in tree hollows, often near water; ducklings leave the cavity soon after hatching",
        "breeding_season": "Often September–November in southern Australia, but varies with rainfall and region",
        "clutch_size": "Usually 8–11 eggs",
        "call": "Female gives a nasal, rising call; male has a shorter, higher-pitched call",
        "lifespan": "Wild lifespan is not well documented in a consistent range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Across much of Australia, including Tasmania; most common in the east and southeast",
    },
    "similar_birds": "Whistling-ducks are generally more upright in the water and have longer necks, while the Australian Wood Duck often grazes on land. Maned males have a dark brown head and black belly, a combination unlike the usual plumage of Pacific Black Duck. Female Wood Ducks can be confused with other brown ducks, but their pale facial stripes and grey body are useful. The species' frequent use of open grassy areas is another helpful clue.",
    "sources": [
        "https://australian.museum/learn/animals/birds/australian-wood-duck/",
        "https://bwvp.ecolinc.vic.edu.au/fieldguide/fauna/australian-wood-duck",
    ],
},

{
    "name": "Azure-winged Magpie",
    "scientific": "Cyanopica cyanus",
    "description": "A slender, long-tailed magpie with a glossy black cap, pale grey body and striking blue wings and tail, the Azure-winged Magpie is often seen in noisy, mobile groups. It inhabits open woodland, orchards, parks and scrub with scattered trees, where it searches both branches and the ground for food. Its social nature is conspicuous, with groups calling frequently as they move between feeding sites. The blue flight feathers and unusually long tail give it a distinctive outline in flight.",
    "image": "Azure-WingedMagpie1.jpg",
    "quick_facts": {
        "family": "Corvidae",
        "size": "About 31–35 cm, including the long tail",
        "weight": "About 65–100 g",
        "wingspan": "A reliable standard range was not located",
        "diet": "Insects, fruit, seeds, small vertebrates and eggs",
        "habitat": "Open woodland, scrub, orchards, parks and cultivated landscapes with scattered trees",
        "behaviour": "Highly social; often forages and roosts in flocks and gives frequent contact calls",
        "activity": "Diurnal",
        "nesting": "Builds a cup-shaped nest of twigs and plant material in a tree or large shrub",
        "breeding_season": "Usually spring and early summer in the northern part of its range",
        "clutch_size": "Usually 5–8 eggs",
        "call": "A variety of nasal, chattering and squeaky calls, often given continuously by groups",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Eastern Asia, especially China, Korea, Japan and parts of Mongolia and adjacent regions",
    },
    "similar_birds": "The Eurasian Magpie is larger, black-and-white rather than grey-and-blue, and has a different wing pattern. The Red-billed Blue Magpie is much larger, has a red bill and legs, and carries a very long graduated tail. Azure-winged Magpie is more compact and has a clear black cap with blue wings and tail. Its habit of travelling in noisy flocks is also characteristic.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/asian-azure-winged-magpie-cyanopica-cyanus",
        "https://en.wikipedia.org/wiki/Azure-winged_magpie",
    ],
},

{
    "name": "Baltimore Oriole",
    "scientific": "Icterus galbula",
    "description": "The Baltimore Oriole is a medium-sized songbird with a sharply pointed bill and striking orange-and-black plumage. Adult males have a black head, back and wings, with vivid orange on the breast, shoulders and rump; females and young birds are more yellow-orange and olive. It breeds in open deciduous woodland, parks and river corridors, often high in leafy trees. The female weaves a hanging pouch nest from plant fibres, suspended from the end of a branch.",
    "image": "BaltimoreOriole1.jpg",
    "quick_facts": {
        "family": "Icteridae",
        "size": "About 17–22 cm",
        "weight": "About 30–40 g",
        "wingspan": "About 23–30 cm",
        "diet": "Caterpillars, beetles, other insects, fruit and nectar",
        "habitat": "Open deciduous woodland, forest edges, river corridors, orchards and parks",
        "behaviour": "Forages among foliage and visits flowering or fruiting trees; migrates over long distances",
        "activity": "Diurnal",
        "nesting": "Female weaves a deep hanging pouch from plant fibres, grasses and other flexible material, usually suspended from a high branch",
        "breeding_season": "May–July in much of the breeding range",
        "clutch_size": "Usually 3–7 eggs",
        "call": "Clear, fluty whistles and a sharp chattering call",
        "lifespan": "Wild lifespan varies; several years is typical for surviving adults, with older records known",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Breeds in eastern and central North America, from southern Canada through the eastern United States; winters mainly in Central America and northern South America",
    },
    "similar_birds": "The Orchard Oriole is smaller and slimmer, with chestnut rather than bright orange underparts in the adult male. Bullock's Oriole has a different facial pattern, including a dark eye-line and white wing patch, and breeds farther west. Female Baltimore Orioles are yellow-orange and can be confused with other orioles, but their wing pattern and range help. The hanging pouch nest is a strong clue when the bird itself is not visible.",
    "sources": [
        "https://www.allaboutbirds.org/guide/Baltimore_Oriole/lifehistory",
        "https://www.allaboutbirds.org/guide/baltimore_oriole/id",
    ],
},

{
    "name": "Barn Owl",
    "scientific": "Tyto alba",
    "description": "The Barn Owl is a pale, long-winged owl with a distinctive heart-shaped facial disc and dark eyes. Its upperparts are mottled buff and grey, while the underparts are often pale and may be white or lightly speckled depending on the population. It hunts over open farmland, grassland and marshes, usually quartering low and listening for small mammals moving through vegetation. Unlike many owls, it does not give a typical hooting call; its harsh screech is much more characteristic.",
    "image": "BarnOwl1.jpg",
    "quick_facts": {
        "family": "Tytonidae",
        "size": "About 32–40 cm",
        "weight": "About 250–620 g, varying by sex and subspecies",
        "wingspan": "About 80–110 cm; regional forms differ",
        "diet": "Mainly small mammals, especially mice, voles and shrews; also takes small birds and other animals",
        "habitat": "Open farmland, grassland, marshes, savanna, plantations and open country near suitable roost sites",
        "behaviour": "Hunts by low, buoyant flight and uses acute hearing to locate prey; often roosts in cavities or buildings",
        "activity": "Mostly nocturnal, with activity around dusk and dawn",
        "nesting": "Uses cavities in trees, cliffs and buildings, including barns and nest boxes; does not build a substantial nest",
        "breeding_season": "Varies widely with climate and prey availability; may breed for much of the year in tropical regions",
        "clutch_size": "Usually 3–7 eggs, sometimes more when food is abundant",
        "call": "A long, harsh screech; also gives hisses, clicks and softer contact calls",
        "lifespan": "Average wild lifespan is often only a few years, though individuals can live much longer",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Occurs across much of the world, including Europe, Africa, Asia, the Americas and Australia; absent from Antarctica and some remote islands",
    },
    "similar_birds": "Typical eared owls have visible ear tufts and rounder facial discs, unlike the Barn Owl's smooth head and heart-shaped face. Grass Owls are similar in shape but are associated with tropical grasslands and differ in facial and underpart patterning. The Barn Owl's pale face, dark eyes and long, rounded wings are useful marks in flight. Its screech, rather than a hoot, is another helpful clue.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/common-barn-owl-Tyto-alba",
        "https://en.wikipedia.org/wiki/Barn_owl",
    ],
},

{
    "name": "Bay-Backed Shrike",
    "scientific": "Lanius vittatus",
    "description": "A small shrike with a compact body, hooked bill and long tail, the Bay-backed Shrike has a rich chestnut or bay patch across the back and a dark facial mask. Its pale underparts and grey crown contrast with the warm back, while the wings show a distinct dark pattern. It inhabits scrub, thorny bushes, open woodland and cultivated country, often using exposed twigs or wires as hunting perches. Like other shrikes, it watches for prey and makes short, direct attacks from its lookout.",
    "image": "Bay-BackedShrike1.jpg",
    "quick_facts": {
        "family": "Laniidae",
        "size": "About 17 cm",
        "weight": "Approximately 25–35 g; published figures vary",
        "wingspan": "A dependable standard range was not located",
        "diet": "Large insects, lizards, small birds and other small vertebrates",
        "habitat": "Dry scrub, thorn forest, open woodland, farmland and village edges",
        "behaviour": "Hunts from exposed perches and may impale prey on thorns or barbed wire for storage",
        "activity": "Diurnal",
        "nesting": "Builds a cup-shaped nest of grass, twigs and plant fibres in a thorny bush or small tree",
        "breeding_season": "Generally spring and summer in much of its range; timing varies regionally",
        "clutch_size": "Usually 3–5 eggs",
        "call": "Harsh, chattering notes and short whistles; may imitate other birds",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Indian subcontinent, especially India and adjoining regions; also occurs in parts of Pakistan and Nepal",
    },
    "similar_birds": "The Long-tailed Shrike is larger and usually has a grey head, black mask and rufous upperparts without the Bay-backed Shrike's sharply defined chestnut back patch. Isabelline and Brown Shrikes are more variable in colour and often show different head and wing patterns. The Bay-backed Shrike's small size, chestnut back and black facial mask form a useful combination. Its dry scrub habitat and upright hunting posture also help narrow an identification.",
    "sources": [
        "https://stateofindiasbirds.in/species/2025/babshr1/",
        "https://en.wikipedia.org/wiki/Bay-backed_shrike",
    ],
},

{
    "name": "Black Bulbul",
    "scientific": "Hypsipetes leucocephalus",
    "description": "The Black Bulbul is a medium-sized, active bulbul with a slim body, slightly crested head and bright red bill and legs. Its plumage is usually dark slate-grey to blackish, though the exact shade varies among populations; some forms have a pale or white head. It is most often found in wooded hills, forest edges and fruiting trees, where it moves rapidly through the canopy. Flocks can be noisy, giving a variety of whistles and chattering notes as they travel.",
    "image": "BlackBulbul1.jpg",
    "quick_facts": {
        "family": "Pycnonotidae",
        "size": "About 23–25 cm",
        "weight": "About 35–50 g; regional values vary",
        "wingspan": "A reliable standard range was not located",
        "diet": "Fruits and berries, with insects and other small invertebrates also taken",
        "habitat": "Hill forest, evergreen woodland, forest edges, plantations and wooded gardens",
        "behaviour": "Active and social; often travels in small flocks and gathers at fruiting trees",
        "activity": "Diurnal",
        "nesting": "Builds a cup-shaped nest of moss, fibres and fine plant material in a tree or shrub",
        "breeding_season": "Generally spring and summer in the Himalayan and hill ranges; timing varies by region",
        "clutch_size": "Usually 2–3 eggs",
        "call": "Loud, varied whistles, squeaks and chattering notes",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Himalayas and northeastern India east through Myanmar and much of mainland Southeast Asia; also parts of China and nearby regions",
    },
    "similar_birds": "Red-whiskered Bulbul has a prominent red cheek patch and red vent, with a white cheek and black crest. Red-vented Bulbul is smaller and has a distinct red patch beneath the tail. The Black Bulbul's red bill and legs, dark body and often obvious crest are useful field marks. Some regional forms have pale heads, so plumage should be interpreted with location and voice in mind.",
    "sources": [
        "https://stateofindiasbirds.in/species/blabul1/",
        "https://en.wikipedia.org/wiki/Black_bulbul",
    ],
},

{
    "name": "Black Drongo",
    "scientific": "Dicrurus macrocercus",
    "description": "The Black Drongo is a glossy black bird with a deeply forked tail, a strong bill and a small pale spot near the gape. It is a familiar bird of open country, farmland and village edges, where it often sits conspicuously on wires, fence posts or the backs of grazing animals. It catches insects in the air or picks them from the ground, and is famous for aggressively driving larger birds away from its territory. Its varied calls include sharp metallic notes and clear whistles.",
    "image": "BlackDrongo1.jpg",
    "quick_facts": {
        "family": "Dicruridae",
        "size": "About 28 cm",
        "weight": "About 40–60 g",
        "wingspan": "About 35–40 cm",
        "diet": "Grasshoppers, beetles, termites, dragonflies, bees, wasps and other insects",
        "habitat": "Open farmland, grassland, scrub, woodland edges, plantations and settlements",
        "behaviour": "Bold and territorial; often hawks insects from an exposed perch and attacks much larger intruders",
        "activity": "Diurnal",
        "nesting": "Builds a shallow cup of fine twigs in a tree fork; both sexes participate in nest building and care",
        "breeding_season": "Varies geographically; in southern India mainly February–March, with later breeding in other regions",
        "clutch_size": "Usually 3–5 eggs",
        "call": "Harsh metallic 'schweep' notes, rattles, whistles and varied mimicry",
        "lifespan": "Wild lifespan is not well documented in a reliable range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Widespread across the Indian subcontinent and much of South and Southeast Asia",
    },
    "similar_birds": "Ashy Drongo is grey rather than glossy black and often has red eyes. White-bellied Drongo has a clear white belly and vent, and is usually smaller. The Black Drongo's deeply forked tail and small white gape spot are useful marks, although the tail fork can be less obvious during moult. Its fearless mobbing behaviour around open fields is another characteristic clue.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/black-drongo-dicrurus-macrocercus",
        "https://en.wikipedia.org/wiki/Black_drongo",
    ],
},

{
    "name": "Black Kite",
    "scientific": "Milvus migrans",
    "description": "The Black Kite is a medium-sized raptor with long, angled wings, a relatively slender body and a shallowly forked tail. Adults are mostly dark brown, with paler streaking on the head and body; the bill is hooked but comparatively small. It is an adaptable scavenger and hunter, frequently circling over towns, rubbish sites, farmland and waterways while searching for food. Its buoyant soaring flight and frequent use of rising air currents make it a familiar sight over many cities.",
    "image": "BlackKite1.jpg",
    "quick_facts": {
        "family": "Accipitridae",
        "size": "About 48–60 cm",
        "weight": "About 500–1,000 g, varying among subspecies",
        "wingspan": "About 130–155 cm",
        "diet": "Carrion, fish, insects, small mammals, birds, reptiles and discarded food",
        "habitat": "Open woodland, farmland, wetlands, coasts, towns and cities",
        "behaviour": "Often soars in groups and scavenges opportunistically; may snatch food from the ground or water surface",
        "activity": "Diurnal",
        "nesting": "Builds a stick nest in a tree or on a cliff or building ledge; may reuse and add to old nests",
        "breeding_season": "Varies widely; resident populations breed in different months according to region and climate",
        "clutch_size": "Usually 2–3 eggs",
        "call": "A high, plaintive whistling 'wheee-oo' or 'peee-yow' call",
        "lifespan": "Wild lifespan varies; individuals can live for more than a decade",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Widespread across Europe, Africa, Asia and Australia, with resident and migratory populations; introduced populations occur in some regions",
    },
    "similar_birds": "The Red Kite has a more deeply forked tail, often with reddish tones, and a more strikingly patterned underwing. Brahminy Kite adults have a white head and breast with rich chestnut body plumage. The Black Kite is usually darker and more uniformly brown, with a shallower tail fork. Juvenile kites can be difficult to identify, so wing shape, tail shape and local range should be considered together.",
    "sources": [
        "https://en.wikipedia.org/wiki/Black_kite",
        "https://datazone.birdlife.org/species/factsheet/black-kite-milvus-migrans",
    ],
},

{
    "name": "Black Redstart",
    "scientific": "Phoenicurus ochruros",
    "description": "The Black Redstart is a small, active chat with a dark body and a bright rusty-red tail that is frequently flicked or quivered. Adult males are usually charcoal-grey to blackish with a pale wing panel, while females and young birds are browner and more subdued. It breeds on rocky slopes, cliffs and buildings, and in some regions has adapted to industrial and urban landscapes. It often perches on exposed ledges before dropping to the ground to catch insects.",
    "image": "BlackRedstart1.jpg",
    "quick_facts": {
        "family": "Muscicapidae",
        "size": "About 14–15 cm",
        "weight": "About 14–20 g",
        "wingspan": "About 23–26 cm",
        "diet": "Insects, spiders and other small invertebrates; berries and seeds are also eaten",
        "habitat": "Rocky slopes, cliffs, scree, open woodland, quarries, industrial areas and towns",
        "behaviour": "Frequently flicks its rusty tail and makes short flights from exposed perches to catch prey",
        "activity": "Diurnal",
        "nesting": "Nests in cavities and crevices in rocks, walls and buildings, using grass, moss and other material",
        "breeding_season": "Spring and summer in the breeding range, usually April–July in much of Europe",
        "clutch_size": "Usually 4–6 eggs",
        "call": "A sharp ticking alarm and a short, scratchy song with a high, thin opening note",
        "lifespan": "Wild lifespan is not well documented in a consistent range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Breeds across Europe, North Africa and much of temperate Asia; winters in parts of southern Europe, North Africa and South Asia",
    },
    "similar_birds": "Common Redstart has a brighter orange-red breast and a more contrasting white forehead in the adult male. Female Black Redstarts are brownish but retain the characteristic red tail and often show a pale wing panel. Stonechats are chunkier and have a different head and throat pattern, without the Black Redstart's conspicuous red tail. Tail-flicking and its preference for rocky or built environments are useful clues.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/black-redstart-phoenicurus-ochruros",
        "https://en.wikipedia.org/wiki/Black_redstart",
    ],
},

{
    "name": "Black-breasted Weaver",
    "scientific": "Ploceus benghalensis",
    "description": "The Black-breasted Weaver is a small, stocky weaver with a strong conical bill and a short tail. Breeding males develop a dark blackish breast and face, contrasting with yellow on the head and body; females and non-breeding birds are much duller. It occurs in grassland, reedbeds, marsh edges and cultivated areas, especially where tall grasses provide nesting material. Like other weavers, it is an active seed-eater and constructs a woven nest suspended from vegetation.",
    "image": "Black-BreastedWeaver1.jpg",
    "quick_facts": {
        "family": "Ploceidae",
        "size": "About 13–14 cm",
        "weight": "About 15–25 g; published values vary",
        "wingspan": "A reliable standard range was not located",
        "diet": "Grass seeds and other seeds; insects are also taken, especially during breeding",
        "habitat": "Tall grassland, reedbeds, marsh edges, wet cultivation and grassy floodplains",
        "behaviour": "Often forms flocks outside the breeding season; males display and build woven nests during breeding",
        "activity": "Diurnal",
        "nesting": "Male weaves a suspended, retort-shaped nest from grass strips, usually attached to reeds or tall grass",
        "breeding_season": "Monsoon and post-monsoon periods in much of the Indian range; timing varies with rainfall",
        "clutch_size": "Usually 2–4 eggs",
        "call": "Short, buzzy chirps and chattering notes, especially around colonies",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Indian subcontinent, especially northern and eastern India, Nepal and Bangladesh; local occurrence depends on suitable grassland and wetland habitat",
    },
    "similar_birds": "Baya Weaver is more widespread and often larger, with a more strongly patterned breeding male and a distinctive hanging nest with a long entrance tube. Streaked Weaver has streaked underparts and a different head pattern. The Black-breasted Weaver's dark breast in breeding plumage is its strongest mark, but females and non-breeding birds require closer attention to bill shape and overall structure. Habitat and nesting colony are particularly useful supporting clues.",
    "sources": [
        "https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf#page=171",
        "https://en.wikipedia.org/wiki/Black-breasted_weaver",
    ],
},

{
    "name": "Black-Crowned Night Heron",
    "scientific": "Nycticorax nycticorax",
    "description": "A compact, thick-set heron with a short neck, heavy bill and relatively short legs, the Black-crowned Night Heron has a black crown and back, pale grey wings and white underparts. Adults in breeding plumage show two or three long white plumes extending from the back of the head. It roosts by day in trees or dense vegetation and often feeds at dusk or during the night along wetlands, ponds and slow rivers. Its patient hunting style contrasts with the more active daytime movements of many other herons.",
    "image": "Black-CrownedNightHeron1.jpg",
    "quick_facts": {
        "family": "Ardeidae",
        "size": "About 58–66 cm",
        "weight": "About 500–800 g",
        "wingspan": "About 105–112 cm",
        "diet": "Fish, amphibians, aquatic insects, crustaceans, small reptiles and occasionally small birds or mammals",
        "habitat": "Freshwater marshes, lakes, rivers, mangroves, estuaries, rice fields and urban ponds",
        "behaviour": "Often roosts communally in trees by day and feeds alone or in loose groups at night",
        "activity": "Mostly nocturnal and crepuscular; may feed by day during breeding",
        "nesting": "Nests colonially in trees, shrubs or reedbeds; builds a platform of sticks and twigs",
        "breeding_season": "Varies by region and water conditions; may breed in different seasons across its global range",
        "clutch_size": "Usually 3–5 eggs",
        "call": "A harsh, barking 'quawk' call, especially when disturbed or flying from a roost",
        "lifespan": "Wild lifespan is not well documented in a consistent range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Widespread across the Americas, Europe, Africa, Asia and parts of Oceania; occurs in suitable wetlands on every continent except Antarctica",
    },
    "similar_birds": "Striated Heron is smaller and slimmer, with a longer-looking neck and streaked neck and breast. Pond Herons are much smaller and show a different seasonal plumage, often appearing brown and streaked at rest. The Black-crowned Night Heron's stocky shape, red eye, black crown and grey wings are distinctive in good views. Its habit of roosting by day and feeding at dusk or night is an important behavioural clue.",
    "sources": [
        "https://www.allaboutbirds.org/guide/Black-crowned_Night-Heron/lifehistory",
        "https://heronconservation.org/herons-of-the-world/list/black-crowned-night-heron/",
    ],
},

{
    "name": "Black-faced Cuckooshrike",
    "scientific": "Coracina novaehollandiae",
    "description": "A sleek, medium-large Australian bird with a black face and throat, blue-grey back and wings, and pale underparts, the Black-faced Cuckooshrike is neither a cuckoo nor a shrike. Its broad bill and long wings give it a distinctive profile, and its flight is an undulating alternation of flapping and gliding. It occurs in many wooded habitats, from open forest and woodland to suburban streets, and often perches on exposed branches or wires. On landing it characteristically shuffles its wings, which has earned it the name 'Shufflewing'.",
    "image": "Black-FacedCuckooshrike1.jpg",
    "quick_facts": {
        "family": "Campephagidae",
        "size": "About 32–35 cm",
        "weight": "About 86–148 g",
        "wingspan": "A standard range was not located",
        "diet": "Insects and other invertebrates, plus some fruit and seeds",
        "habitat": "Woodland, open forest, forest edges, farmland and suburban areas; generally avoids dense rainforest",
        "behaviour": "Often seen singly, in pairs or family groups; flies with an undulating pattern and shuffles wings after landing",
        "activity": "Diurnal",
        "nesting": "Builds a small shallow saucer of sticks and bark bound with spider web, usually in a tree fork",
        "breeding_season": "Usually August–February in much of Australia; varies in arid regions",
        "clutch_size": "Usually 2–3 eggs",
        "call": "Soft churring or warbling 'creearck' notes, with other sharp calls",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Across most of Australia, including Tasmania; also occurs in New Guinea and nearby islands",
    },
    "similar_birds": "White-bellied Cuckooshrike is smaller and has a cleaner white belly with a different facial pattern. Black-naped Cuckooshrike is smaller and has a black nape rather than the extensive black face and throat. The Black-faced Cuckooshrike's large size, black mask and blue-grey upperparts are useful marks. Its characteristic wing-shuffling after landing is particularly helpful when observed at close range.",
    "sources": [
        "https://birdsqueensland.org.au/bird/black-faced-cuckoo-shrike/",
        "https://en.wikipedia.org/wiki/Black-faced_cuckoo-shrike",
    ],
},

{
    "name": "Black-Headed Ibis",
    "scientific": "Threskiornis melanocephalus",
    "description": "The Black-headed Ibis is a large white ibis with a bare black head and neck, a long down-curved bill and dark legs. Adults often show a dark patch on the shoulder and black flight feathers that contrast with the white body in flight. It feeds in shallow wetlands, flooded fields and marshes, probing soft mud for aquatic prey. It may gather in large groups at feeding sites and forms colonies when breeding.",
    "image": "Black-HeadedIbis1.jpg",
    "quick_facts": {
        "family": "Threskiornithidae",
        "size": "About 68–75 cm",
        "weight": "About 1.2–1.8 kg; published values vary",
        "wingspan": "About 1.1–1.25 m",
        "diet": "Fish, frogs, crustaceans, aquatic insects, molluscs and other small animals",
        "habitat": "Freshwater wetlands, marshes, flooded grassland, rice fields, reservoirs and shallow lakes",
        "behaviour": "Usually feeds by probing mud and shallow water; often forms flocks and nests colonially",
        "activity": "Diurnal",
        "nesting": "Builds a stick platform in trees, shrubs or reedbeds, often in mixed colonies with other waterbirds",
        "breeding_season": "Varies with rainfall and region; often linked to the monsoon and seasonal flooding",
        "clutch_size": "Usually 2–4 eggs",
        "call": "Generally quiet while feeding; gives grunts, croaks and harsher calls around colonies",
        "lifespan": "Wild lifespan is not well documented in a consistent range",
        "conservation_status": "🟡 Near Threatened (NT)",
        "where_to_find": "India, Sri Lanka, Nepal, Bangladesh, Myanmar and parts of mainland Southeast Asia; local distribution is closely tied to wetlands",
    },
    "similar_birds": "Australian White Ibis has a similar white body and black bare head, but occurs in Australia and has different details of bare skin and bill shape. Red-naped Ibis is dark brown with a bare red head and neck, making it much darker overall. The Black-headed Ibis is almost entirely white with a black head and long down-curved bill. Its preference for shallow freshwater wetlands and flooded fields is another useful clue.",
    "sources": [
        "https://stateofindiasbirds.in/species/kl-blhibi1/",
        "https://en.wikipedia.org/wiki/Black-headed_ibis",
    ],
},

{
    "name": "Black-Hooded Oriole",
    "scientific": "Oriolus xanthornus",
    "description": "The Black-hooded Oriole is a striking yellow oriole with a black head and breast, dark wings and a strong pinkish-red bill. Females and young birds are duller, and juveniles may show streaking on the underparts and a less complete dark hood. It inhabits open broadleaved forest, wooded farmland, plantations and well-treed gardens, feeding among the canopy. Its clear, fluty whistles are often heard before the bird is seen.",
    "image": "Black-HoodedOriole1.jpg",
    "quick_facts": {
        "family": "Oriolidae",
        "size": "About 25 cm",
        "weight": "About 50–80 g; values vary",
        "wingspan": "A dependable standard range was not located",
        "diet": "Fruit, berries, nectar, caterpillars and other insects",
        "habitat": "Open broadleaved forest, woodland, plantations, gardens and tree-rich farmland",
        "behaviour": "Usually forages in the canopy, singly or in pairs; may move between fruiting trees",
        "activity": "Diurnal",
        "nesting": "Builds a deep cup suspended from a forked branch, woven from plant fibres and other flexible material",
        "breeding_season": "Varies by region; commonly spring and early summer in much of the Indian range",
        "clutch_size": "Usually 2–3 eggs",
        "call": "Clear, mellow whistles and harsher chattering notes",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Indian subcontinent, including India, Sri Lanka, Nepal and Bangladesh, east through parts of Myanmar",
    },
    "similar_birds": "Black-naped Oriole is usually larger and has a black eye-stripe or nape marking rather than the Black-hooded Oriole's extensive black hood and breast. Indian Golden Oriole is bright yellow with a black eye-mask and wings but lacks the broad black breast. Juvenile orioles are much duller and may be difficult to separate without close attention to head pattern and bill colour. The Black-hooded Oriole's pinkish bill and dark breast are useful adult field marks.",
    "sources": [
        "https://stateofindiasbirds.in/species/blhori1/",
        "https://en.wikipedia.org/wiki/Black-hooded_oriole",
    ],
},

{
    "name": "Black-naped Monarch",
    "scientific": "Hypothymis azurea",
    "description": "A small, elegant monarch flycatcher with a slim bill, longish tail and a striking blue-and-black pattern in the adult male. Males are mainly bright blue with a black nape band and black throat patch, while females are duller blue-grey or brownish-grey and lack the bold black markings. It inhabits broadleaved forest, wooded gardens and shaded plantations, where it makes short sallies after insects. Its clear whistles and active movements often reveal it in the mid-storey of trees.",
    "image": "Black-NapedMonarch1.jpg",
    "quick_facts": {
        "family": "Monarchidae",
        "size": "About 16 cm",
        "weight": "About 8–12 g",
        "wingspan": "A reliable standard range was not located",
        "diet": "Small flying insects and other arthropods",
        "habitat": "Broadleaved forest, forest edges, plantations, wooded gardens and bamboo thickets",
        "behaviour": "Often forages in the middle storey, making short sallies from perches; usually alone or in pairs",
        "activity": "Diurnal",
        "nesting": "Builds a small cup nest suspended from a fork or slender branch, often bound with spider web",
        "breeding_season": "Varies geographically; generally spring and summer in northern parts of its range",
        "clutch_size": "Usually 2–3 eggs",
        "call": "Clear, high-pitched whistles and short repeated notes",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South and Southeast Asia, including India, Sri Lanka, Nepal, Bangladesh, Myanmar and farther east",
    },
    "similar_birds": "Asian Paradise-Flycatcher is larger and has a much longer tail, especially in adult males. Black-naped Blue Flycatcher is a different, usually more compact flycatcher with different facial markings and a different pattern of blue. Male Black-naped Monarchs show a clear black nape and throat patch against bright blue plumage, while females are much less colourful. Its delicate bill and quick aerial sallies are useful clues to its monarch identity.",
    "sources": [
        "https://stateofindiasbirds.in/species/blnmon1/",
        "https://en.wikipedia.org/wiki/Black-naped_monarch",
    ],
},

{
    "name": "Black-Naped Oriole",
    "scientific": "Oriolus chinensis",
    "description": "The Black-naped Oriole is a medium-sized yellow oriole with a strong pinkish bill, black wings and a dark stripe running through the eye and across the nape. Females and immatures are greener and less sharply marked than adult males. It occupies forest edges, open woodland, plantations and gardens, usually feeding high among leaves and branches. Its clear, fluting whistles are often heard from the canopy, where it may remain partly hidden.",
    "image": "Black-NapedOriole1.jpg",
    "quick_facts": {
        "family": "Oriolidae",
        "size": "About 27 cm",
        "weight": "About 65–100 g; varies among subspecies",
        "wingspan": "A consistent standard range was not located",
        "diet": "Fruit, berries, nectar, caterpillars and other insects",
        "habitat": "Forest edges, open woodland, plantations, mangroves and wooded gardens",
        "behaviour": "Usually forages in the canopy, alone or in pairs; may join mixed feeding groups",
        "activity": "Diurnal",
        "nesting": "Builds a suspended cup nest in a tree fork, woven from plant fibres and flexible material",
        "breeding_season": "Varies across its broad Asian range, generally during local spring and summer",
        "clutch_size": "Usually 2–3 eggs",
        "call": "Clear, mellow whistles and short chattering notes",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South and East Asia, from the Indian subcontinent and Himalayan foothills east through China and Southeast Asia; also occurs on many islands",
    },
    "similar_birds": "Black-hooded Oriole has a much larger black hood and breast, while the Black-naped Oriole has a black eye-stripe and nape marking. Indian Golden Oriole is similar in colour but has a different facial pattern and is generally more associated with the western and northern parts of the region. Females and juveniles of all these orioles can be confusing, so the extent of black on the head and the wing pattern should be checked. The Black-naped Oriole is often larger and more strongly marked than the Slender-billed Oriole.",
    "sources": [
        "https://stateofindiasbirds.in/species/kl-blnori1/",
        "https://en.wikipedia.org/wiki/Black-naped_oriole",
    ],
},

{
    "name": "Black-Rumped Flameback",
    "scientific": "Dinopium benghalense",
    "description": "A medium-sized woodpecker with a golden-yellow back, black rump and bold black-and-white facial markings, the Black-rumped Flameback is often detected by its sharp calls or drumming. Adult males have a red crown and crest, while females have a darker crown with less red. It occurs in open woodland, groves, plantations and tree-rich farmland, including areas close to settlements. It climbs trunks and branches in search of ants, beetle larvae and other insects beneath bark.",
    "image": "Black-RumpedFlameback1.jpg",
    "quick_facts": {
        "family": "Picidae",
        "size": "About 26–29 cm",
        "weight": "About 75–100 g; values vary",
        "wingspan": "A reliable standard range was not located",
        "diet": "Ants, termites, beetle larvae and other insects; occasionally other small invertebrates",
        "habitat": "Open forest, woodland, plantations, groves and trees in cultivated country",
        "behaviour": "Climbs trunks and branches, probes bark and may drum or call to advertise territory",
        "activity": "Diurnal",
        "nesting": "Excavates a cavity in a tree trunk or branch; both sexes take part in excavation and care",
        "breeding_season": "Usually spring and early summer in much of the Indian range, with local variation",
        "clutch_size": "Usually 2–3 eggs",
        "call": "Sharp, ringing kik-kik notes and a rattling series; also drums on wood",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Indian subcontinent, including much of India, Sri Lanka, Nepal and Bangladesh; also parts of Myanmar",
    },
    "similar_birds": "Common Flameback is larger and has a different head and rump pattern, with a more extensive golden back and different facial markings. Lesser Goldenback is smaller and has a more restricted range in parts of Southeast Asia. The Black-rumped Flameback's black rump, spotted wing-coverts and characteristic face pattern are useful field marks. The red crown of the male and the less red crown of the female should both be considered when identifying the species.",
    "sources": [
        "https://stateofindiasbirds.in/species/kl-bkrfla1/",
        "https://en.wikipedia.org/wiki/Black-rumped_flameback",
    ],
},

{
    "name": "Black-Winged Kite",
    "scientific": "Elanus caeruleus",
    "description": "The Black-winged Kite is a small, pale raptor with long pointed wings, a grey back, white underparts and a distinctive black shoulder patch. Its red eyes and hovering hunting style are particularly noticeable when it searches open fields for small mammals. It is most often seen over grassland, farmland and scrub, where it faces into the wind and scans the ground below. Once prey is located, it drops swiftly to the ground with its wings partly raised.",
    "image": "Black-WingedKite1.jpg",
    "quick_facts": {
        "family": "Accipitridae",
        "size": "About 30–37 cm",
        "weight": "About 200–300 g",
        "wingspan": "About 75–90 cm",
        "diet": "Mainly small rodents; also takes large insects, small birds, reptiles and other small animals",
        "habitat": "Open grassland, agricultural fields, scrub, marsh edges and lightly wooded country",
        "behaviour": "Often hovers in one place while hunting, then drops onto prey; may perch conspicuously on wires or trees",
        "activity": "Diurnal",
        "nesting": "Builds a stick nest in a tree, usually lined with softer material; both sexes participate in breeding",
        "breeding_season": "Varies with rainfall and local prey availability; can breed in different months across its range",
        "clutch_size": "Usually 3–5 eggs",
        "call": "High-pitched whistles and short, sharp squeals, especially near the nest",
        "lifespan": "Wild lifespan is not well documented in a consistent range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Africa, southern Europe and much of South and Southeast Asia, including widespread parts of India",
    },
    "similar_birds": "The White-tailed Kite is similar in shape but is larger and has a different facial pattern and range. The adult Black-shouldered Kite has a similar pale body and black shoulder but can be separated by its different head pattern and distribution. The Black-winged Kite's red eyes, grey back and black shoulder patch form a useful combination. Its frequent stationary hovering over open fields is one of the best behavioural clues.",
    "sources": [
        "https://en.wikipedia.org/wiki/Black-winged_kite",
        "https://datazone.birdlife.org/species/factsheet/black-winged-kite-elanus-caeruleus",
    ],
},

{
    "name": "Black-winged Stilt",
    "scientific": "Himantopus himantopus",
    "description": "A very slender wader with exceptionally long pink legs, a fine straight bill and sharply contrasting black-and-white plumage, the Black-winged Stilt is unmistakable at close range. Adults have a white body and black wings, while the amount of black on the head varies among individuals and populations. It feeds in shallow freshwater and brackish wetlands, saltpans and flooded fields, picking small prey from the water or mud. Its long legs allow it to wade in water too deep for many other small shorebirds.",
    "image": "Black-wingedStilt1.jpg",
    "quick_facts": {
        "family": "Recurvirostridae",
        "size": "About 35–40 cm",
        "weight": "About 150–200 g",
        "wingspan": "About 67–83 cm",
        "diet": "Aquatic insects, larvae, small crustaceans, worms, molluscs and small fish",
        "habitat": "Freshwater wetlands, brackish marshes, saltpans, lagoons and shallow flooded fields",
        "behaviour": "Wades in shallow water and picks prey from the surface or mud; often nests in loose colonies",
        "activity": "Mostly diurnal, but may feed at night in some conditions",
        "nesting": "Makes a shallow scrape on bare ground or low vegetation, often near water; may nest in loose groups",
        "breeding_season": "Varies geographically; resident populations breed in local wet seasons, while migratory populations breed in spring and summer",
        "clutch_size": "Usually 3–4 eggs",
        "call": "Sharp, repeated kip or keek notes, especially when alarmed",
        "lifespan": "Wild lifespan is not well documented in a consistent range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Widespread across Europe, Africa, Asia and parts of Australia; occurs in suitable wetlands across much of India",
    },
    "similar_birds": "Pied Avocet has a distinctly upcurved bill and a more robust body, unlike the Stilt's fine straight bill. The Black-necked Stilt of the Americas is very similar but has different geographic distribution and often a more extensive black head and neck pattern. The Black-winged Stilt's extremely long pink legs and black upperwings are its main field marks. In flight, the legs project far beyond the tail, giving it a distinctive silhouette.",
    "sources": [
        "https://www.bto.org/learn/about-birds/birdfacts/black-winged-stilt",
        "https://en.wikipedia.org/wiki/Black-winged_stilt",
    ],
},

{
    "name": "Blue Jay",
    "scientific": "Cyanocitta cristata",
    "description": "The Blue Jay is a large, crested North American songbird with blue, black and white plumage and a strong black necklace across the throat. Its blue colour is produced by feather structure rather than blue pigment, and the crest can be raised or lowered according to the bird's behaviour. It inhabits deciduous and mixed woodland, forest edges, parks and suburban gardens, where it feeds both in trees and on the ground. Blue Jays are vocal, intelligent birds that cache acorns and other food for later use.",
    "image": "BlueJay1.jpg",
    "quick_facts": {
        "family": "Corvidae",
        "size": "About 22–30 cm",
        "weight": "About 70–100 g",
        "wingspan": "About 34–43 cm",
        "diet": "Acorns, nuts, seeds, fruit, insects, eggs and small vertebrates",
        "habitat": "Deciduous and mixed forest, woodland edges, parks and suburban gardens",
        "behaviour": "Noisy and social; caches food, especially acorns, and may form loose flocks outside the breeding season",
        "activity": "Diurnal",
        "nesting": "Builds a cup-shaped nest of twigs, roots and other material in a tree or shrub",
        "breeding_season": "Spring and early summer, usually April–July in much of the range",
        "clutch_size": "Usually 2–7 eggs",
        "call": "Loud jay-jay calls, whistles, rattles and a wide variety of harsh and musical notes",
        "lifespan": "Wild birds can live for more than a decade; maximum records are considerably longer",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Eastern and central North America, from southern Canada through the eastern and central United States",
    },
    "similar_birds": "Steller's Jay has a black head and crest with blue body plumage, unlike the Blue Jay's white face and black necklace. Florida Scrub-Jay is duller and lacks the Blue Jay's bold crest and white wing markings. The Blue Jay's combination of blue upperparts, white underparts, black facial markings and crest is distinctive. Its loud calls and habit of carrying or caching acorns can also help confirm an identification.",
    "sources": [
        "https://www.allaboutbirds.org/guide/Blue_Jay/lifehistory",
        "https://www.allaboutbirds.org/guide/blue_jay/id",
    ],
},

{
    "name": "Blue-eared Kingfisher",
    "scientific": "Alcedo meninting",
    "description": "The Blue-eared Kingfisher is a small, dark kingfisher with deep blue upperparts, a rich orange underside and a narrow, pointed bill. It is usually darker and more saturated in colour than the Common Kingfisher, with blue ear-coverts that contribute to its name. It favours shaded streams and forested waterways, often perching quietly over clear water before diving for small fish or aquatic invertebrates. Its preference for forest streams makes it less frequently encountered than the familiar kingfisher of open ponds and canals.",
    "image": "Blue-earedKingfisher1.jpg",
    "quick_facts": {
        "family": "Alcedinidae",
        "size": "About 16 cm",
        "weight": "About 20–30 g",
        "wingspan": "A reliable standard range was not located",
        "diet": "Small fish, aquatic insects, crustaceans and other small aquatic animals",
        "habitat": "Shaded forest streams, clear rivers, wooded pools and mangrove waterways",
        "behaviour": "Usually hunts from a low overhanging perch, diving into water for prey",
        "activity": "Diurnal",
        "nesting": "Nests in a tunnel excavated into a steep earthen bank near water",
        "breeding_season": "Varies geographically; generally during local spring and summer or rainy periods",
        "clutch_size": "Usually 4–6 eggs",
        "call": "A sharp, high-pitched piping or rattling call, often given in flight",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South and Southeast Asia, including parts of India, Sri Lanka, Myanmar, Thailand, Malaysia and Indonesia",
    },
    "similar_birds": "Common Kingfisher is often brighter turquoise above and is more frequently found beside open water and canals. Blue-eared Kingfisher is usually darker blue, with a more saturated appearance and a stronger association with shaded forest streams. Small Blue Kingfisher is smaller and has a different pattern of blue on the head and wings. Habitat is especially useful, but colour should be assessed in good light because shade can make both species look darker.",
    "sources": [
        "https://avibase.bsc-eoc.org/checklist.jsp?lang=EN&region=INswkl",
        "https://en.wikipedia.org/wiki/Blue-eared_kingfisher",
    ],
},

{
    "name": "Blue-faced Honeyeater",
    "scientific": "Entomyzon cyanotis",
    "description": "A large, noisy honeyeater with a strong bill, dark head and bright blue bare skin around the eye, the Blue-faced Honeyeater is easy to recognise at close range. Its body is olive-green above and paler below, with a white patch on the side of the neck and a dark face. It occurs in open woodland, eucalypt forest, parks and gardens, often visiting flowering trees for nectar. It also catches insects and may feed in lively family groups that call constantly as they move through the canopy.",
    "image": "Blue-FacedHoneyeater1.jpg",
    "quick_facts": {
        "family": "Meliphagidae",
        "size": "About 25–32 cm",
        "weight": "About 100–150 g",
        "wingspan": "A reliable standard range was not located",
        "diet": "Nectar, insects, spiders, fruit and other small invertebrates",
        "habitat": "Eucalypt woodland, open forest, rainforest edges, parks, gardens and flowering trees",
        "behaviour": "Often noisy and social, foraging in pairs or family groups and defending rich food sources",
        "activity": "Diurnal",
        "nesting": "Builds a deep cup nest from bark, grass and other plant fibres, usually suspended in a tree fork",
        "breeding_season": "Often August–January in southern Australia, but may breed at other times in the north",
        "clutch_size": "Usually 2–3 eggs",
        "call": "Loud, harsh chattering, squeals and repeated contact calls",
        "lifespan": "Wild lifespan is not well documented in a reliable range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Northern and eastern Australia, extending into parts of central Australia and southern New Guinea",
    },
    "similar_birds": "Noisy Miner is smaller and has a yellow patch of bare skin behind the eye rather than the Blue-faced Honeyeater's vivid blue facial skin. Helmeted Friarbird is larger and has a bare dark head with a distinctive casque-like profile. The Blue-faced Honeyeater's blue eye-skin, white neck patch and olive body are its strongest marks. Its loud group calls and frequent visits to flowering trees are useful behavioural clues.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/blue-faced-honeyeater-entomyzon-cyanotis",
        "https://en.wikipedia.org/wiki/Blue-faced_honeyeater",
    ],
},

{
    "name": "Blue-Tailed Bee-Eater",
    "scientific": "Merops philippinus",
    "description": "The Blue-tailed Bee-eater is a slender, colourful bee-eater with green upperparts, a chestnut throat and a blue rump and tail. Its long, pointed wings and slightly forked tail give it an elegant outline in flight, and the blue tail is particularly obvious when it turns. It feeds on flying insects over wetlands, open country and forest edges, often gathering in groups on wires or exposed branches. Like other bee-eaters, it returns to a perch after catching prey and beats larger insects before swallowing them.",
    "image": "Blue-TailedBee-Eater1.jpg",
    "quick_facts": {
        "family": "Meropidae",
        "size": "About 23–26 cm",
        "weight": "About 30–40 g",
        "wingspan": "A dependable standard range was not located",
        "diet": "Bees, wasps, dragonflies, butterflies, beetles and other flying insects",
        "habitat": "Open country, wetlands, riverbanks, farmland, forest edges and coastal areas",
        "behaviour": "Often hunts in groups from exposed perches; catches insects in flight and beats them before eating",
        "activity": "Diurnal",
        "nesting": "Nests in a tunnel excavated in a sandy or earthen bank, often in colonies",
        "breeding_season": "Breeds in northern and northeastern parts of the range; winters farther south, with timing varying regionally",
        "clutch_size": "Usually 4–7 eggs",
        "call": "A rolling, liquid, high-pitched chatter, often given in flight",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South and Southeast Asia; breeds in parts of northern and northeastern India and winters in southern India and Sri Lanka",
    },
    "similar_birds": "Green Bee-eater is smaller, mostly green and has elongated central tail feathers rather than the Blue-tailed Bee-eater's blue rump and tail. Blue-cheeked Bee-eater has a more obvious turquoise facial stripe and a different throat and ear-coverts pattern. The Blue-tailed Bee-eater's chestnut throat and blue tail are the most useful field marks. It is also larger than the Green Bee-eater and often forms larger feeding flocks.",
    "sources": [
        "https://avibase.bsc-eoc.org/checklist.jsp?lang=EN&region=INswkl",
        "https://en.wikipedia.org/wiki/Blue-tailed_bee-eater",
    ],
},

{
    "name": "Blue-throated Bee-eater",
    "scientific": "Merops viridis",
    "description": "The Blue-throated Bee-eater is a medium-sized bee-eater with green upperparts, a blue throat and a dark band across the face. Its long, pointed bill is adapted for catching flying insects, and its long central tail feathers create a narrow, elegant profile. It is associated with open woodland, forest edges, riverbanks and clearings, often hunting from an exposed branch. Birds may gather in small groups where flying insects are abundant and return repeatedly to favoured perches.",
    "image": "Blue-ThroatedBee-Eater1.jpg",
    "quick_facts": {
        "family": "Meropidae",
        "size": "About 21 cm in body length, with elongated central tail feathers adding roughly 9 cm",
        "weight": "About 34–41 g",
        "wingspan": "A reliable standard range was not located",
        "diet": "Bees, wasps, dragonflies, butterflies and other flying insects",
        "habitat": "Open forest, forest edges, riverbanks, clearings, plantations and coastal woodland",
        "behaviour": "Hunts by sallying from a perch; often gathers in small groups and beats stinging prey before eating",
        "activity": "Diurnal",
        "nesting": "Excavates a nesting tunnel in a sandy bank or suitable earth, often in a colony",
        "breeding_season": "Varies geographically; generally during local spring and summer",
        "clutch_size": "Usually 4–7 eggs",
        "call": "High-pitched, rolling chatter and short repeated trills",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Mainly Southeast Asia, including Myanmar, Thailand, Cambodia, Laos, Vietnam, Malaysia and Indonesia; local range varies by taxonomic treatment",
    },
    "similar_birds": "Blue-tailed Bee-eater has a chestnut throat and a blue rump and tail, while the Blue-throated Bee-eater shows a distinct blue throat. Green Bee-eater is smaller and has a much less extensive blue facial and throat pattern. Blue-cheeked Bee-eater has turquoise facial markings and a chestnut throat rather than the Blue-throated Bee-eater's blue throat. The throat colour and the distribution of blue on the face are the most useful marks.",
    "sources": [
        "https://avibase.bsc-eoc.org/checklist.jsp?lang=EN&region=INswkl",
        "https://en.wikipedia.org/wiki/Blue-throated_bee-eater",
    ],
},

{
    "name": "Brahminy Kite",
    "scientific": "Haliastur indus",
    "description": "The adult Brahminy Kite is a distinctive raptor with a white head and breast contrasting sharply with rich chestnut-brown body plumage. It has a rounded tail, broad wings and a relatively small bill, and juveniles are much browner with pale streaking. The species is strongly associated with coasts, estuaries, rivers and other wetlands, where it searches for fish, carrion and small animals. It often glides low over water or circles above shorelines, and may snatch food from the surface.",
    "image": "BrahminyKite1.jpg",
    "quick_facts": {
        "family": "Accipitridae",
        "size": "About 45–51 cm",
        "weight": "About 320–650 g",
        "wingspan": "About 110–125 cm",
        "diet": "Fish, crabs, frogs, small reptiles, insects, carrion and discarded food",
        "habitat": "Coastal waters, estuaries, mangroves, rivers, lakes, wetlands and open country near water",
        "behaviour": "Often soars over water and scavenges or snatches prey from the surface; usually seen alone or in pairs",
        "activity": "Diurnal",
        "nesting": "Builds a stick nest in a tree, often near water; both sexes participate in nesting and care",
        "breeding_season": "Varies by region; in parts of India often December–April",
        "clutch_size": "Usually 1–2 eggs",
        "call": "A distinctive drawn-out, nasal whistle, often described as a rising or falling 'kyeeeerrh'",
        "lifespan": "Wild lifespan is not well documented in a consistent range",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South and Southeast Asia, including India, Sri Lanka, Bangladesh, Myanmar, Thailand and coastal regions farther east; also northern Australia",
    },
    "similar_birds": "Whistling Kite is generally greyer and lacks the adult Brahminy Kite's sharply contrasting white head and chestnut body. Black Kite is darker overall and has a more obviously forked tail. Juvenile Brahminy Kites can be confused with other brown raptors, but their rounded tail and pale underwing patches help. The adult's white head and breast make it one of the easiest kites to identify.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/brahminy-kite-haliastur-indus",
        "https://stateofindiasbirds.in/species/kl-brakit1/",
    ],
},

{
    "name": "Brahminy Starling",
    "scientific": "Sturnia pagodarum",
    "description": "The Brahminy Starling is a slim, warm-toned starling with a black, slightly swept-back crest and a pale, pointed bill. Adults have a buff-orange head and underparts, grey-brown upperparts and a pale lower belly, while juveniles are duller and lack the full crest. It frequents dry woodland, thorn scrub, open country and villages, often feeding on the ground or in fruiting trees. Its varied whistles and chatter are commonly heard when pairs or small groups move through open habitats.",
    "image": "BrahminyStarling1.jpg",
    "quick_facts": {
        "family": "Sturnidae",
        "size": "About 21 cm",
        "weight": "About 40–60 g",
        "wingspan": "A dependable standard range was not located",
        "diet": "Insects, fruit, berries, nectar and seeds",
        "habitat": "Dry woodland, thorn scrub, open farmland, gardens and village edges",
        "behaviour": "Usually seen in pairs or small flocks; feeds on the ground and in trees and may join mixed groups",
        "activity": "Diurnal",
        "nesting": "Nests in a tree cavity or suitable hole in a building, lining it with grass and feathers",
        "breeding_season": "Generally spring and summer in much of the Indian range, with regional variation",
        "clutch_size": "Usually 3–4 eggs",
        "call": "A varied mixture of croaks, whistles, chirps and melodious notes",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Indian subcontinent, including much of India, Nepal, Bangladesh and Sri Lanka; locally absent from parts of the northwest and northeast",
    },
    "similar_birds": "Rosy Starling is more contrasting, with a pink body, black head and pale bill in breeding plumage. Chestnut-tailed Starling is larger and has different grey and chestnut patterning, without the Brahminy Starling's distinctive crest. The Brahminy Starling's black crest, buff-orange body and pale bill make adults distinctive. Juveniles are less obvious, but their smaller size and overall warm-brown tones help separate them from other common starlings.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/brahminy-starling-sturnia-pagodarum",
        "https://en.wikipedia.org/wiki/Brahminy_starling",
    ],
},

{
    "name": "Brolga",
    "scientific": "Antigone rubicunda",
    "description": "The Brolga is a very large grey crane with long legs, a long neck, a bare red head and a grey crown. A dark dewlap hangs beneath the throat, and the wings show dark flight feathers in flight. It inhabits wetlands, floodplains and open grassland across northern and eastern Australia, often feeding in shallow water or damp fields. Pairs perform spectacular courtship dances involving leaps, wing-flapping and loud trumpeting, and may remain together for many years.",
    "image": "Brolga1.jpg",
    "quick_facts": {
        "family": "Gruidae",
        "size": "About 95–140 cm tall",
        "weight": "About 4–7 kg",
        "wingspan": "About 1.7–2.4 m",
        "diet": "Mainly sedge tubers and other plant material; also insects, molluscs, crustaceans, amphibians and small vertebrates",
        "habitat": "Freshwater swamps, floodplains, lagoons, flooded grassland, irrigated pasture and coastal wetlands",
        "behaviour": "Often forms flocks outside breeding; pairs perform elaborate dances and defend nesting territories",
        "activity": "Diurnal",
        "nesting": "Builds a large mound of grass and sedges in shallow water or on a small island",
        "breeding_season": "Often August–December in southern Australia; in northern Australia breeding is associated with the wet season",
        "clutch_size": "Usually 2 eggs",
        "call": "Loud, far-carrying trumpeting and bugling calls, often given in duet",
        "lifespan": "Can live for several decades; wild lifespan estimates vary",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Northern and eastern Australia, including Queensland, Northern Territory, New South Wales, Victoria, Western Australia and South Australia",
    },
    "similar_birds": "Sarus Crane is taller and has red colouring extending farther down the neck, while the Brolga's red bare skin is largely restricted to the head. Sarus Crane also has pinkish legs, whereas the Brolga's legs are grey. The Brolga has a dark dewlap beneath the throat and a grey crown. In flight, both are large grey cranes, so head pattern and leg colour are important.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/brolga-grus-rubicunda",
        "https://en.wikipedia.org/wiki/Brolga",
    ],
},

{
    "name": "Brown Fish Owl",
    "scientific": "Ketupa zeylonensis",
    "description": "The Brown Fish Owl is a large, powerful owl with prominent ear tufts, yellow eyes and heavily feathered legs. Its brown plumage is mottled and barred, providing camouflage against tree trunks and shaded riverbanks. It is closely associated with water, especially wooded streams, rivers and lakes, where it hunts fish and other aquatic prey from low perches. The bird is usually solitary and most active after dusk, when its deep calls carry along the watercourse.",
    "image": "BrownFishOwl1.jpg",
    "quick_facts": {
        "family": "Strigidae",
        "size": "About 48–58 cm",
        "weight": "About 1.1–2.5 kg; females are generally larger",
        "wingspan": "About 1.2–1.4 m",
        "diet": "Fish, crabs, frogs, reptiles, small mammals and other animals taken near water",
        "habitat": "Wooded rivers, streams, lakes, reservoirs and forested wetlands",
        "behaviour": "Usually hunts from a low waterside perch, dropping to seize prey; generally solitary and territorial",
        "activity": "Mostly nocturnal and crepuscular",
        "nesting": "Uses a large tree cavity, cliff ledge or old nest platform near water; does not build an elaborate nest",
        "breeding_season": "Varies regionally; often during the dry or early wet season, depending on local conditions",
        "clutch_size": "Usually 1–2 eggs",
        "call": "Deep, resonant hoots and low repeated notes, often given at night",
        "lifespan": "Reliable wild lifespan data are limited",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "South Asia, including India, Sri Lanka, Nepal and Bangladesh, east through parts of mainland Southeast Asia",
    },
    "similar_birds": "Tawny Fish Owl is also large and waterside, but has a different plumage pattern and is generally paler and more buff-toned. Dusky Eagle-Owl is more associated with forest and rocky terrain and lacks the Brown Fish Owl's strong fish-eating association. The Brown Fish Owl's prominent ear tufts, yellow eyes and heavily feathered legs are useful field marks. Its preference for wooded watercourses is one of the strongest clues to its identity.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/brown-fish-owl-ketupa-zeylonensis",
        "https://en.wikipedia.org/wiki/Brown_fish_owl",
    ],
},

{
    "name": "Brown Pelican",
    "scientific": "Pelecanus occidentalis",
    "description": "The Brown Pelican is a large coastal seabird with a long bill, an enormous throat pouch and a distinctive low-flying profile. Adults are mostly grey-brown, with a pale head and neck that can become more colourful during the breeding season; juveniles are browner overall. It feeds mainly in shallow coastal waters, estuaries and bays, often plunging from the air to catch fish. Unlike most pelicans, it is well known for its dramatic headfirst plunge-diving technique.",
    "image": "BrownPelican1.jpg",
    "quick_facts": {
        "family": "Pelecanidae",
        "size": "About 1.0–1.4 m long",
        "weight": "About 2–5 kg",
        "wingspan": "About 2.0–2.3 m",
        "diet": "Mainly fish, especially schooling coastal species",
        "habitat": "Coastal waters, bays, estuaries, lagoons, mangroves and offshore islands",
        "behaviour": "Often plunge-dives from the air, sometimes feeding cooperatively in groups; roosts on sandbars and pilings",
        "activity": "Diurnal",
        "nesting": "Nests colonially on islands, mangroves or coastal ground; builds a platform of sticks or vegetation, depending on site",
        "breeding_season": "Varies geographically; tropical populations may breed over extended periods",
        "clutch_size": "Usually 2–4 eggs",
        "call": "Adults are usually quiet; young give loud begging calls and adults grunt at colonies",
        "lifespan": "Wild individuals can live for more than 20 years",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Coasts of the Americas, from the United States and Mexico through Central America, the Caribbean and parts of northern South America",
    },
    "similar_birds": "American White Pelican is much larger and mostly white, with black flight feathers, and it feeds by swimming rather than plunge-diving. Peruvian Pelican is darker and larger, with a different head pattern and range along the Pacific coast of South America. Brown Pelican is smaller, darker and more agile in flight than the white pelicans. Its repeated plunge-dives are a particularly useful behavioural clue.",
    "sources": [
        "https://www.allaboutbirds.org/guide/Brown_Pelican/lifehistory",
        "https://datazone.birdlife.org/species/factsheet/brown-pelican-pelecanus-occidentalis",
    ],
},

{
    "name": "Brown Rock Chat",
    "scientific": "Oenanthe fusca",
    "description": "The Brown Rock Chat is a sturdy, brown wheatear with a dark bill, dark legs and warmer rufous-brown underparts. It is strongly associated with rocky slopes, cliffs, old forts and buildings, but has adapted well to human structures in many parts of India. It often perches on walls or ledges and makes short flights to catch insects, returning to the same lookout. Its simple, somewhat scratchy song is often heard from rooftops and ruined masonry.",
    "image": "BrownRockChat1.jpg",
    "quick_facts": {
        "family": "Muscicapidae",
        "size": "About 17 cm",
        "weight": "About 20–30 g; published values vary",
        "wingspan": "A reliable standard range was not located",
        "diet": "Insects and other small invertebrates; some fruit may be taken",
        "habitat": "Rocky hills, cliffs, ravines, old buildings, forts, monuments and urban structures",
        "behaviour": "Often perches conspicuously on walls and rocks; forages by making short sallies to the ground",
        "activity": "Diurnal",
        "nesting": "Nests in holes and crevices in rocks, walls and buildings, using grass and other soft material",
        "breeding_season": "Usually April–August in northern India, with local variation",
        "clutch_size": "Usually 3–4 eggs",
        "call": "Short whistles, harsh chatters and a scratchy, varied song",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Mainly northern and central India, with occurrence in parts of Pakistan and adjoining regions",
    },
    "similar_birds": "Isabelline Wheatear is paler and more sandy, with a different tail pattern and a more open-country distribution. Variable Wheatear has more contrasting black-and-white plumage in some forms. Brown Rock Chat is darker and more uniformly brown, and is unusually comfortable around old buildings and rocky structures. Its rufous-brown underparts and familiar association with forts and walls are useful clues.",
    "sources": [
        "https://www.wii.gov.in/uploads/media/pdf/rti/2020-21_Qtr_4_RTI_87_Reply_Ashish-Garg.pdf#page=120",
        "https://en.wikipedia.org/wiki/Brown_rock_chat",
    ],
},

{
    "name": "Brown-Headed Barbet",
    "scientific": "Psilopogon zeylanicus",
    "description": "The Brown-headed Barbet is a sturdy green barbet with a large head, thick bill and brown-streaked head and breast. The bill and bare skin around the eye can become orange or reddish during the breeding season. It inhabits wooded country, gardens, plantations and groves, including trees close to human settlements. Its repetitive, hollow 'kutroo' call is often heard from a hidden perch in the canopy, sometimes continuing for long periods.",
    "image": "Brown-HeadedBarbet1.jpg",
    "quick_facts": {
        "family": "Megalaimidae",
        "size": "About 27 cm",
        "weight": "About 100–150 g; published figures vary",
        "wingspan": "A dependable standard range was not located",
        "diet": "Mainly fruit, especially figs and berries; also takes insects and other small invertebrates",
        "habitat": "Forest, woodland, plantations, orchards, gardens and tree-rich settlements",
        "behaviour": "Usually perches in the canopy and feeds at fruiting trees; often heard more easily than seen",
        "activity": "Diurnal",
        "nesting": "Excavates a cavity in a tree trunk or branch, using its bill to enlarge the entrance and chamber",
        "breeding_season": "Generally spring and early summer in much of India, with local variation",
        "clutch_size": "Usually 2–4 eggs",
        "call": "A repetitive, hollow 'kutroo-kutroo' or 'kutruk' series, often repeated for long periods",
        "lifespan": "Wild lifespan is not well documented",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "India, Sri Lanka, Nepal and Bangladesh, with range extending into parts of the eastern Indian subcontinent",
    },
    "similar_birds": "Lineated Barbet has bold pale streaking on the head and breast, rather than the Brown-headed Barbet's fine brown streaks. Great Barbet is much larger and has a more colourful head and bill. Brown-headed Barbet is mainly green, with a brown-streaked head and orange bill or eye-skin in breeding condition. Its repeated hollow call is one of the easiest ways to distinguish it from other green barbets.",
    "sources": [
        "https://www.wii.gov.in/uploads/media/pdf/rti/2020-21_Qtr_4_RTI_87_Reply_Ashish-Garg.pdf#page=120",
        "https://en.wikipedia.org/wiki/Brown-headed_barbet",
    ],
},

{
    "name": "Budgerigar",
    "scientific": "Melopsittacus undulatus",
    "description": "The wild Budgerigar is a small, slender parrot with green underparts, a yellow face, blue cheek patches and fine black barring across the head and upperparts. Adult males usually have a blue cere at the base of the bill, while females have a brownish or pale cere depending on condition. It is nomadic across Australia's open interior, moving in flocks in response to rainfall, seed availability and water. Large flocks can gather at waterholes and feed on the ground among grasses.",
    "image": "Budgerigar1.jpg",
    "quick_facts": {
        "family": "Psittaculidae",
        "size": "About 18–20 cm",
        "weight": "About 22–40 g",
        "wingspan": "About 30 cm; published values vary",
        "diet": "Grass seeds and other small seeds, including seeds of native grasses",
        "habitat": "Open grassland, savanna, scrub and lightly wooded inland country, usually near water",
        "behaviour": "Highly social and nomadic; forms flocks that can become very large when food and water are plentiful",
        "activity": "Diurnal",
        "nesting": "Nests in hollows of trees, fence posts or other cavities; eggs are laid on the floor of the hollow",
        "breeding_season": "Opportunistic and linked to rainfall and seed availability; may breed after good rains",
        "clutch_size": "Usually 4–8 eggs",
        "call": "Continuous warbling chatter and sharp contact chirps, especially in flight",
        "lifespan": "Often around 3–6 years in the wild; captive birds may live much longer",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Across much of inland Australia, especially the arid and semi-arid interior; largely absent from the wettest coastal regions",
    },
    "similar_birds": "Elegant Parrot is larger and has different wing and facial markings, with a more restricted southern Australian range. Grass Parrots are generally larger and more robust, with different tail and face patterns. Wild Budgerigars are bright green and yellow with fine black barring and blue cheek patches; captive colour varieties should not be used as a guide to wild identification. Their nomadic flocking behaviour is also distinctive.",
    "sources": [
        "https://en.wikipedia.org/wiki/Budgerigar",
        "https://parrots.org/encyclopedia/budgerigar/",
    ],
},

{
    "name": "Cattle Egret",
    "scientific": "Bubulcus ibis",
    "description": "The Cattle Egret is a compact white egret with a relatively short, thick yellow bill and a shorter neck than most other familiar egrets. During the breeding season, adults develop orange-buff patches on the head, breast and back, while the bill and legs may become brighter. It is commonly seen in grassland and farmland, often walking beside cattle or other large animals to catch insects disturbed by their movement. It also feeds in wetlands and may gather in large communal roosts and breeding colonies.",
    "image": "CattleEgret1.jpg",
    "quick_facts": {
        "family": "Ardeidae",
        "size": "About 46–56 cm",
        "weight": "About 270–512 g",
        "wingspan": "About 88–96 cm",
        "diet": "Grasshoppers, crickets, flies, beetles, spiders, earthworms, frogs and small fish",
        "habitat": "Pasture, farmland, grassland, wetlands, marshes, rice fields and urban green spaces",
        "behaviour": "Often forages beside grazing livestock or machinery; nests colonially with other herons and egrets",
        "activity": "Diurnal",
        "nesting": "Builds a shallow stick nest in trees or shrubs, often in mixed-species colonies near water",
        "breeding_season": "Varies by region and rainfall; may breed in different seasons across its wide range",
        "clutch_size": "Usually 2–4 eggs",
        "call": "A harsh, low croak or rasp, especially at colonies; generally quieter while feeding",
        "lifespan": "Wild birds can live for more than a decade, although many do not reach that age",
        "conservation_status": "🟢 Least Concern (LC)",
        "where_to_find": "Widespread across Africa, Europe, Asia, Australia and the Americas; common in suitable open habitats across India",
    },
    "similar_birds": "Little Egret is slimmer, has a longer neck and black bill, and usually has black legs with yellow feet. Intermediate Egret is much taller and has a longer neck and bill. The Cattle Egret's shorter, stockier shape and yellow bill are useful marks, especially outside breeding plumage. Its habit of feeding around livestock is distinctive, although it also forages independently in wetlands.",
    "sources": [
        "https://datazone.birdlife.org/species/factsheet/cattle-egret-bubulcus-ibis",
        "https://www.allaboutbirds.org/guide/Cattle_Egret/lifehistory",
    ],
},
{
    'name': 'Cedar Waxwing',
    'scientific': 'Bombycilla cedrorum',
    'description': 'The Cedar Waxwing is a medium-sized North American songbird with silky, smooth plumage, a prominent swept-back crest and a distinctive black facial mask bordered by white. Its head and breast are warm cinnamon-brown, blending into a pale yellow belly, while its back and wings are greyish-brown. The tail ends in a bright yellow band, and adults may show small red, wax-like tips on their secondary flight feathers. It inhabits woodland edges, orchards, parks and gardens, particularly where berry-producing trees are abundant. Fruit makes up most of its diet, although it also catches insects in flight, especially during the breeding season. Cedar Waxwings are sociable birds that often gather in large flocks around fruiting trees and communicate with thin, high-pitched whistles. They sometimes pass berries or small objects between members of a pair during courtship.',
    'image': 'CedarWaxwing1.jpg',
    'quick_facts': {
        'family': 'Bombycillidae',
        'size': '14–17 cm',
        'weight': 'About 32 g',
        'wingspan': '22–30 cm',
        'diet': 'Berries, fruits and insects.',
        'habitat': 'Woodlands, orchards, parks, gardens and forest edges.',
        'behaviour': 'Social; often feeds in flocks and catches insects in flight.',
        'activity': 'Diurnal',
        'nesting': 'Cup-shaped nest of twigs, grasses and moss, usually in a tree.',
        'breeding_season': 'Late spring and summer.',
        'clutch_size': '2–6 eggs',
        'call': 'Thin, high-pitched whistles and buzzy trills.',
        'lifespan': 'At least 7 years recorded in the wild.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'North America, breeding mainly in Canada and the northern United States and wintering farther south.'
    },
    'similar_birds': 'The Bohemian Waxwing is the closest comparison because it shares the Cedar Waxwing’s crest, black facial mask and yellow tail band. The Bohemian Waxwing is generally larger and greyer, while the Cedar Waxwing has warmer cinnamon tones on its head and breast. The undertail is especially useful: it is white in the Cedar Waxwing but cinnamon-coloured in the Bohemian Waxwing. Bohemian Waxwings also have more extensive white and yellow markings on their wings. The Cedar Waxwing has a pale yellow belly, whereas the Bohemian Waxwing usually looks greyer below. European Starlings may resemble waxwings in poor light, but they lack the prominent crest and neat black mask. Starlings also have a shorter-looking tail and a more pointed bill, and their plumage is spotted outside the breeding season rather than smoothly coloured. A flock feeding quietly in a fruiting tree is a useful clue for waxwings, although behaviour alone cannot establish the identification.',
    'sources': [
        'https://en.wikipedia.org/wiki/Cedar_waxwing',
        'https://www.allaboutbirds.org/guide/Cedar_Waxwing/lifehistory'
    ]
},

{
    'name': 'Chestnut-bellied Sandgrouse',
    'scientific': 'Pterocles exustus',
    'description': 'The Chestnut-bellied Sandgrouse is a compact, ground-dwelling bird of dry open country. Its plumage is predominantly sandy brown, with fine dark barring that provides excellent camouflage against dusty soil and sparse vegetation. The male has a more strongly patterned head and breast, with a dark throat patch and contrasting chestnut underparts. The female is generally more heavily barred and less boldly coloured, helping her blend into the ground while nesting. It inhabits arid plains, semi-deserts, dry grasslands and agricultural landscapes. Its diet consists mainly of seeds, which it collects from the ground. Sandgrouse regularly visit water sources, often travelling considerable distances between feeding areas and drinking sites. Their pointed wings produce fast, direct flight, and they commonly gather in flocks.',
    'image': 'Chestnut-BelliedSandgrouse1.jpg',
    'quick_facts': {
        'family': 'Pteroclidae',
        'size': 'About 28–32 cm',
        'weight': 'About 150–250 g',
        'wingspan': 'About 50–60 cm',
        'diet': 'Seeds and other small plant material.',
        'habitat': 'Arid plains, semi-deserts, dry grasslands and cultivated fields.',
        'behaviour': 'Ground-feeding and often flocking; regularly visits water sources.',
        'activity': 'Mainly diurnal, with drinking activity often concentrated around cooler hours.',
        'nesting': 'A shallow scrape on open ground.',
        'breeding_season': 'Varies geographically and with rainfall.',
        'clutch_size': 'Usually 2–3 eggs',
        'call': 'Short, nasal or clucking calls, especially in flight.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Parts of North Africa, the Middle East, the Indian subcontinent and other dry regions of western and southern Asia.'
    },
    'similar_birds': 'The Black-bellied Sandgrouse is a useful comparison because both species occupy dry, open country and have sandy upperparts. The male Black-bellied Sandgrouse has a conspicuous black belly, which contrasts strongly with the chestnut belly of the Chestnut-bellied Sandgrouse. The female Black-bellied Sandgrouse is also patterned differently, with a more complicated arrangement of dark and pale markings. The Chestnut-bellied Sandgrouse usually looks more uniformly sandy above, with fine barring rather than the stronger contrast seen in some other sandgrouse. The Pin-tailed Sandgrouse is more elongated and has conspicuous pointed central tail feathers, particularly in the male. Chestnut-bellied Sandgrouse lacks that long, pin-like tail extension. Both species have compact bodies, short legs and pointed wings, so the belly pattern and tail shape are more useful than general silhouette. Geographic range is also important: the Chestnut-bellied Sandgrouse is widespread in parts of the Indian subcontinent and western Asia, while other sandgrouse species occupy different regional ranges.',
    'sources': [
        'https://en.wikipedia.org/wiki/Chestnut-bellied_sandgrouse',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Cockatiel',
    'scientific': 'Nymphicus hollandicus',
    'description': 'The Cockatiel is a small Australian cockatoo recognised by its long pointed crest, slender body and elongated tail. Its natural plumage is predominantly grey, with a white wing patch and orange cheek patches. Adult males generally develop a brighter yellow face and crest, while females and young birds tend to retain more grey on the face and show barring beneath the tail. Cockatiels inhabit open woodland, scrubland, grasslands and agricultural areas, often near water. They feed mainly on seeds, particularly those of grasses, and sometimes consume berries and other plant material. They are highly social and usually travel in pairs or flocks. Their flight is fast and undulating, with long, pointed wings and a conspicuous trailing tail. They are also known for their varied whistles and ability to imitate sounds.',
    'image': 'Cockatiel1.jpg',
    'quick_facts': {
        'family': 'Cacatuidae',
        'size': '30–33 cm',
        'weight': 'About 80–100 g',
        'wingspan': 'About 45–50 cm',
        'diet': 'Grass seeds, other seeds, berries and occasional plant material.',
        'habitat': 'Open woodland, scrub, grassland and farmland.',
        'behaviour': 'Social, usually seen in pairs or flocks; often gathers near water.',
        'activity': 'Diurnal',
        'nesting': 'A cavity in a tree, usually an existing hollow.',
        'breeding_season': 'Often associated with rainfall and food availability.',
        'clutch_size': 'Usually 4–7 eggs',
        'call': 'Loud whistles, contact calls and varied vocalisations.',
        'lifespan': 'Often 10–15 years in the wild; longer in captivity.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Across much of mainland Australia.'
    },
    'similar_birds': 'The Galah is another Australian cockatoo, but its body is pink and grey rather than predominantly grey with orange cheeks. A Galah also has a much shorter crest and a more robust appearance. The Little Corella is mostly white, with a pale bill and a much less obvious crest, making it easy to separate from a Cockatiel at close range. Budgerigars are smaller and more compact, with a shorter tail and different facial markings. The Cockatiel’s long pointed tail is one of its most useful field marks. Its orange cheek patches are also distinctive among common Australian parrots. Female Cockatiels generally have a greyer face and barred underside of the tail, while adult males usually have a brighter yellow face and more uniform tail feathers. Juveniles resemble adult females more closely than adult males. In flight, Cockatiels show long narrow wings and a conspicuously elongated tail, unlike the shorter-tailed corellas.',
    'sources': [
        'https://en.wikipedia.org/wiki/Cockatiel',
        'https://www.australian.museum/learn/animals/birds/'
    ]
},

{
    'name': 'Common Chaffinch',
    'scientific': 'Fringilla coelebs',
    'description': 'The Common Chaffinch is a familiar finch of European and western Asian woodlands, parks and gardens. The adult male has a blue-grey crown and nape, a chestnut back, pinkish underparts and two conspicuous white wing bars. The female is much duller, with brownish-grey upperparts and pale underparts, but retains the characteristic wing bars. Both sexes have a strong conical bill suited to cracking seeds. Chaffinches feed on seeds, buds and small invertebrates, with insects becoming particularly important when feeding young. They forage on the ground as well as among branches and shrubs. The male has a varied, descending song that is often heard from a prominent perch. Outside the breeding season, chaffinches may form flocks, sometimes with other finches.',
    'image': 'CommonChaffinch1.jpg',
    'quick_facts': {
        'family': 'Fringillidae',
        'size': 'About 14–16 cm',
        'weight': 'About 18–29 g',
        'wingspan': 'About 24–28 cm',
        'diet': 'Seeds, buds, fruits and insects.',
        'habitat': 'Woodlands, hedgerows, parks, gardens and orchards.',
        'behaviour': 'Forages on the ground and in trees; often forms winter flocks.',
        'activity': 'Diurnal',
        'nesting': 'Neat cup-shaped nest of moss, grass and lichens, usually in a tree or shrub.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 4–5 eggs',
        'call': 'A clear descending song, with sharp contact and alarm notes.',
        'lifespan': 'Several years; some individuals live considerably longer.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, western Asia and parts of North Africa.'
    },
    'similar_birds': 'The Brambling is a close relative and often joins Common Chaffinches in winter flocks. Male Bramblings have an orange breast and shoulders, a dark head in breeding plumage and a white rump, whereas male Chaffinches have pinkish underparts and a blue-grey crown. Female Bramblings are generally more strongly patterned on the upperparts than female Chaffinches. The Chaffinch’s two white wing bars are usually obvious, while the Brambling has a different arrangement of pale wing markings. The European Greenfinch is larger and stockier, with a heavier bill and much more extensive yellow in its wings and tail. A Greenfinch lacks the Chaffinch’s neat blue-grey cap and pink breast. The female Chaffinch is relatively plain, but its wing bars and overall shape still help distinguish it from other brown finches. In flight, the white outer tail feathers of the Chaffinch can also be useful. Listening is helpful because the male Chaffinch has a recognisable descending song that differs from the more nasal calls of a Brambling.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_chaffinch',
        'https://www.rspb.org.uk/birds-and-wildlife/chaffinch'
    ]
},

{
    'name': 'Common Hawk-Cuckoo',
    'scientific': 'Hierococcyx varius',
    'description': 'The Common Hawk-Cuckoo, also known as the Brainfever Bird, is a medium-sized cuckoo of the Indian subcontinent. Its upperparts are greyish-brown, while the underparts are pale with dark barring. The long tail has dark bands and a pale tip, and the yellow eye-ring gives the bird a distinctive expression. Its shape and flight can resemble those of a small hawk, a resemblance that may discourage potential nest hosts. It inhabits forests, wooded countryside, gardens and plantations, often favouring areas with mature trees. It feeds mainly on insects, including caterpillars, which it searches for among foliage. The species is a brood parasite: it lays its eggs in the nests of other birds, particularly babblers. Its loud, repeated calls become especially noticeable during the breeding season.',
    'image': 'CommonHawk-Cuckoo1.jpg',
    'quick_facts': {
        'family': 'Cuculidae',
        'size': 'About 34 cm',
        'weight': 'About 100–150 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Mainly insects, especially caterpillars.',
        'habitat': 'Woodland, forest edges, gardens and plantations.',
        'behaviour': 'Often sits quietly in trees; a brood parasite.',
        'activity': 'Diurnal',
        'nesting': 'Does not build its own nest; lays eggs in the nests of other birds.',
        'breeding_season': 'Mainly spring and summer, varying by region.',
        'clutch_size': 'Usually one egg per host nest.',
        'call': 'A loud, repeated series of rising and falling notes, often described as brain-fever calls.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent, including India, Nepal, Bangladesh and Sri Lanka.'
    },
    'similar_birds': 'The Shikra is one of the most important species to compare with the Common Hawk-Cuckoo because both can appear like small grey hawks. A Shikra has a strongly hooked bill, powerful feet and sharp talons, while the cuckoo has a much weaker bill and feet. The Shikra’s flight is more purposeful and predatory, whereas the hawk-cuckoo often flies between trees with a cuckoo-like profile. Both can show barred underparts, so the head, bill and feet should be examined carefully. The Large Hawk-Cuckoo is another close relative, but it is generally larger and has different proportions and vocalisations. The Common Hawk-Cuckoo often shows a prominent yellow eye-ring and a long, barred tail. Its repeated brain-fever call is an especially useful clue in India. A genuine hawk may be seen pursuing prey or carrying it in its feet, while the cuckoo is more likely to search foliage for insects. The combination of weak cuckoo-like feet, barred underparts and characteristic calls helps separate it from an actual raptor.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_hawk-cuckoo',
        'https://www.birdlife.org/'
    ]
},

{
    'name': 'Common Hoopoe',
    'scientific': 'Upupa epops',
    'description': 'The Common Hoopoe is an unmistakable bird with a long, narrow, slightly downcurved bill and a large erectile crest. Its body is mainly warm buff or cinnamon, while the wings and tail display bold black-and-white bands. The crest is tipped with black and is often raised briefly when the bird lands or becomes excited. Hoopoes feed mainly on insects and other small invertebrates, probing soil and leaf litter with their long bills. They favour open woodland, grassland, farmland, orchards and gardens where bare ground or short vegetation makes feeding easier. Their flight is distinctive, with rounded wings and an undulating, butterfly-like movement. They nest in holes in trees, walls or other cavities. The species has a distinctive soft call, often rendered as a repeated "hoop-hoop-hoop".',
    'image': 'CommonHoopoe1.jpg',
    'quick_facts': {
        'family': 'Upupidae',
        'size': '25–29 cm',
        'weight': 'About 46–89 g',
        'wingspan': 'About 44–48 cm',
        'diet': 'Insects, larvae, beetles, worms and other small invertebrates.',
        'habitat': 'Open woodland, farmland, grassland, orchards and gardens.',
        'behaviour': 'Feeds by probing soil; often walks across open ground.',
        'activity': 'Diurnal',
        'nesting': 'Cavities in trees, walls, banks or buildings.',
        'breeding_season': 'Spring and summer in many regions.',
        'clutch_size': 'Usually 5–8 eggs, varying geographically.',
        'call': 'A repeated soft, hollow hoop-hoop-hoop.',
        'lifespan': 'Several years; maximum lifespan varies by population.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, Asia and Africa, with migratory and resident populations.'
    },
    'similar_birds': 'The Green Woodhoopoe is a useful comparison in parts of Africa, but it is slimmer, longer-tailed and predominantly greenish-black rather than buff and black-and-white. The Common Hoopoe has a conspicuous orange-buff crest with black tips, while the Green Woodhoopoe has no comparable fan-shaped crest. The Eurasian Wryneck is another unusual insect-eating bird, but it is much smaller and has cryptic brown, grey and black bark-like markings. It lacks the Hoopoe’s long downcurved bill and bold barred wings. The Common Hoopoe’s broad rounded wings create an undulating flight, unlike the more direct flight of many woodpeckers. Its habit of walking across open ground and probing soil is also distinctive. A male and female Hoopoe look broadly similar, although males may average slightly more strongly coloured. Juveniles have a shorter-looking bill and a less developed crest. The combination of cinnamon body, black-and-white wings, long bill and erectile crest makes the adult almost impossible to confuse when seen well.',
    'sources': [
        'https://en.wikipedia.org/wiki/Eurasian_hoopoe',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Common Iora',
    'scientific': 'Aegithina tiphia',
    'description': 'The Common Iora is a small, active songbird of South and Southeast Asia. The male in breeding plumage is bright yellow below, with a black cap and dark wings marked by pale bars. Females and non-breeding males are generally greener above and yellower below, with less extensive black on the head and wings. Its short, slightly hooked bill is suited to picking insects from leaves and small branches. It inhabits gardens, scrub, open woodland, plantations and forest edges. The bird is usually seen moving actively through foliage, often flicking its wings and tail. Its varied whistles and musical calls can be surprisingly loud for such a small bird. It is often encountered singly or in pairs.',
    'image': 'CommonIora1.jpg',
    'quick_facts': {
        'family': 'Aegithinidae',
        'size': 'About 13–15 cm',
        'weight': 'About 12–18 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Insects and other small arthropods.',
        'habitat': 'Gardens, scrub, open woodland, plantations and forest edges.',
        'behaviour': 'Active foliage gleaner; usually seen alone or in pairs.',
        'activity': 'Diurnal',
        'nesting': 'Small, neat cup-shaped nest in a fork of a shrub or tree.',
        'breeding_season': 'Varies geographically, often associated with local rains.',
        'clutch_size': 'Usually 2–3 eggs',
        'call': 'Musical whistles, trills and varied clear notes.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and much of Southeast Asia.'
    },
    'similar_birds': 'The Golden-fronted Leafbird is larger and has a heavier bill, a longer body and a more extensive green appearance. Male leafbirds may show a black face and bright blue or black throat markings, which the Common Iora does not possess. The female Common Iora is more olive-green and yellow, but it retains the small, compact shape of the species. The Yellow-browed Bulbul is another yellowish bird found in wooded habitats, but it has a more prominent crest and a different facial pattern. Bulbuls also have a more robust bill and often show a different tail shape. The Common Iora moves rapidly through foliage and frequently flicks its wings, while leafbirds often search leaves more deliberately. Male Ioras in breeding plumage are especially easy to recognise by the black cap and black wings with pale bars. Females and non-breeding males require closer attention to the compact body, short bill and characteristic calls. Habitat alone is not enough for identification because all these species can occur in similar woodland and garden environments.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_iora',
        'https://www.orientalbirdimages.org/'
    ]
},

{
    'name': 'Common Kestrel',
    'scientific': 'Falco tinnunculus',
    'description': 'The Common Kestrel is a small falcon recognised by its pointed wings, long tail and characteristic ability to hover while searching for prey. The male has a grey head and tail, a chestnut back with dark spots and pale underparts marked with dark streaks. The female is generally browner, with heavier barring across the back and tail. It hunts small mammals, insects, reptiles and occasionally small birds. Open farmland, grassland, heathland, coastal areas and urban landscapes provide suitable hunting grounds. The kestrel often hovers into the wind before dropping onto prey. Its pointed wings and long tail help it manoeuvre accurately while hunting. It commonly nests in cavities, old nests or on ledges rather than constructing a substantial nest of its own.',
    'image': 'CommonKestrel1.jpg',
    'quick_facts': {
        'family': 'Falconidae',
        'size': 'About 32–39 cm',
        'weight': 'About 136–314 g',
        'wingspan': 'About 65–82 cm',
        'diet': 'Small mammals, insects, reptiles and small birds.',
        'habitat': 'Open farmland, grassland, heathland, cliffs and towns.',
        'behaviour': 'Often hovers while hunting; also hunts from perches.',
        'activity': 'Diurnal',
        'nesting': 'Uses cavities, ledges and abandoned nests.',
        'breeding_season': 'Spring and summer in much of its range.',
        'clutch_size': 'Usually 3–6 eggs',
        'call': 'A repeated sharp, high-pitched kee-kee-kee.',
        'lifespan': 'Often several years; longer-lived individuals are recorded.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, Africa and much of Asia.'
    },
    'similar_birds': 'The Merlin is a small falcon that may be confused with a kestrel at a distance, but it has shorter wings and a more compact body. Merlins generally pursue birds in fast, direct flight rather than hovering over open ground. The Eurasian Hobby is more slender, with longer pointed wings and a faster, more aerial hunting style. It also has a distinctive dark moustache and reddish trousers. Female and juvenile kestrels are browner and more heavily marked than adult males, but they still show the long tail and hovering behaviour. The male kestrel’s grey head and grey tail with a dark terminal band are particularly useful marks. The Common Buzzard is much larger, broader-winged and heavier-bodied, and it rarely performs the characteristic kestrel hover. A kestrel’s flight often includes rapid wingbeats followed by short glides, while a buzzard commonly soars with broad wings held in a shallow V. In good light, the kestrel’s small size, pointed wings and long tail distinguish it from larger birds of prey.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_kestrel',
        'https://www.rspb.org.uk/birds-and-wildlife/kestrel'
    ]
},

{
    'name': 'Common Kingfisher',
    'scientific': 'Alcedo atthis',
    'description': 'The Common Kingfisher is a small, brilliantly coloured bird found along rivers, streams, lakes and other freshwater habitats. Its upperparts are vivid blue to turquoise, often appearing almost electric in sunlight, while its underparts are bright orange. A white throat patch and orange ear-coverts add to its distinctive appearance. The bill is long, straight and dagger-like, allowing the bird to seize small fish and aquatic invertebrates. It usually hunts from a low perch above clear water, diving suddenly when prey is spotted. Its flight is fast and low over the water, accompanied by a sharp piping call. The male has an entirely dark bill, while the female has a reddish-orange lower mandible. It nests in a tunnel excavated into a sandy or earthen bank.',
    'image': 'CommonKingfisher1.jpg',
    'quick_facts': {
        'family': 'Alcedinidae',
        'size': 'About 16–17 cm',
        'weight': 'About 30–45 g',
        'wingspan': 'About 24–26 cm',
        'diet': 'Small fish, aquatic insects, crustaceans and other small aquatic animals.',
        'habitat': 'Rivers, streams, lakes, ponds, canals and suitable coastal waters.',
        'behaviour': 'Perch-and-dive hunter; often waits quietly above water.',
        'activity': 'Diurnal',
        'nesting': 'A tunnel excavated into a sandy or earthen bank.',
        'breeding_season': 'Spring and summer in many regions.',
        'clutch_size': 'Usually 5–7 eggs',
        'call': 'A sharp, high-pitched piping whistle.',
        'lifespan': 'Often around 2 years in the wild, with longer-lived birds recorded.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, North Africa and Asia, including the Indian subcontinent.'
    },
    'similar_birds': 'The White-throated Kingfisher is much larger and has a broad red bill, chestnut head and body, white throat and bright blue wings. The Common Kingfisher is smaller and has orange underparts rather than a chestnut body. The Pied Kingfisher is black and white, with a larger body and a distinctive habit of hovering over water before diving. The Common Kingfisher usually hunts from a perch instead of hovering for long periods. The Blue-eared Kingfisher is another small blue-and-orange species, but it has a darker blue ear region and is associated more strongly with shaded forest streams in parts of its range. The Common Kingfisher often uses open riverbanks and exposed perches. A female Common Kingfisher can be separated from the male by the reddish lower mandible, while the male’s bill is entirely dark. Juveniles are generally duller and may have darker legs. Size, bill colour, habitat and the bird’s hunting method together provide a reliable identification.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_kingfisher',
        'https://www.rspb.org.uk/birds-and-wildlife/kingfisher'
    ]
},

{
    'name': 'Common Myna',
    'scientific': 'Acridotheres tristis',
    'description': 'The Common Myna is a familiar, adaptable bird of towns, villages, farmland and open woodland across South Asia. Its body is mainly brown, with a black head, a bright yellow bill and yellow bare skin around the eyes. Large white patches on the wings become conspicuous in flight, while the undertail coverts are also white. It feeds on insects, fruit, scraps, seeds and a wide variety of other food items. Common Mynas often forage on the ground, walking confidently across lawns and roadsides while searching for insects. They are noisy and social, frequently gathering in pairs or small groups. The species nests in cavities in trees and buildings and readily uses artificial structures. Its adaptability has allowed it to establish introduced populations in many parts of the world.',
    'image': 'CommonMyna1.jpg',
    'quick_facts': {
        'family': 'Sturnidae',
        'size': 'About 23–26 cm',
        'weight': 'About 80–140 g',
        'wingspan': 'About 36–45 cm',
        'diet': 'Insects, fruit, seeds, scraps and other opportunistic food.',
        'habitat': 'Urban areas, villages, farmland, open woodland and gardens.',
        'behaviour': 'Confident ground-forager; often seen in pairs or groups.',
        'activity': 'Diurnal',
        'nesting': 'Tree holes, building cavities and other sheltered holes.',
        'breeding_season': 'Varies by region, often linked to rainfall.',
        'clutch_size': 'Usually 4–6 eggs',
        'call': 'A varied mixture of whistles, clicks, squawks and chatter.',
        'lifespan': 'Several years in the wild; longer in captivity.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Native to South Asia; introduced populations occur in many other regions.'
    },
    'similar_birds': 'The Bank Myna is smaller and has a distinctive reddish-orange patch of bare skin behind the eye rather than the Common Myna’s bright yellow eye patch. The Bank Myna is also more strongly associated with riverbanks and open areas near water. The Jungle Myna has a prominent tuft of feathers on its forehead and usually lacks the Common Myna’s extensive yellow facial skin. The Asian Pied Starling is black and white rather than brown and black, with a different facial pattern. The Common Myna’s brown body, black head and white wing patches form a distinctive combination. In flight, the white wing patches are especially conspicuous against the otherwise dark wings. Juveniles are duller and less sharply contrasted than adults, but retain the general body shape. Common Mynas frequently walk across open ground, while some similar starlings spend more time feeding in trees. Their loud, varied calls are also useful, although vocalisations should be considered alongside plumage and shape.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_myna',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Common Nightingale',
    'scientific': 'Luscinia megarhynchos',
    'description': 'The Common Nightingale is a rather plain-looking songbird famous for its rich and powerful song. Its upperparts are warm reddish-brown, while the underparts are pale buff or greyish-white, with a slightly reddish tail. It has a relatively large dark eye, a slender bill and a rounded body. Both sexes look similar, making voice particularly important when identifying the species. It inhabits dense scrub, woodland edges, riverine vegetation and thick hedgerows, where it can remain concealed for long periods. It feeds on insects, spiders, worms and berries, often searching among leaf litter and low vegetation. Its song contains a remarkable variety of whistles, trills and repeated phrases, and is often delivered at night during the breeding season.',
    'image': 'CommonNightingale1.jpg',
    'quick_facts': {
        'family': 'Muscicapidae',
        'size': 'About 15–16.5 cm',
        'weight': 'About 16–39 g',
        'wingspan': 'About 23–26 cm',
        'diet': 'Insects, spiders, worms and berries.',
        'habitat': 'Dense scrub, woodland edges, hedgerows and riverbank vegetation.',
        'behaviour': 'Secretive; usually feeds close to the ground in dense cover.',
        'activity': 'Diurnal and often sings at night during the breeding season.',
        'nesting': 'A low nest among dense vegetation or leaf litter.',
        'breeding_season': 'Spring and early summer.',
        'clutch_size': 'Usually 4–5 eggs',
        'call': 'A rich, varied song of whistles, trills and repeated phrases.',
        'lifespan': 'Several years; maximum lifespan varies.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, western Asia and parts of North Africa during the breeding season; winters in sub-Saharan Africa.'
    },
    'similar_birds': 'The Thrush Nightingale is the closest comparison and is generally darker and more heavily marked than the Common Nightingale. Its breast often shows more obvious dark spotting, whereas the Common Nightingale has plainer, paler underparts. The Thrush Nightingale also tends to have a greyer-brown appearance above. The Common Redstart is more colourful, with a conspicuous orange-red tail and a different facial pattern in the male. A female redstart is browner but still usually shows a warmer orange tail. The Common Nightingale has a reddish-brown tail, but it does not normally show the same striking redstart pattern. The Common Nightingale is often identified by its song because its plumage is relatively plain and both sexes look alike. The Garden Warbler is another brownish songbird, but it is usually smaller-looking and has a shorter, more rounded tail and a different song. Habitat overlap is considerable, so careful listening and attention to the tail and underpart markings are important.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_nightingale',
        'https://www.rspb.org.uk/birds-and-wildlife/nightingale'
    ]
},

{
    'name': 'Common Rosefinch',
    'scientific': 'Carpodacus erythrinus',
    'description': 'The Common Rosefinch is a small finch of Eurasia, most easily recognised by the bright crimson-red head and breast of the adult male. The remainder of the male’s plumage is brownish, with darker wings and a relatively stout seed-eating bill. Females and immature birds are olive-brown and streaked, with pale underparts and no extensive red colouring. It inhabits scrub, woodland edges, river valleys, gardens and areas with scattered bushes. Seeds, buds, berries and insects all form part of its diet. It often feeds quietly in shrubs and trees, making it easier to hear than to see. Its song is a clear, varied warble, and its call is a distinctive short whistle.',
    'image': 'CommonRosefinch1.jpg',
    'quick_facts': {
        'family': 'Fringillidae',
        'size': 'About 13–15 cm',
        'weight': 'About 18–26 g',
        'wingspan': 'About 22–26 cm',
        'diet': 'Seeds, buds, berries and insects.',
        'habitat': 'Scrub, woodland edges, river valleys, gardens and bushy clearings.',
        'behaviour': 'Usually feeds in shrubs and trees; may form small flocks outside breeding.',
        'activity': 'Diurnal',
        'nesting': 'Cup-shaped nest in a shrub or small tree.',
        'breeding_season': 'Late spring and summer.',
        'clutch_size': 'Usually 3–5 eggs',
        'call': 'Clear whistles and a varied, musical warbling song.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Breeds across parts of Europe and northern and central Asia; winters in South Asia.'
    },
    'similar_birds': 'The Scarlet Rosefinch is closely related and can look similar to a male Common Rosefinch, but it has a much more extensively red body. The Common Rosefinch male usually has red concentrated on the head, throat and breast, with brownish wings and back. The Red-headed Bunting is another species with a reddish head, but its body is more yellowish and its bill shape and overall proportions differ. Female Common Rosefinches are streaked brown and can be confused with female finches and buntings. Their relatively stout finch bill is useful when compared with slimmer-billed warblers. The Common Rosefinch often gives a clear, short whistle from within bushes, while several similar small brown birds have thinner, less musical calls. Adult males are much easier to identify than females because of their crimson head and breast. Juvenile males may resemble females until the red plumage develops. Geographic location and season are important because several rosefinch species overlap in parts of Asia.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_rosefinch',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Common Sandpiper',
    'scientific': 'Actitis hypoleucos',
    'description': 'The Common Sandpiper is a small wader recognised by its brown upperparts, white underparts and characteristic bobbing movement. A narrow white wedge separates the brown breast from the white belly and extends upwards along the sides of the breast. Its short legs are usually greyish or greenish, and its bill is relatively short and straight. It is commonly found beside rivers, lakes, ponds, reservoirs and sheltered coastal waters. The bird feeds on insects, small crustaceans, worms and other invertebrates collected from mud, stones and shallow water. It walks briskly along the water’s edge, repeatedly dipping its rear body in a distinctive bobbing motion. When disturbed, it often flies low over the water with rapid wingbeats and short glides.',
    'image': 'CommonSandpiper1.jpg',
    'quick_facts': {
        'family': 'Scolopacidae',
        'size': 'About 18–20 cm',
        'weight': 'About 40–80 g',
        'wingspan': 'About 32–35 cm',
        'diet': 'Insects, worms, small crustaceans and other invertebrates.',
        'habitat': 'Riverbanks, lake shores, ponds, reservoirs and sheltered coasts.',
        'behaviour': 'Feeds along the water’s edge and frequently bobs its rear body.',
        'activity': 'Diurnal',
        'nesting': 'A shallow scrape on the ground, often concealed by vegetation.',
        'breeding_season': 'Spring and summer in its northern breeding range.',
        'clutch_size': 'Usually 4 eggs',
        'call': 'A sharp, piping three-note or two-note whistle.',
        'lifespan': 'Several years; some individuals live over a decade.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Breeds across Europe and Asia and winters in Africa, South Asia and Southeast Asia.'
    },
    'similar_birds': 'The Green Sandpiper is slightly larger and usually has darker upperparts with conspicuous white spots on the back and wings. Its underparts are also generally cleaner white, and it lacks the Common Sandpiper’s obvious white breast wedge. The Green Sandpiper often appears more upright and is less consistently associated with the narrow waterline. The Wood Sandpiper is longer-legged and more elegant, with numerous pale spots across its upperparts. It also has a longer bill and a different pattern on the breast. The Common Sandpiper has a distinctive bobbing action that is often noticeable even before the bird is identified. Its short-legged appearance and low, fluttering flight are useful clues. Juveniles may show more obvious pale fringes on the upperpart feathers than adults. In flight, the Common Sandpiper usually shows a narrow white wing bar, while the Green Sandpiper has a different wing pattern. Careful attention to the breast pattern, back markings and behaviour helps separate these similar waders.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_sandpiper',
        'https://www.rspb.org.uk/birds-and-wildlife/common-sandpiper'
    ]
},

{
    'name': 'Common Stonechat',
    'scientific': 'Saxicola torquatus',
    'description': 'The Common Stonechat, also widely called the African Stonechat, is a small, upright perching bird of grassland, scrub and open country in sub-Saharan Africa and nearby regions. The male has a black head, orange-rufous breast, white collar and dark upperparts. The female is browner, with a streaked head and back and a less sharply defined collar. Both sexes have a relatively short tail and a compact body. The species hunts insects from exposed perches, frequently returning to the same bush or grass stem. It inhabits grasslands, heath-like vegetation, farmland and open scrub. Its sharp ticking call is often heard before the bird is seen. It usually nests low in vegetation or in a sheltered cavity close to the ground.',
    'image': 'CommonStonechat1.jpg',
    'quick_facts': {
        'family': 'Muscicapidae',
        'size': 'About 11–13 cm',
        'weight': 'About 10–15 g',
        'wingspan': 'About 18–21 cm',
        'diet': 'Insects and other small invertebrates.',
        'habitat': 'Grassland, scrub, farmland, open heath and bushy clearings.',
        'behaviour': 'Perches conspicuously and sallies out to catch insects.',
        'activity': 'Diurnal',
        'nesting': 'Low cup-shaped nest concealed in grass or dense vegetation.',
        'breeding_season': 'Varies with rainfall and region.',
        'clutch_size': 'Usually 2–5 eggs',
        'call': 'Sharp ticking notes and a short, varied song.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Sub-Saharan Africa and nearby regions, depending on the taxonomic population.'
    },
    'similar_birds': 'The European Stonechat is the closest comparison, but it is a separate species with a different geographical range and subtle plumage differences. Male European Stonechats usually show a more extensive white rump and a different arrangement of white patches on the neck and wings. The African Common Stonechat often has a stronger orange breast and can show a more extensive dark head. The Whinchat has a conspicuous pale supercilium and a dark eye-stripe, features that are less prominent in stonechats. Female Whinchats also show a more obvious facial pattern than female Common Stonechats. The Common Stonechat’s short tail and upright posture are typical of the group, but these alone do not establish the species. Its ticking call is useful, although calls vary among populations. The male’s black head, orange breast and white collar form the most recognisable combination. Female identification is harder because several stonechat species are brown and streaked. Geography is therefore essential, particularly where different stonechat species occur in the same broader region.',
    'sources': [
        'https://en.wikipedia.org/wiki/African_stonechat',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Common Tailorbird',
    'scientific': 'Orthotomus sutorius',
    'description': 'The Common Tailorbird is a tiny, active warbler famous for its unusual nest-building technique. It has olive-green upperparts, pale underparts, a rusty crown and a long tail that is often held upright. Its slender bill is suited to catching small insects among leaves and flowers. It is common in gardens, parks, scrub, plantations and woodland edges across South and Southeast Asia. The bird is usually seen moving rapidly through shrubs, frequently flicking its tail and giving sharp calls. Its nest is made by stitching or binding leaves together with plant fibres, spider silk and other materials, creating a protective structure around the nest cup. Both sexes look similar, although the male may have longer central tail feathers during the breeding season.',
    'image': 'CommonTailorbird1.jpg',
    'quick_facts': {
        'family': 'Cisticolidae',
        'size': 'About 10–14 cm, including the tail',
        'weight': 'About 6–10 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Small insects, spiders and other tiny invertebrates.',
        'habitat': 'Gardens, scrub, parks, plantations and woodland edges.',
        'behaviour': 'Active foliage gleaner; frequently holds its tail upright.',
        'activity': 'Diurnal',
        'nesting': 'Leaves are stitched or bound together to form a nest structure.',
        'breeding_season': 'Varies geographically, often during local rainy seasons.',
        'clutch_size': 'Usually 2–4 eggs',
        'call': 'Sharp, repeated, high-pitched notes.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and much of Southeast Asia.'
    },
    'similar_birds': 'The Ashy Prinia is another small, active bird commonly found in gardens and scrub, but it usually has greyish upperparts rather than the Tailorbird’s olive-green back. The Ashy Prinia also has a different tail pattern and often gives a repeated, rattling song. The Plain Prinia is generally browner and lacks the Tailorbird’s rusty crown. The Common Tailorbird has a distinctive long tail that it frequently holds upright, while prinias often flick or fan their tails in a different manner. The tailorbird’s slender bill and rapid movement through foliage can make it resemble a small warbler. Its rusty crown is a particularly useful field mark when seen clearly. The male may show elongated central tail feathers during breeding, whereas the female’s tail is generally shorter. The famous stitched-leaf nest is distinctive, but the bird should not be identified from nest construction alone because it is usually difficult to see the builder. Calls, crown colour and tail posture together are more practical field marks.',
    'sources': [
        'https://en.wikipedia.org/wiki/Common_tailorbird',
        'https://www.orientalbirdimages.org/'
    ]
},

{
    'name': 'Coppersmith Barbet',
    'scientific': 'Psilopogon haemacephalus',
    'description': 'The Coppersmith Barbet is a small, stocky Asian barbet named after its repetitive metallic call, which resembles a coppersmith striking metal. Its plumage is predominantly green, with a red forehead and throat patch, yellow around the eyes and a pale cheek area. Dark streaking on the face and throat gives it a patterned appearance at close range. Its thick bill is adapted for eating fruit, particularly figs, although it also takes insects. The species inhabits gardens, orchards, open woodland and urban parks with mature trees. It often sits motionless among foliage, where its green plumage provides excellent camouflage. It excavates a nesting cavity in a tree trunk or branch, and both sexes participate in raising the young.',
    'image': 'CoppersmithBarbet1.jpg',
    'quick_facts': {
        'family': 'Megalaimidae',
        'size': 'About 15–17 cm',
        'weight': 'About 25–50 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Figs and other fruits; also insects.',
        'habitat': 'Gardens, orchards, parks, plantations and open woodland.',
        'behaviour': 'Often sits quietly in trees and gives repetitive calls.',
        'activity': 'Diurnal',
        'nesting': 'A cavity excavated in a tree trunk or branch.',
        'breeding_season': 'Varies geographically, often spring and summer.',
        'clutch_size': 'Usually 2–4 eggs',
        'call': 'A repetitive metallic tuk-tuk-tuk, resembling a hammer striking metal.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and parts of Southeast Asia.'
    },
    'similar_birds': 'The White-cheeked Barbet is larger and more robust, with a conspicuous white cheek and a heavier bill. It lacks the Coppersmith Barbet’s distinctive red forehead and throat combination. The Brown-headed Barbet is also larger, with a brown head and a different facial pattern. The Lineated Barbet is much bigger and has strong pale streaking across its head and body. The Coppersmith Barbet is comparatively small and compact, with a green body and a bright red forehead. Its repeated metallic call is one of the best ways to locate it, especially when it is hidden in foliage. The White-cheeked Barbet has a louder, more varied call rather than the characteristic regular coppersmith rhythm. Juveniles may have duller facial colours than adults. Size, facial markings and vocalisations should be considered together because green plumage is shared by several Asian barbets.',
    'sources': [
        'https://en.wikipedia.org/wiki/Coppersmith_barbet',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Crested Bunting',
    'scientific': 'Emberiza lathami',
    'description': 'The Crested Bunting is a distinctive bunting of dry, rocky landscapes and open scrub in parts of South Asia. The male has a black head and throat, a prominent pointed crest and rich chestnut-brown upperparts. Its underparts are paler, with a contrasting dark breast and facial pattern. The female is duller and browner, with streaked plumage and a less striking crest. It feeds mainly on seeds, although insects are also taken, particularly during the breeding season. The bird usually forages on the ground or among low vegetation and often perches on exposed rocks and bushes. Its strong bill is typical of seed-eating buntings.',
    'image': 'CrestedBunting1.jpg',
    'quick_facts': {
        'family': 'Emberizidae',
        'size': 'About 16–17 cm',
        'weight': 'About 20–30 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Seeds and insects.',
        'habitat': 'Dry scrub, rocky slopes, open hillsides and grassland.',
        'behaviour': 'Ground-feeding; often perches on exposed rocks or bushes.',
        'activity': 'Diurnal',
        'nesting': 'A cup-shaped nest placed low in vegetation or on the ground.',
        'breeding_season': 'Varies geographically, often in the warmer months.',
        'clutch_size': 'Usually 2–4 eggs',
        'call': 'Short metallic notes and a simple, clear song.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Parts of the Indian subcontinent, especially dry and rocky regions.'
    },
    'similar_birds': 'The Black-headed Bunting is a useful comparison because the male also has a dark head and warm brown or yellowish body tones. However, the Crested Bunting has a much more obvious pointed crest and a stronger black facial and throat pattern. The male Black-headed Bunting usually shows more yellow-orange underparts and lacks the same prominent crest. The Rock Bunting is generally greyer and more streaked, with a different head pattern. Female Crested Buntings are less distinctive and can resemble other brown buntings, so the shape of the bill and overall pattern should be checked. The Crested Bunting’s relatively large crest is often visible even when the bird is perched in profile. Its preference for rocky, dry slopes can help narrow the possibilities, although habitat is never conclusive by itself. In flight, it shows the compact shape and short, rounded wings typical of buntings. A careful view of the head, crest and breast pattern is the most reliable way to distinguish it.',
    'sources': [
        'https://en.wikipedia.org/wiki/Crested_bunting',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Crested Pigeon',
    'scientific': 'Ocyphaps lophotes',
    'description': 'The Crested Pigeon is an Australian pigeon with a slender upright crest, long tail and distinctive wing markings. Its body is grey-brown, with subtle iridescent patches on the neck and a dark line through the eye. The wings have conspicuous dark panels edged with white, which become especially noticeable in flight. It inhabits open woodland, grassland, farmland, parks and suburban areas. The species feeds mainly on seeds collected from the ground, and it often gathers in small flocks. Its flight is fast and direct, producing a distinctive whistling sound from the wings. The crest is usually held upright, giving the bird a permanently alert appearance.',
    'image': 'CrestedPigeon1.jpg',
    'quick_facts': {
        'family': 'Columbidae',
        'size': 'About 30–34 cm',
        'weight': 'About 150–250 g',
        'wingspan': 'About 45–50 cm',
        'diet': 'Seeds and other plant material.',
        'habitat': 'Open woodland, grassland, farmland, parks and suburbs.',
        'behaviour': 'Ground-feeding; often gathers in small flocks.',
        'activity': 'Diurnal',
        'nesting': 'A simple platform of twigs in a tree or shrub.',
        'breeding_season': 'Can breed throughout the year when conditions are favourable.',
        'clutch_size': 'Usually 2 eggs',
        'call': 'Soft cooing calls; wings produce a distinctive whistle in flight.',
        'lifespan': 'Several years in the wild.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Across much of Australia.'
    },
    'similar_birds': 'The Spinifex Pigeon is smaller and has a much more elaborate orange and grey crest. It is strongly associated with arid rocky country, whereas the Crested Pigeon is widespread in open woodland, farmland and towns. The Diamond Dove is considerably smaller and has spotted wing coverts, a thin tail and a different facial pattern. The Crested Pigeon is larger, with a long tail and bold dark-and-white wing panels. The Common Bronzewing is more heavily built and shows a conspicuous iridescent bronze patch on the wing. The Crested Pigeon’s narrow upright crest is its most obvious field mark. Its wing whistle during take-off is also highly distinctive and can reveal birds hidden in vegetation. Both sexes look similar, although individuals may differ slightly in size and colour intensity. In flight, the long tail and bold wing pattern are useful for separating it from other Australian pigeons.',
    'sources': [
        'https://en.wikipedia.org/wiki/Crested_pigeon',
        'https://www.australian.museum/learn/animals/birds/'
    ]
},

{
    'name': 'Crested Serpent Eagle',
    'scientific': 'Spilornis cheela',
    'description': 'The Crested Serpent Eagle is a medium-to-large forest raptor recognised by its broad wings, rounded tail and prominent crest. Its plumage is dark brown, with pale spots and bars across the wings and underparts. The head is often darker than the body, and the yellow cere and facial skin contrast with its dark eyes and hooked bill. It feeds mainly on snakes and other reptiles, but also takes frogs, small mammals and large insects. The species inhabits forests, forest edges and wooded hills, where it often soars above the canopy. Its loud, ringing calls are frequently heard from forested valleys. It usually builds a substantial stick nest in a tall tree.',
    'image': 'CrestedSerpentEagle1.jpg',
    'quick_facts': {
        'family': 'Accipitridae',
        'size': 'About 55–75 cm',
        'weight': 'About 1–2 kg',
        'wingspan': 'About 110–170 cm',
        'diet': 'Snakes, lizards, frogs, small mammals and large insects.',
        'habitat': 'Tropical and subtropical forests, wooded hills and forest edges.',
        'behaviour': 'Often soars above forests; hunts reptiles from perches or low flights.',
        'activity': 'Diurnal',
        'nesting': 'Large stick nest in a tall tree.',
        'breeding_season': 'Varies geographically.',
        'clutch_size': 'Usually 1 egg',
        'call': 'Loud, ringing whistles and repeated high-pitched calls.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'South and Southeast Asia.'
    },
    'similar_birds': 'The Changeable Hawk-Eagle is larger and more powerful-looking, with broader wings and a different underwing pattern. It may also show a prominent crest, but its body proportions are more eagle-like. The Crested Serpent Eagle has a rounded tail and a distinctive spotted pattern across the wings and underparts. The Oriental Honey-buzzard has a smaller head, a longer tail and a different flight profile, and it often feeds on wasp and bee larvae. The serpent eagle’s yellow facial skin and strongly hooked bill are useful close-range marks. Its habit of soaring over forested hills and calling loudly is characteristic, although other raptors also soar in the same habitat. Juveniles can be paler and more heavily marked than adults, making plumage comparison more complicated. The Changeable Hawk-Eagle often shows a more prominent contrast between pale underparts and dark flight feathers. The combination of rounded tail, spotted plumage, crest and forest association helps identify the Crested Serpent Eagle.',
    'sources': [
        'https://en.wikipedia.org/wiki/Crested_serpent_eagle',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Crimson Rosella',
    'scientific': 'Platycercus elegans',
    'description': 'The Crimson Rosella is a colourful Australian parrot with a long tail, broad wings and a strong curved bill. Adults of the nominate form are predominantly crimson red, with blue cheeks and blue flight feathers, while the back and wing coverts show dark feathers edged with blue. Young birds are usually greenish-yellow and gradually acquire the adult red plumage as they mature. The species inhabits forests, woodland, gardens and wooded suburbs, particularly in eastern and southeastern Australia. It feeds on seeds, fruits, flowers, nectar and insects. Crimson Rosellas often forage in trees but also descend to the ground. Their calls are loud and varied, and their flight is fast with short glides.',
    'image': 'CrimsonRosella1.jpg',
    'quick_facts': {
        'family': 'Psittaculidae',
        'size': 'About 32–36 cm',
        'weight': 'About 100–170 g',
        'wingspan': 'About 45–55 cm',
        'diet': 'Seeds, fruits, flowers, nectar and insects.',
        'habitat': 'Forests, woodland, parks and wooded suburbs.',
        'behaviour': 'Often feeds in trees and sometimes on the ground.',
        'activity': 'Diurnal',
        'nesting': 'Tree hollow.',
        'breeding_season': 'Usually spring and summer, varying by region.',
        'clutch_size': 'Usually 4–8 eggs',
        'call': 'Loud whistles, chattering and ringing contact calls.',
        'lifespan': 'Often over 10 years; longer lives are recorded.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Eastern and southeastern Australia.'
    },
    'similar_birds': 'The Eastern Rosella is the most obvious comparison, but it has a yellow head and yellow underparts rather than the Crimson Rosella’s red body. Eastern Rosellas also show a white cheek patch, while Crimson Rosellas have blue cheeks. The Pale-headed Rosella is paler overall, with a light head and a different arrangement of blue and yellow markings. The Crimson Rosella has a longer-looking tail and a darker, more extensive blue pattern on the wings. Young Crimson Rosellas can be confusing because they are greenish-yellow rather than crimson. Their developing red feathers may appear in patches, producing a mixed red-and-green appearance. The adult’s blue cheek patch and red head are particularly useful field marks. Both Crimson and Eastern Rosellas have long tails and strong curved bills, so general parrot shape is not enough. Geographic location helps, but the cheek colour and body colour provide the clearest distinction.',
    'sources': [
        'https://en.wikipedia.org/wiki/Crimson_rosella',
        'https://www.australian.museum/learn/animals/birds/'
    ]
},

{
    'name': 'Crimson Sunbird',
    'scientific': 'Aethopyga siparaja',
    'description': 'The Crimson Sunbird is a small, brightly coloured nectar-feeding bird found in South and Southeast Asia. The adult male has crimson-red upperparts, a dark face, a metallic green crown and throat, and a long central tail projection. The female is much duller, with olive-green upperparts and pale yellowish underparts. Its slender, downcurved bill is adapted for reaching nectar inside flowers. It also catches small insects and spiders, especially when feeding young. The species inhabits forests, gardens, plantations and wooded hills. It moves rapidly among flowering plants and may hover briefly while feeding. Its calls are thin and high-pitched.',
    'image': 'CrimsonSunbird1.jpg',
    'quick_facts': {
        'family': 'Nectariniidae',
        'size': 'About 11–15 cm, including elongated tail feathers in males',
        'weight': 'About 5–10 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Nectar, insects and spiders.',
        'habitat': 'Forests, gardens, plantations and wooded hills.',
        'behaviour': 'Active flower visitor; may hover briefly while feeding.',
        'activity': 'Diurnal',
        'nesting': 'Hanging pouch-shaped nest made from plant fibres and other materials.',
        'breeding_season': 'Varies geographically.',
        'clutch_size': 'Usually 2 eggs',
        'call': 'Thin, high-pitched whistles and short chirps.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and Southeast Asia.'
    },
    'similar_birds': 'The Purple-rumped Sunbird is smaller-looking and has a different pattern of metallic colours, including a purple rump in the male. Its male does not have the same extensive crimson body and elongated central tail feathers. The Purple Sunbird is another common comparison, but its male is mainly dark metallic purple with a different maroon and blue pattern. The Crimson Sunbird is generally more vividly red and has a longer central tail projection. Female sunbirds are much harder to identify because several species are olive-green above and pale below. Female Crimson Sunbirds can be separated by their overall proportions, bill shape and calls, but careful comparison is often necessary. The Crimson Sunbird’s long, slender, curved bill is typical of nectar-feeding birds. It usually visits flowers rapidly and may hover briefly, while some other sunbirds prefer to perch while feeding. Male plumage is the easiest identification feature, but location and the exact arrangement of metallic patches are essential when separating similar species.',
    'sources': [
        'https://en.wikipedia.org/wiki/Crimson_sunbird',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Eastern Rosella',
    'scientific': 'Platycercus eximius',
    'description': 'The Eastern Rosella is a colourful parrot of southeastern Australia and Tasmania. Its head and breast are bright red, with white cheek patches, yellow underparts and a distinctive scalloped pattern of black-edged feathers on the back. The wings are dark with blue and black markings, while the long tail is greenish-blue. Females are generally duller than males, and young birds have less vivid plumage. It inhabits open woodland, farmland, parks and gardens, often feeding on the ground. Its diet includes seeds, grasses, fruits, flowers and insects. The species nests in tree hollows and gives a variety of whistles and chattering calls.',
    'image': 'EasternRosella1.jpg',
    'quick_facts': {
        'family': 'Psittaculidae',
        'size': 'About 29–33 cm',
        'weight': 'About 90–120 g',
        'wingspan': 'About 45–50 cm',
        'diet': 'Seeds, grasses, fruits, flowers and insects.',
        'habitat': 'Open woodland, farmland, parks and gardens.',
        'behaviour': 'Often feeds on the ground; usually in pairs or small groups.',
        'activity': 'Diurnal',
        'nesting': 'Tree hollow.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 4–7 eggs',
        'call': 'Clear whistles, chattering and contact calls.',
        'lifespan': 'Often more than 10 years.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Southeastern Australia and Tasmania; introduced populations occur elsewhere.'
    },
    'similar_birds': 'The Crimson Rosella is the closest comparison, but its adult plumage is predominantly crimson rather than red with yellow underparts. Crimson Rosellas have blue cheeks, whereas Eastern Rosellas have white cheek patches. The Eastern Rosella’s yellow belly is a strong field mark, especially when the bird is perched in good light. The Pale-headed Rosella has a much paler head and a different combination of yellow and blue markings. The Eastern Rosella also has a distinctive scalloped back pattern, with dark feather centres and pale edges. Juvenile Crimson Rosellas can be greenish-yellow, which may create confusion with immature Eastern Rosellas. The young birds of both species change colour as they mature, so age should be considered when identifying them. Both species have long tails and curved bills, and both can occur in wooded habitats. Cheek colour, belly colour and the pattern on the back are the most reliable ways to tell them apart.',
    'sources': [
        'https://en.wikipedia.org/wiki/Eastern_rosella',
        'https://www.australian.museum/learn/animals/birds/'
    ]
},

{
    'name': 'Eastern Spinebill',
    'scientific': 'Acanthorhynchus tenuirostris',
    'description': 'The Eastern Spinebill is a small Australian honeyeater with a remarkably long, slender, downcurved bill. Its plumage is chestnut, black and white, with a white throat, dark face and a bright chestnut patch on the side of the neck. The male has a more strongly contrasting facial pattern than the female. It inhabits heathland, forest edges, gardens and woodland where flowering shrubs are available. Nectar forms a major part of its diet, although it also takes insects and spiders. It visits flowers rapidly and may hover briefly while feeding. Its flight is agile, and its calls are high-pitched and musical.',
    'image': 'EasternSpinebill1.jpg',
    'quick_facts': {
        'family': 'Meliphagidae',
        'size': 'About 13–16 cm',
        'weight': 'About 8–12 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Nectar, insects and spiders.',
        'habitat': 'Heathland, woodland, forest edges and gardens.',
        'behaviour': 'Active nectar-feeder; often moves rapidly between flowers.',
        'activity': 'Diurnal',
        'nesting': 'Small cup-shaped nest in a shrub or tree.',
        'breeding_season': 'Mainly spring and summer.',
        'clutch_size': 'Usually 2 eggs',
        'call': 'High-pitched whistles and thin contact notes.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Eastern and southeastern Australia.'
    },
    'similar_birds': 'The Western Spinebill is the closest relative, but it occurs in southwestern Australia and has a different pattern of chestnut, black and white plumage. The Eastern Spinebill has a particularly striking white throat and chestnut side patch. The New Holland Honeyeater is larger and more boldly black and white, with yellow wing and tail markings. It has a shorter bill and a more robust appearance. The Eastern Spinebill’s long, curved bill is one of its most reliable field marks. The male has a stronger contrast between its dark face, white throat and chestnut neck patch than the female. Female Eastern Spinebills are duller but retain the characteristic bill shape and body proportions. Both species may visit the same flowering shrubs, so feeding behaviour alone is not enough. The combination of long bill, chestnut patch and small size distinguishes the Eastern Spinebill from other Australian honeyeaters.',
    'sources': [
        'https://en.wikipedia.org/wiki/Eastern_spinebill',
        'https://www.australian.museum/learn/animals/birds/'
    ]
},

{
    'name': 'Eastern Yellow Robin',
    'scientific': 'Eopsaltria australis',
    'description': 'The Eastern Yellow Robin is a medium-sized Australian robin with a grey head and back, bright yellow underparts and a white throat. Its large dark eye and relatively straight bill give it a distinctive appearance. It often sits quietly on a low branch or stump, watching the ground for prey. It inhabits forests, woodland, scrub and forest edges in eastern Australia. Its diet consists mainly of insects and other small invertebrates, which it catches from the ground or low vegetation. It frequently returns to a favoured perch after making a short flight to seize prey. The species gives clear, musical whistles and often remains relatively approachable.',
    'image': 'EasternYellowRobin1.jpg',
    'quick_facts': {
        'family': 'Petroicidae',
        'size': 'About 15–17 cm',
        'weight': 'About 20–25 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Insects, spiders and other small invertebrates.',
        'habitat': 'Forests, woodland, scrub and forest edges.',
        'behaviour': 'Often hunts from a low perch and returns to the same lookout.',
        'activity': 'Diurnal',
        'nesting': 'Small cup-shaped nest, often placed in a tree fork.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 2–3 eggs',
        'call': 'Clear whistles and musical piping notes.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Eastern Australia, including Tasmania.'
    },
    'similar_birds': 'The Western Yellow Robin has a similar yellow-and-grey appearance but occurs in southwestern Australia and differs in several plumage details. The Eastern Yellow Robin has a grey head and back with a clean yellow breast and belly. The White-browed Scrubwren is smaller and browner, with a strong pale eyebrow and a different body shape. The Eastern Yellow Robin is more robust and often sits in the open on low perches. The Jacky Winter is another small Australian flycatcher, but it has grey-brown upperparts, pale underparts and a different facial pattern. It lacks the Eastern Yellow Robin’s extensive yellow underparts. The Eastern Yellow Robin often returns to a favourite perch after catching prey, while scrubwrens usually search more actively through dense vegetation. Juveniles are browner and less strongly coloured than adults. The yellow underparts, grey head and low-perch hunting behaviour form a useful combination of identification features.',
    'sources': [
        'https://en.wikipedia.org/wiki/Eastern_yellow_robin',
        'https://www.australian.museum/learn/animals/birds/'
    ]
},

{
    'name': 'Emu',
    'scientific': 'Dromaius novaehollandiae',
    'description': 'The Emu is a large, flightless bird native to Australia and the second-tallest living bird after the ostrich. It has a bulky body covered in shaggy grey-brown feathers, a long neck and long powerful legs. Its small wings are hidden beneath loose body feathers and are not used for flight. The head and upper neck are sparsely feathered, showing bluish skin. Emus inhabit a wide range of environments, including grasslands, open woodland, scrub and agricultural landscapes. They feed on fruits, seeds, shoots, insects and other small animals. They can travel long distances in search of food and water. During breeding, the male incubates the eggs and cares for the chicks.',
    'image': 'Emu1.jpg',
    'quick_facts': {
        'family': 'Casuariidae',
        'size': 'About 1.5–1.9 m tall',
        'weight': 'About 30–55 kg',
        'wingspan': 'Flightless; wings are greatly reduced.',
        'diet': 'Fruits, seeds, shoots, insects and small animals.',
        'habitat': 'Grassland, open woodland, scrub and farmland.',
        'behaviour': 'Nomadic or mobile; travels long distances and can run rapidly.',
        'activity': 'Diurnal',
        'nesting': 'A shallow nest on the ground.',
        'breeding_season': 'Generally during the cooler months, varying by region.',
        'clutch_size': 'Usually 5–15 eggs',
        'call': 'Deep booming and drumming sounds, especially from females.',
        'lifespan': 'Often 10–20 years in the wild.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Across mainland Australia.'
    },
    'similar_birds': 'The Ostrich is the closest familiar comparison, but it is considerably taller and heavier, with a bare neck and much larger body. Male Ostriches are usually black and white, while Emus are shaggy grey-brown. The Emu has three toes on each foot, whereas the Ostrich has only two. The Southern Cassowary is another large flightless bird, but it has a brightly coloured blue and black neck and a prominent casque on its head. The Emu lacks a casque and has a much plainer head. Its shaggy feathers and small hidden wings are distinctive. Juvenile Emus have more patterned plumage than adults, often with darker streaking that fades as they mature. Emus usually move in groups or loose associations, while adult cassowaries are often solitary. Their habitat ranges overlap in parts of Australia, but the cassowary is associated with tropical rainforest and the Emu occupies a much wider range of open habitats.',
    'sources': [
        'https://en.wikipedia.org/wiki/Emu',
        'https://www.australian.museum/learn/animals/birds/emu/'
    ]
},

{
    'name': 'Eurasian Coot',
    'scientific': 'Fulica atra',
    'description': 'The Eurasian Coot is a dark waterbird with a rounded body, lobed toes and a conspicuous white bill and frontal shield. Its plumage is generally blackish, although the head and neck may appear slightly darker than the body. The legs are strong and greenish, with broad lobes along the toes that help it swim and walk on soft mud. It inhabits lakes, ponds, reservoirs, marshes and slow-moving waterways with vegetation. It feeds on aquatic plants, algae, seeds and small aquatic animals. Coots often dive underwater to collect food and may defend feeding territories aggressively. They build floating or waterside nests from reeds and other vegetation.',
    'image': 'EurasianCoot1.jpg',
    'quick_facts': {
        'family': 'Rallidae',
        'size': 'About 36–38 cm',
        'weight': 'About 500–1,000 g',
        'wingspan': 'About 70–80 cm',
        'diet': 'Aquatic plants, algae, seeds and small aquatic animals.',
        'habitat': 'Lakes, ponds, reservoirs, marshes and slow-moving waterways.',
        'behaviour': 'Swims, dives and aggressively defends feeding territories.',
        'activity': 'Diurnal',
        'nesting': 'A platform of reeds and vegetation, often floating or near water.',
        'breeding_season': 'Spring and summer in much of its range.',
        'clutch_size': 'Usually 5–10 eggs',
        'call': 'Harsh clucks, clicks and short explosive calls.',
        'lifespan': 'Several years; individuals may live over a decade.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, Asia, North Africa and parts of Australasia.'
    },
    'similar_birds': 'The Common Moorhen is the most likely confusion, but it has a red bill with a yellow tip rather than the Coot’s entirely white bill and frontal shield. Moorhens also have a more slender body and long toes without the Coot’s broad lobes. The Coot is generally more uniformly dark, while the Moorhen has white stripes along its flanks and white markings beneath the tail. The Little Grebe is smaller and has a pointed bill without a frontal shield. It also dives frequently and has a more compact, rounded shape. The Coot’s lobed toes are especially useful when the bird is seen walking on land or swimming close to shore. Juvenile Coots are browner and have a paler face and bill than adults. Adult Coots may gather in large flocks, while Moorhens are often more territorial. Bill colour, toe structure and flank markings are the best ways to separate these waterbirds.',
    'sources': [
        'https://en.wikipedia.org/wiki/Eurasian_coot',
        'https://www.rspb.org.uk/birds-and-wildlife/coot'
    ]
},

{
    'name': 'Eurasian Jay',
    'scientific': 'Garrulus glandarius',
    'description': 'The Eurasian Jay is a colourful member of the crow family, with pinkish-brown plumage, a pale throat, black moustachial stripe and a distinctive blue-and-black barred patch on each wing. Its head feathers can form a loose crest when raised. The bird has a strong bill and powerful feet, allowing it to handle acorns and other large food items. It inhabits deciduous and mixed forests, parks and wooded gardens. Acorns are especially important in its diet, and jays bury them in the ground for later use. This behaviour helps disperse oak trees. The species is alert and often gives loud, harsh alarm calls when disturbed. It is generally more secretive than many other members of the crow family.',
    'image': 'EurasianJay1.jpg',
    'quick_facts': {
        'family': 'Corvidae',
        'size': 'About 32–35 cm',
        'weight': 'About 140–190 g',
        'wingspan': 'About 52–58 cm',
        'diet': 'Acorns, nuts, seeds, insects, eggs and small animals.',
        'habitat': 'Deciduous and mixed forests, parks and wooded gardens.',
        'behaviour': 'Stores food, especially acorns; often gives loud alarm calls.',
        'activity': 'Diurnal',
        'nesting': 'Cup-shaped nest in a tree or dense shrub.',
        'breeding_season': 'Spring and early summer.',
        'clutch_size': 'Usually 4–7 eggs',
        'call': 'Harsh screeches, rattles and varied calls.',
        'lifespan': 'Several years; some individuals live well over a decade.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Across Europe, North Africa and much of Asia.'
    },
    'similar_birds': 'The Azure-winged Magpie has blue wings and a dark cap, but it is slimmer and has a much longer tail than the Eurasian Jay. Its body is greyish rather than pinkish-brown. The Eurasian Jay has a conspicuous blue-and-black barred wing patch that is more compact than the broad blue wing area of the Azure-winged Magpie. The Magpie is larger, black and white, with a very long tail and a different flight silhouette. The Eurasian Jay’s pale throat and black moustachial stripe are useful close-range marks. Its habit of hiding acorns is also distinctive among many woodland birds. Juvenile jays are generally duller, but the barred blue wing patch remains a useful feature. The Jay often flies between trees with a rather direct, undulating flight, while magpies may travel more openly across farmland. The combination of pinkish-brown body, blue wing patch and crow-like bill makes the Eurasian Jay distinctive.',
    'sources': [
        'https://en.wikipedia.org/wiki/Eurasian_jay',
        'https://www.rspb.org.uk/birds-and-wildlife/jay'
    ]
},

{
    'name': 'Eurasian Magpie',
    'scientific': 'Pica pica',
    'description': 'The Eurasian Magpie is a large, intelligent member of the crow family with striking black-and-white plumage and a very long graduated tail. Its head, breast and back are black, while the shoulders, belly and parts of the wings are white. The black feathers often show an iridescent blue or green sheen in sunlight. It has a strong bill and long legs, and it walks confidently across open ground. The species inhabits farmland, woodland edges, parks, gardens and towns. It is omnivorous, feeding on insects, seeds, fruit, carrion and small animals. Magpies are social and vocal, and they build large domed nests of sticks in trees or tall shrubs.',
    'image': 'EurasianMagpie1.jpg',
    'quick_facts': {
        'family': 'Corvidae',
        'size': 'About 44–46 cm, including the tail',
        'weight': 'About 180–270 g',
        'wingspan': 'About 52–60 cm',
        'diet': 'Insects, seeds, fruit, carrion and small animals.',
        'habitat': 'Farmland, woodland edges, parks, gardens and towns.',
        'behaviour': 'Intelligent and social; often forages on the ground.',
        'activity': 'Diurnal',
        'nesting': 'Large domed stick nest, often with a thorny outer structure.',
        'breeding_season': 'Spring.',
        'clutch_size': 'Usually 5–8 eggs',
        'call': 'Harsh chattering, rattling and repeated calls.',
        'lifespan': 'Several years; some individuals live over 15 years.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, North Africa and much of Asia.'
    },
    'similar_birds': 'The Eurasian Jay is smaller and more compact, with pinkish-brown plumage and a distinctive blue wing patch rather than extensive black-and-white plumage. The Eurasian Magpie has a much longer tail and a more elongated body. The Oriental Magpie-Robin is far smaller and has a different black-and-white pattern, with a much shorter tail relative to its body. The Black-billed Magpie of North America is closely related but is a separate species with slightly different proportions and range. The Eurasian Magpie’s white shoulder patches are conspicuous in flight, while its long tail is obvious when perched. Its black feathers often show a green or blue sheen in strong light. Juveniles are generally duller than adults, but their overall black-and-white pattern is already recognisable. Magpies often forage openly on lawns and fields, whereas jays are more closely associated with trees and woodland cover. Size, tail length and the arrangement of white patches are the most dependable visual clues.',
    'sources': [
        'https://en.wikipedia.org/wiki/Eurasian_magpie',
        'https://www.rspb.org.uk/birds-and-wildlife/magpie'
    ]
},

{
    'name': 'European Bee-eater',
    'scientific': 'Merops apiaster',
    'description': 'The European Bee-eater is a brightly coloured bird with a slender body, long pointed wings and elongated central tail feathers. Its plumage combines a yellow throat, turquoise-blue underparts, chestnut upperparts and a black eye-stripe. It feeds mainly on flying insects, especially bees and wasps, which it catches in the air from an exposed perch. Before swallowing a stinging insect, it often beats it against a branch to remove the sting. The species inhabits open country, river valleys, farmland and areas with suitable sandy banks for nesting. Bee-eaters are highly social and frequently gather in noisy groups. They excavate nesting tunnels in sandy or earthen banks, often forming colonies.',
    'image': 'EuropeanBee-eater1.jpg',
    'quick_facts': {
        'family': 'Meropidae',
        'size': 'About 25–29 cm, including elongated tail feathers',
        'weight': 'About 45–80 g',
        'wingspan': 'About 36–40 cm',
        'diet': 'Flying insects, particularly bees, wasps and dragonflies.',
        'habitat': 'Open country, river valleys, farmland and sandy nesting banks.',
        'behaviour': 'Aerial insect hunter; often perches in groups.',
        'activity': 'Diurnal',
        'nesting': 'A tunnel excavated into a sandy or earthen bank.',
        'breeding_season': 'Spring and summer in its European breeding range.',
        'clutch_size': 'Usually 4–7 eggs',
        'call': 'Rolling, liquid prruup calls, often given in flight.',
        'lifespan': 'Several years; some individuals live longer.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Breeds in Europe and western Asia and winters in Africa.'
    },
    'similar_birds': 'The Blue-tailed Bee-eater is a common comparison in parts of Asia, but it has a greener body and a conspicuous blue tail. The European Bee-eater has a more chestnut-coloured back and a yellow throat. The Green Bee-eater is much smaller and predominantly green, with a different head pattern and shorter body. The European Bee-eater also has a longer, more pointed appearance in flight. The Blue-cheeked Bee-eater is slimmer and greener, with a blue cheek and throat pattern rather than the European Bee-eater’s broad yellow throat. Male and female European Bee-eaters are similar, although males may have slightly stronger colours and longer tail streamers. Juveniles are generally duller and have shorter central tail feathers. All bee-eaters catch insects in flight, so feeding behaviour confirms the family but does not identify the species. The combination of chestnut upperparts, yellow throat, turquoise underparts and black eye-stripe is the most useful field mark.',
    'sources': [
        'https://en.wikipedia.org/wiki/European_bee-eater',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'European Goldfinch',
    'scientific': 'Carduelis carduelis',
    'description': 'The European Goldfinch is a small, colourful finch with a red face, black-and-white head, warm brown back and bright yellow wing bars. Its wings are black with a broad yellow stripe that is especially conspicuous in flight. The bill is slender and pointed, well suited to extracting seeds from thistles and other plants. It inhabits gardens, orchards, farmland, woodland edges and parks. Goldfinches feed mainly on seeds, although insects are also taken during the breeding season. They are sociable and often gather in flocks outside the breeding period. Their liquid, tinkling calls and lively song are among their most recognisable features.',
    'image': 'EuropeanGoldfinch1.jpg',
    'quick_facts': {
        'family': 'Fringillidae',
        'size': 'About 12–13 cm',
        'weight': 'About 14–19 g',
        'wingspan': 'About 21–25 cm',
        'diet': 'Seeds, particularly thistle and teasel seeds; also insects.',
        'habitat': 'Gardens, orchards, farmland, parks and woodland edges.',
        'behaviour': 'Often feeds in flocks and climbs seed heads to reach food.',
        'activity': 'Diurnal',
        'nesting': 'Small, neat cup-shaped nest in a tree or shrub.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 4–6 eggs',
        'call': 'Liquid tinkling notes and a lively, twittering song.',
        'lifespan': 'Several years; some individuals live over a decade.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, North Africa and western and central Asia.'
    },
    'similar_birds': 'The European Greenfinch is larger and stockier, with a heavier bill and much more extensive greenish-yellow plumage. It lacks the Goldfinch’s red face and black-and-white head. The Siskin is smaller and more streaked, with yellow wing markings but no red facial mask. Female Goldfinches are less brightly coloured than males, but they still show the red face and yellow wing bar. The Goldfinch’s black wings with a broad yellow stripe are particularly distinctive in flight. The Linnet is another small finch, but it has a different head pattern and lacks the Goldfinch’s bold wing stripe. Juvenile Goldfinches have a brownish head without the adult red-and-black facial pattern, although the yellow wing bar remains useful. Goldfinches often feed on thistles and teasels, while Greenfinches commonly take a wider variety of seeds. The facial mask, wing pattern and bill shape together distinguish the species reliably.',
    'sources': [
        'https://en.wikipedia.org/wiki/European_goldfinch',
        'https://www.rspb.org.uk/birds-and-wildlife/goldfinch'
    ]
},

{
    'name': 'European Greenfinch',
    'scientific': 'Chloris chloris',
    'description': 'The European Greenfinch is a robust finch with a thick conical bill and predominantly olive-green plumage. Adult males are brighter yellow-green, with yellow markings on the wings and tail. Females are duller and browner, with more streaking and less extensive yellow. It inhabits gardens, parks, orchards, hedgerows, farmland and open woodland. Its powerful bill allows it to crack hard seeds, and it also feeds on buds and berries. Greenfinches often gather in flocks outside the breeding season and may visit bird feeders. Their calls include nasal wheezes and a long, twittering song.',
    'image': 'EuropeanGreenfinch1.jpg',
    'quick_facts': {
        'family': 'Fringillidae',
        'size': 'About 14–16 cm',
        'weight': 'About 25–35 g',
        'wingspan': 'About 24–27 cm',
        'diet': 'Seeds, buds, berries and occasional insects.',
        'habitat': 'Gardens, parks, farmland, hedgerows and open woodland.',
        'behaviour': 'Often feeds in flocks; readily visits feeders.',
        'activity': 'Diurnal',
        'nesting': 'Cup-shaped nest in a shrub, hedge or tree.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 4–6 eggs',
        'call': 'Nasal wheezes, chirps and a twittering song.',
        'lifespan': 'Several years; some individuals live over a decade.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, North Africa and western Asia.'
    },
    'similar_birds': 'The European Goldfinch is smaller and more colourful, with a red face and black-and-white head. The Greenfinch has a heavier bill and lacks the Goldfinch’s facial mask. The Siskin is smaller and more slender, with stronger dark streaking and a different wing pattern. Female Greenfinches are browner than males, but they remain relatively bulky and have a noticeably powerful bill. The Yellowhammer is another yellowish bird, but it is a bunting with a different head pattern and a slimmer bill. The Greenfinch’s yellow wing and tail markings are useful in flight. Male birds are especially bright during the breeding season, while females show more muted olive and brown tones. Greenfinches often feed on larger or harder seeds than some smaller finches. The combination of stocky shape, thick bill and olive-green plumage is the best starting point for identification.',
    'sources': [
        'https://en.wikipedia.org/wiki/European_greenfinch',
        'https://www.rspb.org.uk/birds-and-wildlife/greenfinch'
    ]
},

{
    'name': 'European Robin',
    'scientific': 'Erithacus rubecula',
    'description': 'The European Robin is a small, round-bodied songbird recognised by its bright orange-red face and breast, which are bordered by grey. Its upperparts are olive-brown, while the belly is pale and the legs are slender. Both sexes look alike, and juveniles are brown and spotted before developing the adult orange breast. It inhabits woodland, gardens, parks, hedgerows and scrub. Robins feed on insects, worms, spiders and other small invertebrates, and they also take berries and seeds. They often forage on the ground and may follow gardeners or other disturbances that expose prey. The male and female both sing, and their clear, melodious song can be heard throughout much of the year.',
    'image': 'EuropeanRobin1.jpg',
    'quick_facts': {
        'family': 'Muscicapidae',
        'size': 'About 12.5–14 cm',
        'weight': 'About 14–21 g',
        'wingspan': 'About 20–22 cm',
        'diet': 'Insects, worms, spiders, berries and seeds.',
        'habitat': 'Woodland, gardens, parks, hedgerows and scrub.',
        'behaviour': 'Often forages on the ground and sings from exposed perches.',
        'activity': 'Diurnal; may sing at night near artificial lights.',
        'nesting': 'Cup-shaped nest in a cavity, bank, root mass or dense vegetation.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 4–6 eggs',
        'call': 'Clear, melodious song and sharp ticking alarm notes.',
        'lifespan': 'Often 1–2 years on average in the wild, with longer-lived birds recorded.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, western Asia and parts of North Africa.'
    },
    'similar_birds': 'The Bluethroat is a close comparison in some regions because males also have a colourful throat, but its blue throat pattern is very different from the Robin’s orange breast. The Common Redstart has an orange-red tail and a more slender body, while the Robin has a rounded shape and a broad orange breast. The Red-breasted Flycatcher is smaller and has a different facial pattern, with a more limited orange area in adult males. Juvenile Robins are brown and spotted, making them resemble other young woodland birds until their orange feathers develop. The Robin’s orange colour extends across the face and breast in one broad patch, bordered by grey. Its round body, large dark eye and relatively short tail are also useful clues. Robins often hold a low, upright posture and forage close to the ground. Both sexes sing, unlike many songbirds in which the female is relatively quiet. The orange breast and familiar clear song are the most reliable ways to recognise an adult European Robin.',
    'sources': [
        'https://en.wikipedia.org/wiki/European_robin',
        'https://www.rspb.org.uk/birds-and-wildlife/robin'
    ]
},

{
    'name': 'European Roller',
    'scientific': 'Coracias garrulus',
    'description': 'The European Roller is a striking blue bird with a large head, strong bill and broad wings. Its plumage combines turquoise-blue underparts, a greenish-blue head and neck, chestnut back and dark flight feathers. The wings appear especially vivid in flight, when their blue and black pattern becomes visible. It inhabits open woodland, farmland, grassland and dry country with scattered trees or suitable nesting cavities. It feeds on large insects, reptiles, small amphibians and occasionally small mammals. Rollers often hunt from an exposed perch, dropping onto prey on the ground. They are strong fliers and perform rolling or tumbling displays during courtship, which gives the species its name.',
    'image': 'EuropeanRoller1.jpg',
    'quick_facts': {
        'family': 'Coraciidae',
        'size': 'About 29–32 cm',
        'weight': 'About 100–200 g',
        'wingspan': 'About 52–58 cm',
        'diet': 'Large insects, reptiles, amphibians and small mammals.',
        'habitat': 'Open woodland, farmland, grassland and dry country.',
        'behaviour': 'Perch-and-pounce hunter; performs rolling courtship displays.',
        'activity': 'Diurnal',
        'nesting': 'Tree cavities, holes in buildings or other sheltered cavities.',
        'breeding_season': 'Spring and summer in its European breeding range.',
        'clutch_size': 'Usually 3–5 eggs',
        'call': 'Harsh, crow-like rattling calls.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Breeds in Europe and western Asia and winters in sub-Saharan Africa.'
    },
    'similar_birds': 'The Indian Roller is the closest familiar comparison, but it is generally more extensively blue and has a different pattern on the wings and back. The European Roller has a distinctive chestnut back and a greenish-blue head. The Lilac-breasted Roller is an African species with a much more varied combination of lilac, turquoise and blue plumage. It has a longer tail and a different overall pattern. The European Bee-eater is slimmer, with pointed wings and a long narrow bill, while the Roller has a larger head and a heavier bill. Both species may appear bright blue in flight, but the Bee-eater has a more streamlined silhouette. Juvenile European Rollers are duller and less vivid than adults, with less extensive blue colouring. The Roller usually hunts from an exposed perch and drops onto prey, while bee-eaters catch flying insects in the air. The chestnut back, large head and broad wings are the most useful features for separating the European Roller from other blue birds.',
    'sources': [
        'https://en.wikipedia.org/wiki/European_roller',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'European Serin',
    'scientific': 'Serinus serinus',
    'description': 'The European Serin is a very small finch with a short, thick bill and heavily streaked plumage. Adult males have a bright yellow forehead, face and breast, while females are duller and more heavily streaked. Both sexes show yellow markings in the wings and tail. It inhabits open woodland, orchards, parks, gardens and areas with scattered trees. The species feeds mainly on small seeds, buds and plant material, although insects are also taken. It often forages on the ground or among low vegetation. The male has a rapid, high-pitched song that can sound like a continuous rattling or buzzing trill.',
    'image': 'EuropeanSerin1.jpg',
    'quick_facts': {
        'family': 'Fringillidae',
        'size': 'About 11–12 cm',
        'weight': 'About 10–14 g',
        'wingspan': 'About 18–20 cm',
        'diet': 'Small seeds, buds and occasional insects.',
        'habitat': 'Open woodland, orchards, parks, gardens and scrub.',
        'behaviour': 'Often forages on the ground and in low vegetation.',
        'activity': 'Diurnal',
        'nesting': 'Small cup-shaped nest in a tree or shrub.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 3–5 eggs',
        'call': 'Rapid, high-pitched trills and rattling song.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, North Africa and western Asia.'
    },
    'similar_birds': 'The European Goldfinch is larger and has a much more distinctive red face and black-and-white head. The European Serin lacks the Goldfinch’s facial mask and has heavier streaking across its body. The Siskin is also small and yellowish, but it has a longer, more pointed bill and stronger dark streaking. Male Serins show yellow concentrated on the face and breast, whereas male Siskins often show yellow in the wing and tail with a different head pattern. The Greenfinch is much larger and has a heavier bill. Female Serins can be difficult to identify because they are brownish and streaked, but their small size and short bill are useful clues. The Serin’s rapid, rattling song is one of its most recognisable features. In flight, the yellow wing markings can be seen, but they are less extensive than those of some other finches. Careful comparison of size, bill shape and facial pattern is essential.',
    'sources': [
        'https://en.wikipedia.org/wiki/European_serin',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'European Stonechat',
    'scientific': 'Saxicola rubicola',
    'description': 'The European Stonechat is a small, compact songbird of open country, heathland, grassland and scrub. The male has a black head, orange-red breast and white patches on the sides of the neck and wings. The female is browner and more streaked, with a less sharply defined head pattern. Both sexes have a short tail and an upright posture when perched. The species hunts insects from exposed bushes, fence posts and other low perches. It often makes short flights to catch prey before returning to a lookout. Its call is a sharp ticking sound, sometimes accompanied by a brief, scratchy song.',
    'image': 'EuropeanStonechat1.jpg',
    'quick_facts': {
        'family': 'Muscicapidae',
        'size': 'About 11.5–13 cm',
        'weight': 'About 13–17 g',
        'wingspan': 'About 18–21 cm',
        'diet': 'Insects and other small invertebrates.',
        'habitat': 'Heathland, grassland, scrub, farmland and coastal open country.',
        'behaviour': 'Perches conspicuously and makes short flights to catch insects.',
        'activity': 'Diurnal',
        'nesting': 'Low cup-shaped nest concealed in vegetation.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 4–6 eggs',
        'call': 'Sharp ticking notes and a short, scratchy song.',
        'lifespan': 'Several years; maximum lifespan varies.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, North Africa and western Asia.'
    },
    'similar_birds': 'The African Stonechat, often called the Common Stonechat, is the closest comparison, but it is a separate species with a different geographical range. Male European Stonechats generally show a distinctive white rump and a particular arrangement of white patches on the neck and wings. The African species can show a more extensive orange breast and different proportions in the white collar. The Whinchat has a strong pale supercilium and a dark eye-stripe, which are especially noticeable in the male. Female Whinchats are also more strongly patterned around the face than female European Stonechats. The European Stonechat’s black head and orange breast are its most obvious features. Its short tail and upright posture are shared with other stonechats, so they should not be used alone. Juveniles are brown and streaked, making them resemble other young chats. The ticking call and exposed-perch hunting behaviour help identify the group, while plumage and geography help establish the species.',
    'sources': [
        'https://en.wikipedia.org/wiki/European_stonechat',
        'https://www.rspb.org.uk/birds-and-wildlife/stonechat'
    ]
},

{
    'name': 'Galah',
    'scientific': 'Eolophus roseicapilla',
    'description': 'The Galah is a familiar Australian cockatoo with a pink face and breast, pale grey back and wings, and a short erectile crest. Its strong curved bill is pale, while its legs are grey. Both sexes look similar, although the iris colour differs in adult males and females. Galahs inhabit open woodland, grassland, farmland, parks and towns. They feed mainly on seeds, especially those collected from the ground, but also eat roots, berries and other plant material. They are highly social and often gather in large flocks. Their calls are loud and harsh, and their flight is strong and direct.',
    'image': 'Galah1.jpg',
    'quick_facts': {
        'family': 'Cacatuidae',
        'size': 'About 35 cm',
        'weight': 'About 270–350 g',
        'wingspan': 'About 70–80 cm',
        'diet': 'Seeds, roots, berries and other plant material.',
        'habitat': 'Open woodland, grassland, farmland, parks and towns.',
        'behaviour': 'Highly social; often feeds and roosts in large flocks.',
        'activity': 'Diurnal',
        'nesting': 'Tree hollow.',
        'breeding_season': 'Varies by region, often spring and summer.',
        'clutch_size': 'Usually 2–5 eggs',
        'call': 'Loud, harsh screeches and squawks.',
        'lifespan': 'Often several decades in captivity; wild lifespan is shorter.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Across much of Australia.'
    },
    'similar_birds': 'The Major Mitchell’s Cockatoo is another pink Australian cockatoo, but it has a much more elaborate red-and-yellow crest and a pale body. The Galah has a short, simple crest and a grey back and wings. The Little Corella is mostly white and lacks the Galah’s pink breast and face. The Sulphur-crested Cockatoo is also white, with a prominent yellow crest. The Galah’s combination of pink underparts and grey upperparts is distinctive. Adult males generally have dark brown irises, while females have reddish irises, although lighting can make this difficult to judge. Juvenile Galahs resemble adults but may have duller plumage. The Cockatiel is much smaller and slimmer, with orange cheek patches and a long pointed tail. Size, body colour and crest shape are the most reliable ways to separate the Galah from other Australian cockatoos.',
    'sources': [
        'https://en.wikipedia.org/wiki/Galah',
        'https://www.australian.museum/learn/animals/birds/'
    ]
},

{
    'name': 'Golden Eagle',
    'scientific': 'Aquila chrysaetos',
    'description': 'The Golden Eagle is a large, powerful raptor with broad wings, a long tail and a dark brown body. Adults have golden-brown feathers on the nape and crown, which give the species its name. The bill is strongly hooked, and the legs are feathered down to the toes. It inhabits mountains, open moorland, tundra, steppe and other landscapes with suitable hunting grounds. Its diet includes mammals, birds and occasionally reptiles, with prey size varying by region. Golden Eagles often soar for long periods on broad wings and may hunt by stooping or gliding low over the ground. They build large stick nests on cliffs or in tall trees.',
    'image': 'GoldenEagle1.jpg',
    'quick_facts': {
        'family': 'Accipitridae',
        'size': 'About 75–90 cm',
        'weight': 'About 3–6.5 kg',
        'wingspan': 'About 1.8–2.3 m',
        'diet': 'Mammals, birds and occasionally reptiles.',
        'habitat': 'Mountains, moorland, tundra, steppe and open country.',
        'behaviour': 'Soars extensively and hunts with powerful glides and stoops.',
        'activity': 'Diurnal',
        'nesting': 'Large stick nest on a cliff ledge or tall tree.',
        'breeding_season': 'Varies geographically, generally spring.',
        'clutch_size': 'Usually 1–3 eggs',
        'call': 'High-pitched whistles and yelping calls, often near the nest.',
        'lifespan': 'Can live for several decades.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'North America, Europe, North Africa and much of Asia.'
    },
    'similar_birds': 'The White-tailed Eagle is generally larger and has broader wings and a much heavier bill. Adult White-tailed Eagles have a pale head and a white tail, while Golden Eagles retain a dark body and golden nape. The Steppe Eagle is another large brown eagle, but it has different proportions and usually lacks the Golden Eagle’s golden nape. Juvenile Golden Eagles can show white patches at the base of the tail and on the wings, which may cause confusion with other large eagles. The Golden Eagle has relatively long wings with slightly raised tips when soaring. Its legs are feathered down to the toes, a useful feature when seen well. The Common Buzzard is much smaller and has shorter, broader wings and a more compact body. Golden Eagles often soar with a steady, powerful silhouette, while buzzards may show more obvious variation in wing shape and underwing pattern. Size, leg feathering, tail shape and the pattern of pale areas in young birds are all important identification clues.',
    'sources': [
        'https://en.wikipedia.org/wiki/Golden_eagle',
        'https://www.allaboutbirds.org/guide/Golden_Eagle/lifehistory'
    ]
},

{
    'name': 'Golden Pheasant',
    'scientific': 'Chrysolophus pictus',
    'description': 'The Golden Pheasant is a brilliantly coloured pheasant native to forests and mountainous regions of China. The male has a golden-yellow crest, bright red body, orange-and-black striped neck cape and long barred tail. The female is much duller, with mottled brown plumage that provides camouflage on the forest floor. It feeds on seeds, leaves, berries and insects, usually foraging on the ground. The species inhabits dense woodland, bamboo thickets and forest edges. Males perform elaborate displays, spreading their neck cape and showing off their bright plumage. Despite their vivid colours, Golden Pheasants can be surprisingly difficult to see in dense vegetation.',
    'image': 'GoldenPheasant1.jpg',
    'quick_facts': {
        'family': 'Phasianidae',
        'size': 'About 90–105 cm in males, including the tail; females smaller',
        'weight': 'About 500–900 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Seeds, leaves, berries, shoots and insects.',
        'habitat': 'Dense woodland, bamboo thickets and forest edges.',
        'behaviour': 'Mostly ground-dwelling; males perform elaborate courtship displays.',
        'activity': 'Diurnal',
        'nesting': 'A shallow scrape on the ground, concealed by vegetation.',
        'breeding_season': 'Spring and early summer.',
        'clutch_size': 'Usually 5–12 eggs',
        'call': 'Short whistles, clucks and other pheasant-like calls.',
        'lifespan': 'Several years; longer in captivity.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Native to central China; introduced populations exist elsewhere.'
    },
    'similar_birds': 'The Lady Amherst’s Pheasant is the closest comparison because the male also has a long tail and an elaborate neck cape. However, its cape is predominantly white and black rather than orange and black. The Golden Pheasant has a bright yellow crest and a mostly red body, while the Lady Amherst’s Pheasant has a darker greenish body and a different tail pattern. The Reeves’s Pheasant has an exceptionally long tail with pale and dark bands and lacks the Golden Pheasant’s golden crest. Female Golden Pheasants are mottled brown and may resemble other female pheasants, so location and body proportions matter. The male’s golden crest and orange neck cape are unmistakable when seen clearly. Both sexes spend much of their time on the ground, but males are often noticed during display. Juveniles resemble females before the male’s vivid adult plumage develops. The colour of the crest, neck cape and tail pattern are the most reliable features for separating these ornamental pheasants.',
    'sources': [
        'https://en.wikipedia.org/wiki/Golden_pheasant',
        'https://www.birdlife.org/'
    ]
},

{
    'name': 'Golden-fronted Leafbird',
    'scientific': 'Chloropsis aurifrons',
    'description': 'The Golden-fronted Leafbird is a medium-sized, predominantly green songbird of South and Southeast Asia. The male has a bright golden-orange forehead, a black face and throat, and a blue moustachial marking. Females are greener and lack the male’s extensive black facial pattern. Its slightly curved bill is adapted for taking insects, nectar and fruit. It inhabits forests, woodland edges, plantations and mature gardens. The species is active among the canopy and often moves rapidly between branches. Its varied calls can include whistles and imitations of other birds. Leafbirds are sometimes mistaken for other green species when seen briefly through foliage.',
    'image': 'Golden-FrontedLeafbird1.jpg',
    'quick_facts': {
        'family': 'Chloropseidae',
        'size': 'About 17–20 cm',
        'weight': 'About 25–35 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Insects, nectar and fruit.',
        'habitat': 'Forests, woodland edges, plantations and mature gardens.',
        'behaviour': 'Active canopy feeder; may imitate other birds.',
        'activity': 'Diurnal',
        'nesting': 'Small cup-shaped nest suspended in a tree or shrub.',
        'breeding_season': 'Varies geographically.',
        'clutch_size': 'Usually 2–3 eggs',
        'call': 'Musical whistles, chatters and imitative notes.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and Southeast Asia.'
    },
    'similar_birds': 'The Blue-winged Leafbird is another green leafbird, but it has a different arrangement of blue and black facial markings and lacks the Golden-fronted Leafbird’s golden-orange forehead. The Orange-bellied Leafbird has a conspicuous orange belly, which the Golden-fronted Leafbird does not show. The Common Iora is much smaller and has a shorter bill and a different yellow-and-green pattern. Male Golden-fronted Leafbirds have a black face and throat with a blue moustachial stripe, making them relatively easy to recognise. Females are greener and less strongly marked, so they may be confused with other green canopy birds. The leafbird’s slightly curved bill and active feeding behaviour are useful clues. It often takes fruit and nectar as well as insects, while some similar green birds have more specialised diets. The Golden-fronted Leafbird’s forehead colour is the clearest adult male field mark. Geographic range is also important because several leafbird species overlap in parts of Southeast Asia.',
    'sources': [
        'https://en.wikipedia.org/wiki/Golden-fronted_leafbird',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Great Hornbill',
    'scientific': 'Buceros bicornis',
    'description': 'The Great Hornbill is one of the largest hornbills, recognised by its enormous curved bill and prominent yellow-and-black casque. Its body is mainly black, with a white neck, white tail band and white patches on the wings. The bill and casque appear yellow because the bird rubs them against a preen gland that produces coloured secretions. It inhabits mature tropical forests, where it feeds mainly on fruit, especially figs, but also takes small animals. Great Hornbills are strong fliers and produce loud wingbeats that can be heard from a considerable distance. They nest in large tree cavities, with the female sealing herself inside during incubation and chick-rearing, leaving only a narrow opening through which the male passes food.',
    'image': 'GreatHornbill1.jpg',
    'quick_facts': {
        'family': 'Bucerotidae',
        'size': 'About 95–120 cm',
        'weight': 'About 2–4 kg',
        'wingspan': 'About 1.5 m',
        'diet': 'Mainly fruit, especially figs; also small animals.',
        'habitat': 'Mature tropical and subtropical forests.',
        'behaviour': 'Arboreal and often social; makes loud wingbeats in flight.',
        'activity': 'Diurnal',
        'nesting': 'Large tree cavity; female seals herself inside during nesting.',
        'breeding_season': 'Varies geographically, often linked to seasonal fruit availability.',
        'clutch_size': 'Usually 1–2 eggs',
        'call': 'Loud barking, honking and booming calls.',
        'lifespan': 'Can live for several decades.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and parts of mainland Southeast Asia.'
    },
    'similar_birds': 'The Rhinoceros Hornbill is a close comparison, but its casque curves upwards and forwards in a distinctive horn-like shape. The Great Hornbill has a larger, more box-like casque with a prominent ridge along the top. The Wreathed Hornbill is slimmer and has a different casque structure, with ridges around the base. The Great Hornbill also has a conspicuous white neck and a broad white band across the tail. The Oriental Pied Hornbill is much smaller and has a mostly white body with black markings. The Great Hornbill’s enormous size and powerful bill make it difficult to confuse with smaller species. Females have a smaller casque and different eye and facial-skin colours from males, which can help distinguish the sexes at close range. Juveniles have less developed casques and duller facial colours. Size, casque shape, tail pattern and neck colour are the most useful field marks.',
    'sources': [
        'https://en.wikipedia.org/wiki/Great_hornbill',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Great Spotted Woodpecker',
    'scientific': 'Dendrocopos major',
    'description': 'The Great Spotted Woodpecker is a medium-sized black-and-white woodpecker with a powerful bill and stiff tail feathers used for support while climbing. It has a black back, large white shoulder patches and white underparts. The male has a red patch on the back of the head, while females lack this mark. Both sexes have red undertail coverts, and juveniles show a red crown. It inhabits deciduous and coniferous forests, parks and large gardens. It feeds on insects, larvae, seeds and nuts, often extracting food from tree bark. Its loud drumming is used for communication and territory defence. It excavates a nesting cavity in a tree trunk or branch.',
    'image': 'GreatSpottedWoodpecker1.jpg',
    'quick_facts': {
        'family': 'Picidae',
        'size': 'About 20–24 cm',
        'weight': 'About 70–100 g',
        'wingspan': 'About 34–39 cm',
        'diet': 'Insects, larvae, seeds, nuts and occasionally eggs or nestlings.',
        'habitat': 'Deciduous and coniferous forests, parks and large gardens.',
        'behaviour': 'Climbs trunks and branches; drums on wood and probes bark.',
        'activity': 'Diurnal',
        'nesting': 'A cavity excavated in a tree trunk or branch.',
        'breeding_season': 'Spring.',
        'clutch_size': 'Usually 4–7 eggs',
        'call': 'Sharp kik calls and rapid drumming.',
        'lifespan': 'Several years; individuals may live over a decade.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, North Africa and much of temperate Asia.'
    },
    'similar_birds': 'The Lesser Spotted Woodpecker is much smaller and has a more delicate bill and body. It has a different pattern of black-and-white barring and lacks the Great Spotted Woodpecker’s large white shoulder patches. The Middle Spotted Woodpecker has a red crown and a more extensively streaked face, with a different pattern on the underparts. The Syrian Woodpecker is very similar to the Great Spotted Woodpecker, but it has a different pattern around the shoulder and neck and a longer-looking bill. Male Great Spotted Woodpeckers have a red patch on the back of the head, while females lack it. Juveniles have a red crown rather than the adult male’s small red nape patch. The Great Spotted Woodpecker’s large white shoulder patches are among its most useful field marks. Its loud drumming and habit of climbing tree trunks are typical of woodpeckers but do not alone identify the species. Careful attention to size, shoulder markings and the pattern on the head is necessary when separating similar spotted woodpeckers.',
    'sources': [
        'https://en.wikipedia.org/wiki/Great_spotted_woodpecker',
        'https://www.rspb.org.uk/birds-and-wildlife/great-spotted-woodpecker'
    ]
},

{
    'name': 'Greater Coucal',
    'scientific': 'Centropus sinensis',
    'description': 'The Greater Coucal is a large, heavy-bodied cuckoo with glossy black head and underparts, chestnut wings and a long black tail. Its red eyes and strong black bill give it a striking appearance. Unlike many cuckoos, it is not a brood parasite and builds its own nest. It inhabits scrub, grassland, plantations, gardens, marsh edges and agricultural areas. The bird feeds on insects, small reptiles, frogs, rodents, eggs and nestlings. It usually walks or hops through dense vegetation rather than flying for long distances. Its deep, resonant calls are often heard at dawn and during the breeding season. The nest is a large domed structure hidden in thick vegetation.',
    'image': 'GreaterCoucal1.jpg',
    'quick_facts': {
        'family': 'Cuculidae',
        'size': 'About 48–52 cm',
        'weight': 'About 200–350 g',
        'wingspan': 'About 50–60 cm',
        'diet': 'Insects, reptiles, frogs, rodents, eggs and small birds.',
        'habitat': 'Scrub, grassland, plantations, gardens and marsh edges.',
        'behaviour': 'Mostly walks through dense vegetation; generally solitary or in pairs.',
        'activity': 'Diurnal',
        'nesting': 'Large domed nest concealed in dense vegetation.',
        'breeding_season': 'Varies geographically, often during the rainy season.',
        'clutch_size': 'Usually 2–4 eggs',
        'call': 'Deep, resonant hoop-hoop calls.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and much of Southeast Asia.'
    },
    'similar_birds': 'The Lesser Coucal is smaller and has a more compact body, shorter tail and different proportions. The Greater Coucal has a much longer tail and a larger, heavier appearance. The Pheasant Coucal of Australia is also large and ground-dwelling, but it has a streaked brown body rather than the Greater Coucal’s black and chestnut plumage. The Greater Coucal’s red eye is a useful close-range feature. Its chestnut wings contrast sharply with its black head, body and tail. Juveniles may be browner and more streaked than adults, making them less striking. The bird’s deep booming call is characteristic and often reveals its presence in dense vegetation. Unlike many cuckoos, it builds its own nest and raises its young. Size, wing colour, tail length and the deep call are the best clues for identifying the Greater Coucal.',
    'sources': [
        'https://en.wikipedia.org/wiki/Greater_coucal',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Greater Flamingo',
    'scientific': 'Phoenicopterus roseus',
    'description': 'The Greater Flamingo is a very large wading bird with long legs, a long neck and a distinctive downcurved bill. Its plumage is mainly pale pink or whitish, with brighter pink and red tones on the wings and black flight feathers. The bill is pink with a black tip and is specially adapted for filter-feeding in shallow water. The species inhabits lagoons, salt pans, estuaries, coastal mudflats and large alkaline lakes. It feeds on algae, small crustaceans and other tiny aquatic organisms, filtering food from water and mud. Flamingos are highly social and often gather in enormous flocks. They build raised mud nests, usually in colonies, and both parents care for the chick.',
    'image': 'GreaterFlamingo1.jpg',
    'quick_facts': {
        'family': 'Phoenicopteridae',
        'size': 'About 120–145 cm',
        'weight': 'About 2–4 kg',
        'wingspan': 'About 140–165 cm',
        'diet': 'Algae, small crustaceans and other tiny aquatic organisms.',
        'habitat': 'Lagoons, salt pans, estuaries, mudflats and alkaline lakes.',
        'behaviour': 'Highly social filter-feeder; often gathers in large flocks.',
        'activity': 'Active by day and night.',
        'nesting': 'Raised mud mound, usually in a colony.',
        'breeding_season': 'Varies with water conditions and geography.',
        'clutch_size': 'Usually 1 egg',
        'call': 'Loud honking and nasal contact calls.',
        'lifespan': 'Can live for several decades.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Africa, southern Europe, the Middle East and South Asia.'
    },
    'similar_birds': 'The Lesser Flamingo is smaller and generally has a much deeper pink colour, especially on the body and wings. Its bill is darker and has a different shape, with a more extensive black area. The Greater Flamingo is paler and has a larger, heavier body and longer bill. The Chilean Flamingo has greyish legs with pink joints, while the Greater Flamingo has pink legs. The American Flamingo is more intensely coloured, with bright pink plumage and a different geographical range. Young Greater Flamingos are greyish-white rather than pink, and gradually develop pink plumage as they mature. The Greater Flamingo’s large size and pale overall appearance are useful clues in mixed flocks. All flamingos feed by filtering small organisms from water, so feeding behaviour identifies the group rather than the species. Leg colour, bill shape, body size and plumage intensity are the most useful features for separating Greater and Lesser Flamingos.',
    'sources': [
        'https://en.wikipedia.org/wiki/Greater_flamingo',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Greater Racket-tailed Drongo',
    'scientific': 'Dicrurus paradiseus',
    'description': 'The Greater Racket-tailed Drongo is a striking black forest bird with a glossy sheen, a prominent crest and extraordinary elongated outer tail feathers ending in racket-shaped tips. The racket feathers are especially developed in adult birds and are among the species’ most distinctive features. Its red eyes and strong bill add to its dramatic appearance. It inhabits tropical forests, plantations and wooded areas across South and Southeast Asia. The bird feeds mainly on insects, which it catches in flight or gleans from foliage. It is highly vocal and can imitate the calls of other birds. It often joins mixed-species feeding flocks and may use calls to influence the behaviour of other birds.',
    'image': 'GreaterRacket-TailedDrongo1.jpg',
    'quick_facts': {
        'family': 'Dicruridae',
        'size': 'About 30–65 cm, including elongated tail feathers',
        'weight': 'About 50–100 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Insects and other small invertebrates.',
        'habitat': 'Tropical and subtropical forests, plantations and wooded hills.',
        'behaviour': 'Aerial insect hunter; vocal and capable of mimicry.',
        'activity': 'Diurnal',
        'nesting': 'Cup-shaped nest suspended from a horizontal branch.',
        'breeding_season': 'Varies geographically.',
        'clutch_size': 'Usually 2–4 eggs',
        'call': 'Complex whistles, metallic notes and imitations of other birds.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and Southeast Asia.'
    },
    'similar_birds': 'The Black Drongo is smaller and has a deeply forked tail rather than the Greater Racket-tailed Drongo’s long outer feathers with racket-shaped tips. The Black Drongo also lacks the prominent crest. The Ashy Drongo is grey rather than glossy black and has a different tail shape. The Spangled Drongo is another dark drongo, but its body has conspicuous pale feather spots and it lacks the same dramatic rackets. The Greater Racket-tailed Drongo’s elongated tail feathers may be difficult to see when damaged or moulting, so the crest and overall size are also important. Adult birds have the most developed rackets, while immature birds may have shorter or less obvious tail extensions. Its red eyes and glossy plumage are useful at close range. The species often gives complex calls and imitations, which can help distinguish it from quieter drongos. The combination of crest, racket-shaped tail and forest habitat is the strongest identification clue.',
    'sources': [
        'https://en.wikipedia.org/wiki/Greater_racket-tailed_drongo',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Grey Butcherbird',
    'scientific': 'Cracticus torquatus',
    'description': 'The Grey Butcherbird is a medium-sized Australian songbird with grey upperparts, white underparts and a distinctive black-and-white head pattern. It has a strong hooked bill, reflecting its predatory feeding habits. The bird hunts insects, small reptiles, frogs and occasionally small birds and mammals. It often waits on an exposed perch before dropping onto prey or catching it in a short flight. The species inhabits woodland, scrub, gardens and suburban areas. Its melodious, varied song is one of its most attractive features, although its hunting behaviour is decidedly less gentle. It sometimes stores prey by impaling it on a thorn or sharp branch.',
    'image': 'GreyButcherbird1.jpg',
    'quick_facts': {
        'family': 'Artamidae',
        'size': 'About 27–30 cm',
        'weight': 'About 70–100 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Insects, reptiles, frogs, small birds and small mammals.',
        'habitat': 'Woodland, scrub, gardens and suburban areas.',
        'behaviour': 'Perch-and-pounce hunter; may impale prey for storage.',
        'activity': 'Diurnal',
        'nesting': 'Cup-shaped nest in a tree or shrub.',
        'breeding_season': 'Spring and summer.',
        'clutch_size': 'Usually 2–5 eggs',
        'call': 'Rich, melodious whistles and varied phrases.',
        'lifespan': 'Several years; maximum lifespan varies.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Across much of Australia.'
    },
    'similar_birds': 'The Pied Butcherbird is larger and has a more extensive black-and-white pattern, with a black back and white underparts. The Grey Butcherbird has grey upperparts and a more subdued overall appearance. The Australian Magpie is much larger and has a longer body and tail, while the Grey Butcherbird has a more compact shape and a strongly hooked bill. The Grey Shrike-thrush is another grey woodland bird, but it has a straighter bill and lacks the butcherbird’s bold black-and-white facial pattern. The Grey Butcherbird’s hooked bill is a useful clue to its predatory feeding behaviour. Its song is often more melodious than its appearance suggests and can help identify it when hidden. Juveniles are browner and more mottled than adults. The Pied Butcherbird has a more extensive black cap and back, while the Grey Butcherbird shows more grey across the upperparts. Size, bill shape and the arrangement of grey, black and white markings are the best field marks.',
    'sources': [
        'https://en.wikipedia.org/wiki/Grey_butcherbird',
        'https://www.australian.museum/learn/animals/birds/'
    ]
},

{
    'name': 'Grey Francolin',
    'scientific': 'Ortygornis pondicerianus',
    'description': 'The Grey Francolin is a medium-sized ground-dwelling gamebird of the Indian subcontinent. Its plumage is grey-brown with fine black and buff barring, giving it excellent camouflage in dry grass and scrub. It has a rounded body, short tail and strong legs adapted for running. The bird feeds on seeds, grains, insects and other small invertebrates. It inhabits dry scrub, farmland, grassland and open woodland, and is frequently seen in pairs or small groups. When disturbed, it usually runs for cover rather than flying far. Its loud, repeated calls are especially noticeable during the breeding season.',
    'image': 'GreyFrancolin1.jpg',
    'quick_facts': {
        'family': 'Phasianidae',
        'size': 'About 30–34 cm',
        'weight': 'About 250–400 g',
        'wingspan': 'About 40–45 cm',
        'diet': 'Seeds, grains, insects and other small invertebrates.',
        'habitat': 'Dry scrub, farmland, grassland and open woodland.',
        'behaviour': 'Ground-dwelling; usually runs for cover when disturbed.',
        'activity': 'Diurnal',
        'nesting': 'A shallow scrape on the ground, concealed by vegetation.',
        'breeding_season': 'Varies geographically, often during the warmer months.',
        'clutch_size': 'Usually 4–8 eggs',
        'call': 'Loud, repeated, harsh and rhythmic calls.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent, especially dry and open country.'
    },
    'similar_birds': 'The Black Francolin is the closest comparison in much of the Indian subcontinent, but the male has a black face and throat with a conspicuous white cheek patch. The Grey Francolin is much more uniformly grey-brown and finely barred. Female Black Francolins can be more confusing, but they usually show a different head pattern and warmer brown tones. The Chukar Partridge has a bold black necklace and red bill and legs, features absent in the Grey Francolin. The Grey Francolin has a shorter-looking tail and a more finely patterned body. It is often found in dry scrub and agricultural land, while Chukars are more associated with rocky hillsides and upland country. Both sexes of Grey Francolin are similar, although males may be slightly larger. Juveniles are duller and more heavily patterned than adults. The head pattern, leg colour and presence or absence of a bold necklace are especially useful when distinguishing these ground birds.',
    'sources': [
        'https://en.wikipedia.org/wiki/Grey_francolin',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Grey Heron',
    'scientific': 'Ardea cinerea',
    'description': 'The Grey Heron is a large, long-legged wading bird with grey upperparts, a white head and neck, and a black stripe extending from above the eye to the rear of the head. Its long yellowish bill is used to seize fish, amphibians, reptiles and other prey. It inhabits wetlands, rivers, lakes, estuaries, coastal mudflats and even urban waterways. The bird usually hunts by standing motionless in shallow water or walking slowly along the water’s edge. When flying, it folds its neck into an S-shape and trails its long legs behind the body. It nests in colonies known as heronries, often in tall trees. Its harsh croaking call is especially noticeable when it takes flight.',
    'image': 'GreyHeron1.jpg',
    'quick_facts': {
        'family': 'Ardeidae',
        'size': 'About 84–102 cm',
        'weight': 'About 1–2 kg',
        'wingspan': 'About 155–195 cm',
        'diet': 'Fish, amphibians, reptiles, small mammals and large insects.',
        'habitat': 'Rivers, lakes, marshes, estuaries and coastal wetlands.',
        'behaviour': 'Stalks or waits motionless before striking at prey.',
        'activity': 'Mainly diurnal, but may feed at night.',
        'nesting': 'Large stick nest, usually in a tall tree or colony.',
        'breeding_season': 'Varies geographically, often spring.',
        'clutch_size': 'Usually 3–5 eggs',
        'call': 'Harsh, loud croaks and squawks.',
        'lifespan': 'Often several years; some birds live over 20 years.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Europe, Africa and much of temperate and tropical Asia.'
    },
    'similar_birds': 'The Purple Heron is slimmer and more secretive, with a darker reddish-brown neck and a more heavily streaked appearance. The Grey Heron has a paler grey body and a more prominent black head stripe. The Great Egret is entirely white and has a yellow bill outside the breeding season, making it very different in colour. The Great Blue Heron of North America is closely related and similar in general shape, but it has different head and neck markings. The Grey Heron’s long neck is folded into an S-shape during flight, a useful heron identification feature. Its large size and broad wings distinguish it from smaller pond herons. Juvenile Grey Herons lack the full adult head pattern and are generally duller. The Grey Heron often hunts alone in open shallow water, while some smaller herons prefer to remain close to vegetation. Body colour, head pattern, size and neck markings are the most reliable identification features.',
    'sources': [
        'https://en.wikipedia.org/wiki/Grey_heron',
        'https://www.rspb.org.uk/birds-and-wildlife/grey-heron'
    ]
},

{
    'name': 'Grey-breasted Prinia',
    'scientific': 'Prinia hodgsonii',
    'description': 'The Grey-breasted Prinia is a small, active warbler of scrub, grassland and open woodland in South Asia. Its upperparts are greyish-brown, while the breast and belly are pale grey or whitish. It has a slender bill, short rounded wings and a relatively long tail, which it often flicks while moving through vegetation. The species feeds mainly on insects and other tiny invertebrates. It usually stays low in bushes and grasses, moving quickly from stem to stem. Its song consists of repeated high-pitched notes, often delivered from a visible perch. The sexes look similar, although plumage may vary between populations and seasons.',
    'image': 'Grey-BreastedPrinia1.jpg',
    'quick_facts': {
        'family': 'Cisticolidae',
        'size': 'About 10–12 cm',
        'weight': 'About 6–10 g',
        'wingspan': 'Not consistently reported.',
        'diet': 'Small insects and other invertebrates.',
        'habitat': 'Scrub, grassland, open woodland and bushy clearings.',
        'behaviour': 'Active foliage gleaner; frequently flicks its tail.',
        'activity': 'Diurnal',
        'nesting': 'Small cup-shaped nest concealed in grass or a shrub.',
        'breeding_season': 'Varies geographically, often during the rainy season.',
        'clutch_size': 'Usually 2–4 eggs',
        'call': 'High-pitched repeated notes and a short rattling song.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and nearby parts of Asia.'
    },
    'similar_birds': 'The Ashy Prinia is a close comparison, but it usually has a greyer head and upperparts and may show a more obvious rufous tail. The Grey-breasted Prinia has a paler grey breast and a different combination of upperpart tones. The Plain Prinia is generally browner and often has a more noticeable pale eyebrow. The Common Tailorbird is also small and active, but it has a rusty crown and a longer tail that is often held upright. The Grey-breasted Prinia usually keeps to low scrub and grass, moving rapidly through vegetation. Its slender bill and fine body shape distinguish it from heavier-billed seed-eating birds. Both sexes are similar, so identification relies mainly on plumage, proportions and voice. Juveniles may be duller and less clearly marked than adults. Since several prinias are very similar, geographic range and careful comparison of the breast, tail and head pattern are particularly important.',
    'sources': [
        'https://en.wikipedia.org/wiki/Grey-breasted_prinia',
        'https://datazone.birdlife.org/'
    ]
},

{
    'name': 'Grey-headed Fish Eagle',
    'scientific': 'Ichthyophaga ichthyaetus',
    'description': 'The Grey-headed Fish Eagle is a large fish-eating raptor of South and Southeast Asia. Adults have a grey head and breast, dark brown upperparts, pale underparts and a broad, rounded tail with a dark terminal band. Its powerful bill and strong talons are adapted for catching slippery fish. It inhabits rivers, lakes, reservoirs, marshes and other freshwater wetlands, often near forested banks. The species hunts by watching the water from a perch or soaring above it before making a dive. It may also take reptiles and other small animals. It builds a large stick nest in a tall tree near water.',
    'image': 'Grey-HeadedFishEagle1.jpg',
    'quick_facts': {
        'family': 'Accipitridae',
        'size': 'About 61–75 cm',
        'weight': 'About 1.5–3 kg',
        'wingspan': 'About 155–180 cm',
        'diet': 'Mainly fish; also reptiles and other small animals.',
        'habitat': 'Rivers, lakes, reservoirs, marshes and wooded wetlands.',
        'behaviour': 'Perch-and-dive hunter; often soars above water.',
        'activity': 'Diurnal',
        'nesting': 'Large stick nest in a tall tree, usually near water.',
        'breeding_season': 'Varies geographically.',
        'clutch_size': 'Usually 1–2 eggs',
        'call': 'Loud, high-pitched whistles and repeated calls.',
        'lifespan': 'Not well established.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Indian subcontinent and Southeast Asia.'
    },
    'similar_birds': 'The Pallas’s Fish Eagle is much larger and has a more contrasting dark brown body and pale head and neck. The Grey-headed Fish Eagle has a grey head and breast, with a more uniformly brown upperbody. The White-bellied Sea Eagle is larger and has a conspicuous white head, breast and belly in adults. The Grey-headed Fish Eagle’s tail is rounded and dark-tipped, while the White-bellied Sea Eagle has a different pattern of white and grey. The Lesser Fish Eagle is smaller and has a different head and underpart pattern. Juvenile Grey-headed Fish Eagles are browner and more heavily streaked than adults, so age must be considered. All these eagles may hunt fish near water, making habitat and feeding behaviour insufficient for identification. The grey head, grey breast, dark upperparts and tail pattern are the best adult field marks. A careful look at size and proportions is also important when separating it from other fish eagles.',
    'sources': [
        'https://en.wikipedia.org/wiki/Grey-headed_fish_eagle',
        'https://datazone.birdlife.org/'
    ]
},
 {
    'name': 'Griffon Vulture',
    'scientific': 'Gyps fulvus',
    'description': 'The Griffon Vulture is a very large Old World vulture with broad wings, a short tail and a pale buff body. Its flight feathers are dark, creating a strong contrast with the paler wing coverts. The head and neck are covered in short whitish down, and a pale ruff surrounds the base of the neck. It feeds mainly on carrion and uses its excellent eyesight to locate carcasses, often soaring over open country and mountainous landscapes. Griffon Vultures are highly social and may gather in large groups at feeding sites and roosts. They nest on cliffs and rocky ledges, usually in colonies. Their broad wings allow them to soar efficiently on rising air currents for long periods.',
    'image': 'GriffonVulture1.jpg',
    'quick_facts': {
        'family': 'Accipitridae',
        'size': 'About 93–122 cm',
        'weight': 'About 6–11 kg',
        'wingspan': 'About 2.3–2.8 m',
        'diet': 'Carrion, especially the remains of large mammals.',
        'habitat': 'Mountains, cliffs, open countryside and semi-arid landscapes.',
        'behaviour': 'Highly social scavenger; often soars in groups.',
        'activity': 'Diurnal',
        'nesting': 'Nest on cliffs and rocky ledges, often in colonies.',
        'breeding_season': 'Winter and spring in many populations.',
        'clutch_size': 'Usually 1 egg',
        'call': 'Generally quiet away from feeding and nesting sites; gives hisses and grunts.',
        'lifespan': 'Can live for several decades.',
        'conservation_status': '🟢 Least Concern (LC)',
        'where_to_find': 'Southern Europe, North Africa and parts of western and central Asia.'
    },
    'similar_birds': 'The Himalayan Griffon is larger and has a more extensive pale appearance, with a different head and neck pattern. The Eurasian Griffon is generally smaller and has a more buff-coloured body. The Cinereous Vulture is darker, bulkier and has a heavier bill and a more fully feathered-looking head. The Egyptian Vulture is much smaller, with a yellow face and a more contrasting black-and-white wing pattern in adults. The Griffon Vulture has a pale buff body and dark flight feathers, producing a distinctive two-toned appearance when soaring. Its broad wings are held in a shallow V, and the tail is relatively short. Juveniles may be darker and have a different neck ruff from adults. The species often gathers in large groups at carcasses, while some other vultures may feed alone or arrive later. Size, body colour, head pattern and wing shape are the most useful features when identifying large soaring vultures.',
    'sources': [
        'https://en.wikipedia.org/wiki/Griffon_vulture',
        'https://datazone.birdlife.org/'
    ]
  },
 {
    'name': 'Himalayan Monal',
    'scientific': 'Lophophorus impejanus',
    'description': 'The Himalayan Monal is a large, brilliantly coloured pheasant of the Himalayan mountains. The adult male is particularly striking, with an iridescent green head and crest, metallic blue and purple feathers across the wings and neck, coppery plumage on the back, and a distinctive white patch on the lower back that is especially visible in flight. Its long tail is predominantly cinnamon-brown, becoming darker towards the tips. Females are considerably less colourful, with dark brown plumage, pale streaking and a conspicuous white throat. Both sexes have strong legs and a stout bill, which they use to dig through soil and leaf litter in search of food. The species inhabits high-altitude temperate forests, particularly areas containing oak, conifers, rhododendron and dense undergrowth. It generally occupies steep mountain slopes and forest edges, moving to lower elevations during winter when snow covers its usual feeding grounds.',
    'image': 'HimalayanMonal1.jpg',
    'quick_facts': {
        'family': 'Phasianidae',
        'size': 'Male: 70–72 cm; female: approximately 64 cm.',
        'weight': 'Male: 1,980–2,380 g; female: 1,800–2,150 g.',
        'wingspan': 'Published single-wing length: 28.9–32 cm in males and 25.9–28.7 cm in females. These are wing measurements, not full wingspans.',
        'diet': 'Roots, tubers, bulbs, seeds, berries, leaves, insects and other small invertebrates.',
        'habitat': 'High-altitude temperate forests, coniferous woodland, rhododendron thickets, alpine scrub and open mountain slopes.',
        'behaviour': 'Usually forages on the ground, digging through soil and snow with its bill. It may occur in pairs or small groups outside the breeding season. Males perform conspicuous courtship displays.',
        'activity': 'Diurnal.',
        'nesting': 'The female makes a shallow scrape on the ground, usually concealed beneath vegetation or among rocks.',
        'breeding_season': 'Generally April–August, varying with elevation and local conditions.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A variety of loud, ringing whistles and harsh calls, particularly during the breeding season.',
        'lifespan': 'No dependable wild-lifespan figure established in the cited references.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'The Himalayas, from Afghanistan and Pakistan through northern India, Nepal and Bhutan to adjoining parts of China. In India, it occurs in Himalayan mountain forests, including Uttarakhand and Himachal Pradesh.'
    },
    'similar_birds': 'The Himalayan Monal is unlikely to be confused with most ordinary pheasants when an adult male is seen clearly, but several related species deserve attention. The male Sclater’s Monal has a more extensive white area across the lower back and rump, as well as a different tail pattern. The female Sclater’s Monal is generally more uniformly coloured beneath and lacks the strongly contrasting markings typical of a female Himalayan Monal. The Chinese Monal is larger and has a different pattern of white on the lower back and rump. The male Satyr Tragopan is red rather than iridescent green and has conspicuous white spotting across its body. The female Satyr Tragopan is brown, but its overall shape and pattern differ from those of a female Himalayan Monal. The Koklass Pheasant is smaller and lacks the Himalayan Monal’s elaborate crest and metallic male plumage. The male Kalij Pheasant is predominantly dark and lacks the Monal’s distinctive coppery tail and white lower-back patch. In flight, the male Himalayan Monal’s white rump and cinnamon-coloured tail are particularly useful identification features.',
    'sources': [
        'https://wii.gov.in/images/images/documents/rr_2016_studbook_himalayan_monal.pdf',
        'https://www.greathimalayannationalpark.org/wp-content/uploads/2023/03/THE-HIMALAYAN-MONAL-Survey-2022-23.pdf',
        'https://watchbirds.org/en/species/himalayan-monal',
        'https://www.birdlifenepal.org/birds/view/14'
    ]
},

{
    'name': 'House Crow',
    'scientific': 'Corvus splendens',
    'description': 'The House Crow is a familiar and highly adaptable member of the crow family, commonly encountered in towns, cities, villages and agricultural landscapes across the Indian subcontinent. It is a relatively slender crow, with a black face, forehead, throat, wings and tail contrasting with its grey nape, neck and upper breast. The remaining body plumage is dark grey to blackish, often showing a metallic sheen in good light. Its bill, legs and feet are black, and its eyes are dark brown. Males and females are extremely similar in appearance, although males are generally slightly larger. House Crows are opportunistic feeders and make use of an exceptionally broad range of food sources, including insects, fruit, scraps, carrion and small animals. They are intelligent, social birds, frequently gathering around food sources and communal roosts. Their close association with human settlements has allowed them to thrive in environments where many other birds struggle.',
    'image': 'HouseCrow1.jpg',
    'quick_facts': {
        'family': 'Corvidae',
        'size': '40–44 cm.',
        'weight': '245–415 g; a published mean from a separate measurement dataset is approximately 293 g.',
        'wingspan': '67–90 cm.',
        'diet': 'Omnivorous: insects, fruit, seeds, food scraps, carrion, eggs and small animals.',
        'habitat': 'Cities, towns, villages, agricultural land, coastal settlements, rubbish dumps and other human-modified environments.',
        'behaviour': 'Highly social and intelligent. Often feeds in groups, investigates unfamiliar objects and gathers at communal roosts. It is an opportunistic scavenger and predator.',
        'activity': 'Diurnal.',
        'nesting': 'Builds a bulky nest of sticks, usually in a tree. Both members of a pair participate in breeding activities.',
        'breeding_season': 'Varies geographically; in much of India, breeding is concentrated around the warmer months and monsoon period.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A familiar harsh, nasal caw, often repeated in rapid series. Softer conversational calls are also used.',
        'lifespan': 'Wild longevity varies; a single dependable species-wide figure is not established by the cited measurement sources.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Throughout much of the Indian subcontinent, particularly around settlements, markets, roadsides, beaches, farms and rubbish-disposal areas.'
    },
    'similar_birds': 'The House Crow can be distinguished from the Large-billed Crow by its smaller size, more slender build and prominent grey collar. The Large-billed Crow is much heavier-looking and has a substantially larger bill. The Jungle Crow is generally larger and almost entirely black, without the House Crow’s contrasting grey neck and breast. The Indian Jungle Crow forms are especially important comparisons in areas where both species occur. The Rook is another dark corvid, but it has a different facial appearance and is not a typical bird of Indian towns. The Common Raven is considerably larger, heavier and more powerful in appearance. The Western Jackdaw is much smaller and has a grey nape and pale eyes. The Black-headed Ibis may look dark at a distance, but its long legs, long bill and different flight silhouette immediately separate it from a crow. The House Crow’s grey neck and relatively slim profile remain its most useful field marks.',
    'sources': [
        'https://www.mdahlem.net/omnbirds/23/houscrow.php',
        'https://watchbirds.org/en/species/house-crow',
        'https://www.daf.qld.gov.au/__data/assets/pdf_file/0007/74986/IPA-Indian-House-Crow-Risk-Assessment.pdf',
        'https://pir.sa.gov.au/animal-management/introduced-and-pest-animals/find-a-pest-animal/house-crow'
    ]
},

{
    'name': 'House Sparrow',
    'scientific': 'Passer domesticus',
    'description': 'The House Sparrow is a small, compact and familiar bird that has lived alongside human settlements for thousands of years. Adult males have a grey crown, chestnut-brown nape, black bib, pale cheeks and a brown back patterned with dark streaks. Females are much plainer, with buff-brown upperparts, a pale eyebrow and lightly streaked underparts. Juveniles resemble females, although their plumage is generally more subdued. The species has a short, strong bill adapted for cracking seeds, although insects become particularly important when adults are feeding young. House Sparrows are highly social and often gather in noisy flocks around buildings, gardens, markets and food sources. They commonly nest in cavities in buildings, roof spaces, holes in trees and other sheltered places. Their association with people has helped them colonise a vast range, although populations have declined in some heavily urbanised regions.',
    'image': 'HouseSparrow1.jpg',
    'quick_facts': {
        'family': 'Passeridae',
        'size': 'Approximately 14–15 cm; some regional references give a broader range of 14–17 cm.',
        'weight': 'Approximately 24–38 g; the British Trust for Ornithology reports an adult mean of 27.3 g from a large live-bird sample.',
        'wingspan': 'Approximately 19–25.5 cm.',
        'diet': 'Seeds, grains, scraps, berries and insects. Nestlings are fed substantial quantities of insects.',
        'habitat': 'Human settlements, gardens, farms, parks, agricultural fields and open areas near buildings.',
        'behaviour': 'Social and usually seen in pairs or flocks. Frequently dust-bathes, forages on the ground and nests close to human habitation.',
        'activity': 'Diurnal.',
        'nesting': 'Nests in cavities, roof spaces, building crevices, holes in trees and occasionally in dense vegetation. The nest is a loosely constructed mass of grass, feathers and other soft material.',
        'breeding_season': 'Can breed through much of the year in suitable climates; timing depends on rainfall, food availability and local conditions.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A familiar series of chirps and cheeps, often delivered rapidly by groups of birds.',
        'lifespan': 'Typical life expectancy after reaching breeding age is approximately 3 years according to the BTO; individual birds can live considerably longer.',
        'conservation_status': 'Least Concern globally (IUCN).',
        'where_to_find': 'Across much of the Indian subcontinent, especially in villages, towns, farms, gardens, markets and around buildings.'
    },
    'similar_birds': 'The House Sparrow is often confused with other small brown sparrows, but its combination of size, bill shape and plumage is useful. The Eurasian Tree Sparrow has a chestnut crown and a distinct black cheek spot, whereas the male House Sparrow has a grey crown and plain white cheeks. The female Eurasian Tree Sparrow also has a more clearly marked cheek spot than the female House Sparrow. The Spanish Sparrow is generally larger and has heavier streaking on the flanks; males also show more extensive black on the breast. The Sind Sparrow is geographically restricted and has a different pattern of head and breast markings. The Russet Sparrow has a warmer, more rufous appearance and is associated with different habitats, especially in the Himalayas. The Chestnut-shouldered Petronia is larger and has a yellow patch on the throat, which can be difficult to see in poor light. The Baya Weaver has a more pointed bill and a different body shape, while breeding males develop a conspicuous yellow crown. The male House Sparrow’s grey crown and black bib, together with the female’s plain, unstreaked face, are particularly useful identification features.',
    'sources': [
        'https://www.bto.org/learn/about-birds/birdfacts/house-sparrow',
        'https://www.nhm.ac.uk/discover/house-sparrow-passer-domesticus.html',
        'https://www.allaboutbirds.org/guide/House_sparrow/id/'
    ]
},

{
    'name': 'Indian Bush Lark',
    'scientific': 'Plocealauda erythroptera',
    'description': 'The Indian Bush Lark is a small, ground-dwelling lark of dry and semi-arid parts of the Indian subcontinent. Its upperparts are sandy brown or fulvous, with darker streaking that provides excellent camouflage among dry grass, bare soil and low scrub. The underparts are paler, with dark streaks across the breast, while the wings show conspicuous rufous or chestnut tones, especially when the bird takes flight. Its relatively short tail and compact shape give it a typical bush-lark appearance. The sexes are broadly similar in plumage. It is generally encountered in open scrubland, dry grassland, fallow fields and lightly cultivated country rather than dense forest. It feeds mainly on seeds and small invertebrates, walking or running along the ground while searching for food. Its subdued colours make it easy to overlook when it remains motionless among vegetation.',
    'image': 'IndianBushLark1.jpg',
    'quick_facts': {
        'family': 'Alaudidae',
        'size': 'Approximately 14 cm.',
        'weight': 'Mean body mass approximately 21.3 g in the published AVONET sample.',
        'wingspan': 'Published single-wing length: 69–78 mm, with a sample mean of 75 mm. This is not a full wingspan.',
        'diet': 'Seeds, grass seeds, insects and other small invertebrates.',
        'habitat': 'Dry scrubland, open grassland, fallow fields, semi-arid country and areas with scattered low bushes.',
        'behaviour': 'Primarily terrestrial. Walks and runs across open ground while feeding, and often relies on camouflage to avoid detection. Males may sing from exposed perches or during display flights.',
        'activity': 'Diurnal.',
        'nesting': 'Nests on the ground, usually concealed among grass or low vegetation.',
        'breeding_season': 'Generally associated with the monsoon and post-monsoon period, with local variation.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A series of short, high-pitched chirps and trills; song may be delivered from a perch or during flight.',
        'lifespan': 'No dependable species-specific wild-lifespan figure established in the cited references.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'India and southeastern Pakistan, especially in dry open country, scrubland and semi-arid agricultural landscapes.'
    },
    'similar_birds': 'The Indian Bush Lark can be confused with several other small larks, particularly where dry grassland and scrub habitats overlap. The Jerdon’s Bush Lark is a close relative and is generally more associated with open grassland; its wing and plumage details should be checked carefully. The Bengal Bush Lark is another close relative, but has a different distribution and differs in details of its plumage and proportions. The Rufous-tailed Lark has a more conspicuously rufous tail and a different overall appearance. The Ashy-crowned Sparrow-Lark is more compact and has a distinctive head pattern, particularly in the male. The Singing Bush Lark is generally more heavily marked and has a different combination of facial and underpart markings. The Greater Short-toed Lark has a shorter, thicker bill and a more rounded head, while its plumage pattern is different from that of the Indian Bush Lark. The Indian Bush Lark’s chestnut wing panels, streaked breast and dry scrubland habitat are useful clues, but a careful comparison of the whole bird is needed.',
    'sources': [
        'https://watchbirds.org/en/species/indian-bush-lark',
        'https://avibase.bsc-eoc.org/species.jsp?avibaseid=F1D6B880529C86F4',
        'https://pahar.in/pahar/Books%20and%20Articles/Indian%20Subcontinent/1987%20Handbook%20of%20Birds%20of%20India%20and%20Pakistan%20Vol%205%20by%20Ali%20and%20Ripley%20s.pdf'
    ]
},

{
    'name': 'Indian Cormorant',
    'scientific': 'Phalacrocorax fuscicollis',
    'description': 'The Indian Cormorant, also known as the Indian Shag, is a medium-sized waterbird found mainly on inland lakes, reservoirs, rivers and other wetlands across the Indian subcontinent. It has a long, slender neck, a relatively small head and a narrow bill with a sharply hooked tip. Adults are predominantly dark, with brownish-black plumage and a glossy appearance in good light. The breeding bird develops more distinctive facial markings, including a bright blue eye and areas of pale skin around the face. Its forehead slopes gently into the bill, helping distinguish it from some other cormorants. It is an accomplished underwater swimmer and catches fish by diving from the water surface. Indian Cormorants are often seen in groups, sometimes resting together on exposed branches, rocks or fishing structures with their wings spread to dry.',
    'image': 'IndianCormorant1.jpg',
    'quick_facts': {
        'family': 'Phalacrocoracidae',
        'size': 'Approximately 63 cm.',
        'weight': '600–790 g; a published AVONET mean is approximately 706 g.',
        'wingspan': 'Published single-wing length: 250–274 mm, with a sample mean of 263.2 mm. This is not a full wingspan.',
        'diet': 'Primarily fish; occasionally other small aquatic animals.',
        'habitat': 'Freshwater lakes, reservoirs, rivers, marshes, estuaries and other wetlands.',
        'behaviour': 'An excellent underwater diver that pursues fish beneath the surface. Often fishes in groups and rests communally on exposed perches.',
        'activity': 'Diurnal.',
        'nesting': 'Colonial nester. Builds a platform-like nest of sticks in trees, often alongside other waterbirds.',
        'breeding_season': 'Varies geographically; in parts of India, nesting occurs during and after the monsoon.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'Generally quiet away from colonies; gives low croaks and guttural calls around nesting sites.',
        'lifespan': 'No dependable species-wide wild-lifespan estimate established in the cited references.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Throughout much of the Indian subcontinent, particularly on inland waters and wetlands. It is also found in Sri Lanka and parts of Southeast Asia.'
    },
    'similar_birds': 'The Indian Cormorant is often confused with the Little Cormorant and Great Cormorant, both of which occur in India. The Little Cormorant is noticeably smaller and has a shorter, more compact bill and a different head profile. The Indian Cormorant has a more slender neck and a longer, narrower bill, with a distinctly sloping forehead. The Great Cormorant is much larger and heavier, with a thicker neck and a more substantial bill. The Great Cormorant also develops prominent white patches on the thighs and head during the breeding season. The Pygmy Cormorant is much smaller and has a different overall shape and distribution. The Oriental Darter has an exceptionally long, snake-like neck and a very narrow, pointed bill without the same hooked tip. The Indian Cormorant’s small head, sloping forehead, long narrow bill and blue eye in breeding plumage are useful identification marks.',
    'sources': [
        'https://www.oiseaux.net/en/oiseaux/indian.cormorant.html',
        'https://watchbirds.org/en/species/indian-cormorant',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf'
    ]
},

{
    'name': 'Indian Courser',
    'scientific': 'Cursorius coromandelicus',
    'description': 'The Indian Courser is a distinctive ground-dwelling bird of dry open country, belonging to the family Glareolidae. It has long legs, a relatively short bill and a streamlined body suited to running across open ground. The upperparts are sandy brown, providing excellent camouflage against dry soil and sparse vegetation. Its head is particularly distinctive, with a rufous or chestnut crown, a dark eye-stripe and a conspicuous pale eyebrow that extends towards the back of the head. The underparts are largely pale, contrasting with the warmer colours of the upper body. Rather than wading in water like many other shorebirds, it spends much of its time walking and running through dry grassland, scrub and semi-desert habitats. It feeds mainly on insects and other small invertebrates, which it catches while moving across the ground.',
    'image': 'IndianCourser1.jpg',
    'quick_facts': {
        'family': 'Glareolidae',
        'size': 'Approximately 20–24 cm; a commonly reported reference measurement is about 22 cm.',
        'weight': 'Approximately 75–115 g in published species summaries.',
        'wingspan': 'Approximately 50–60 cm in published species summaries. The measured single-wing chord in the AVONET sample is 136–156 mm.',
        'diet': 'Insects and other terrestrial invertebrates, including beetles, ants, termites and grasshoppers.',
        'habitat': 'Dry grassland, scrub, open plains, semi-arid country, stony ground and sparsely vegetated fields.',
        'behaviour': 'Usually walks or runs rapidly across the ground while searching for prey. Often remains still when disturbed, relying on its sandy plumage for camouflage.',
        'activity': 'Diurnal.',
        'nesting': 'Nests on the ground, laying eggs in a shallow scrape among stones or sparse vegetation.',
        'breeding_season': 'Generally during the warmer months and around the monsoon period, varying by region.',
        'clutch_size': 'Usually 2 eggs.',
        'call': 'Gives short, sharp whistles and piping calls, particularly when alarmed or in flight.',
        'lifespan': 'No dependable species-specific wild-lifespan figure established in the cited references.',
        'conservation_status': 'Near Threatened (IUCN).',
        'where_to_find': 'Across parts of India and the Indian subcontinent, particularly in dry open plains, scrubland and semi-arid regions.'
    },
    'similar_birds': 'The Indian Courser may be confused with other coursers and some small ground-dwelling shorebirds. The Cream-coloured Courser is generally paler and more uniform in colour, with a different head pattern and a much more extensive distribution outside the Indian subcontinent. The Indian Courser has a stronger chestnut crown and more conspicuous facial markings. The Jerdon’s Courser is extremely different in appearance and is a much rarer bird, with a distinctive pattern of dark and pale markings and a very restricted range. The Small Pratincole has longer, more pointed wings and spends much more time in flight, often near water. The Oriental Pratincole also has a more aerial feeding style and a different wing shape. The Indian Thick-knee is much stockier, has larger eyes and a heavier bill, and is more often associated with rocky or open ground. The Great Thick-knee is considerably larger and has a much more robust appearance. The Indian Courser’s chestnut crown, pale eyebrow, black eye-stripe and quick running gait are its most useful field marks.',
    'sources': [
        'https://watchbirds.org/en/species/indian-courser',
        'https://biospedia.com/species/indian-courser',
        'https://itis.gov/servlet/SingleRpt/SingleRpt?print_version=PRT&search_topic=TSN&search_value=176764&source=to_print'
    ]
},

{
    'name': 'Indian Golden Oriole',
    'scientific': 'Oriolus kundoo',
    'description': 'The Indian Golden Oriole is a brightly coloured woodland bird whose golden-yellow plumage makes the adult male particularly conspicuous. The male has vivid yellow body plumage, black wings and a black central tail, together with a black stripe extending from the bill through the eye and towards the ear-coverts. The female is duller and greener, with yellow-green upperparts and pale underparts marked by fine brown streaking. Young birds resemble females and are generally more heavily streaked below. The bill is reddish and the eyes are reddish, although these details can be difficult to appreciate at a distance. The species feeds in trees, taking insects, caterpillars, fruit and occasionally nectar. It is often heard before it is seen, as its clear, melodious whistles carry through woodland and gardens. It occurs in open forests, groves, orchards, plantations and well-wooded gardens, and some populations move seasonally.',
    'image': 'IndianGoldenOriole1.jpg',
    'quick_facts': {
        'family': 'Oriolidae',
        'size': 'Approximately 25 cm.',
        'weight': 'Mean body mass approximately 65.6 g in the published AVONET sample.',
        'wingspan': 'Published single-wing length: 131.8–144.6 mm, with a sample mean of 138.9 mm. This is not a full wingspan.',
        'diet': 'Insects, caterpillars, fruit, berries and nectar.',
        'habitat': 'Open deciduous woodland, semi-evergreen forest, groves, orchards, plantations, mangroves and tree-rich gardens.',
        'behaviour': 'Usually arboreal, moving through the canopy in pairs or singly. Often remains concealed among foliage and visits fruiting trees.',
        'activity': 'Diurnal.',
        'nesting': 'Builds a suspended, cup-shaped nest attached to a fork of a tree branch, using plant fibres and other fine materials.',
        'breeding_season': 'Generally spring and summer, with local variation across its range.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A clear, melodious series of fluting whistles, often described as liquid or flute-like.',
        'lifespan': 'No dependable species-specific wild-lifespan figure established in the cited references.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'The Indian subcontinent and adjoining regions. In India, look in open woodland, groves, orchards, parks and large gardens.'
    },
    'similar_birds': 'The Indian Golden Oriole is most likely to be confused with the Eurasian Golden Oriole, Black-hooded Oriole and Black-naped Oriole. The Eurasian Golden Oriole is extremely similar, but the Indian species has a longer black eye-stripe extending farther behind the eye and differences in wing and bill proportions. The Black-hooded Oriole has a much more extensive black head and throat, making it easy to separate from the mostly yellow-headed Indian Golden Oriole. The Black-naped Oriole has a broad black nape marking that extends across the back of the head and neck. The Maroon Oriole is unmistakable when seen well because its body is deep maroon rather than golden yellow. The Slender-billed Oriole has a different bill shape and a more restricted distribution. Female and immature orioles are more difficult to identify because several species have greenish upperparts and streaked underparts. In such cases, the pattern of the head, the shape of the bill and the distribution of yellow and black on the wings and tail should all be considered.',
    'sources': [
        'https://watchbirds.org/en/species/indian-golden-oriole',
        'https://pahar.in/pahar/Books%20and%20Articles/Indian%20Subcontinent/2012%20Birds%20of%20the%20Indian%20Subcontinent--Field%20Guide%20by%20Manakadan%20s.pdf',
        'https://wwfin.awsassets.panda.org/downloads/report_of_birds_of_kerala_raj_bhavan.pdf',
        'https://api.pageplace.de/preview/DT0400.9781408132982_A23937474/preview-9781408132982_A23937474.pdf'
    ]
},

{
    'name': 'Indian Grey Hornbill',
    'scientific': 'Ocyceros birostris',
    'description': 'The Indian Grey Hornbill is a medium-sized hornbill widely distributed across much of the Indian subcontinent. Its plumage is predominantly grey, with a paler head and underparts, a long graduated tail and a conspicuous casque on the upper bill. The bill is usually dark, and the casque is relatively narrow and pointed at the front. Adult males generally have a larger casque than females, while females have a smaller casque and different bare skin around the eye. The tail is especially useful in flight, showing a dark central area and pale terminal markings. Indian Grey Hornbills are primarily arboreal and feed heavily on fruit, although they also take insects and other small animals. They are frequently seen in pairs or small groups moving between fruiting trees, and their loud cackling calls can carry considerable distances. The species is well adapted to wooded cities, gardens and open forest landscapes.',
    'image': 'IndianGreyHornbill1.jpg',
    'quick_facts': {
        'family': 'Bucerotidae',
        'size': 'Approximately 50–61 cm.',
        'weight': 'Adult male approximately 375 g; body mass varies between individuals and sexes.',
        'wingspan': 'Published single-wing length: approximately 193–266 mm in the AVONET sample, with a mean of 212.3 mm. This is not a full wingspan.',
        'diet': 'Mainly fruit, including figs and other forest fruits; also insects and small animals.',
        'habitat': 'Open woodland, deciduous forest, wooded farmland, plantations, gardens and tree-rich urban areas.',
        'behaviour': 'Arboreal and usually seen in pairs or small groups. Frequently visits fruiting trees and may travel between feeding sites with direct, undulating flight.',
        'activity': 'Diurnal.',
        'nesting': 'Nests in tree cavities. The female seals herself inside the cavity during incubation and chick-rearing, leaving a narrow opening through which the male supplies food.',
        'breeding_season': 'Generally February–June, with local variation.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'Loud cackling, squealing and piping calls, often repeated in rapid sequences.',
        'lifespan': 'No dependable species-specific wild-lifespan figure established in the cited references.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Across much of India, except parts of the far northeast. Commonly encountered in open woodland, wooded suburbs, parks and gardens.'
    },
    'similar_birds': 'The Indian Grey Hornbill is often compared with the Malabar Grey Hornbill, which occurs in the Western Ghats. The Malabar Grey Hornbill has a yellowish or orange bill without the prominent dark casque of the Indian Grey Hornbill, and its plumage is generally darker. The Indian Grey Hornbill has a longer, more graduated tail and a distinctive dark bill. The Sri Lanka Grey Hornbill is restricted to Sri Lanka and has a different head and bill pattern. The Malabar Pied Hornbill is much larger and has strongly contrasting black-and-white plumage, together with a much larger casque. The Great Hornbill is enormous by comparison and has a massive yellow bill and prominent casque. The Oriental Pied Hornbill has a more contrasting black-and-white body and a different bill pattern. Juvenile Indian Grey Hornbills lack the prominent casque and can be confused with other grey hornbills, so bill colour and geographic location become especially important. The dark bill, narrow casque, grey plumage and long graduated tail are the most useful marks of an adult Indian Grey Hornbill.',
    'sources': [
        'https://iucnhornbills.org/indian-grey-hornbill-2/',
        'https://watchbirds.org/en/species/indian-grey-hornbill',
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf'
    ]
},

{
    'name': 'Indian Openbill',
    'scientific': 'Anastomus oscitans',
    'description': 'The Indian Openbill, also known as the Asian Openbill, is a medium-sized stork easily recognised by the distinctive gap between the upper and lower mandibles of its bill in adult birds. Its plumage is mainly white or pale grey, with contrasting black flight feathers and a dark forked tail. During the breeding season, the white plumage may take on a slightly greyish or pinkish appearance, while the legs and facial skin can become more brightly coloured. The bill is large and pale, with a characteristic gap between the mandibles that becomes particularly noticeable in mature birds. This unusual bill structure is closely associated with its specialised feeding habits, especially its ability to handle freshwater snails. The species is strongly associated with wetlands, flooded fields, marshes, lakes and shallow water. It often feeds in groups and may gather in large numbers where food is abundant. Outside the breeding season, it can also be seen flying in flocks between feeding and roosting sites.',
    'image': 'IndianOpenbill1.jpg',
    'quick_facts': {
        'family': 'Ciconiidae',
        'size': 'Approximately 81 cm.',
        'weight': 'Mean body mass approximately 1,590 g in the published AVONET sample.',
        'wingspan': '147–149 cm.',
        'diet': 'Primarily freshwater snails; also aquatic invertebrates, frogs, small fish and other small aquatic animals.',
        'habitat': 'Freshwater wetlands, marshes, flooded fields, rice paddies, shallow lakes, ponds and river margins.',
        'behaviour': 'Wades through shallow water while searching for food. Often feeds in flocks and gathers in large breeding colonies.',
        'activity': 'Diurnal.',
        'nesting': 'Colonial nester. Builds a platform of sticks in trees, often in mixed colonies with other waterbirds.',
        'breeding_season': 'Often associated with the monsoon period, although timing varies with rainfall and local water conditions.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'Generally quiet away from colonies; gives low croaks and bill-clattering sounds around nesting sites.',
        'lifespan': 'No dependable species-specific wild-lifespan figure established in the cited references.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'India, Sri Lanka and parts of mainland Southeast Asia. In India, look around wetlands, rice fields, marshes and shallow lakes.'
    },
    'similar_birds': 'The Indian Openbill can be confused with other white and grey storks, particularly when seen at a distance. The Painted Stork is larger and has a much more colourful bill, a yellowish face and distinctive pink tertial feathers. The Asian Woolly-necked Stork has a dark head and neck with a contrasting white woolly collar, and lacks the openbill’s characteristic gap between the mandibles. The Black-necked Stork is substantially larger, with a dark neck and contrasting black-and-white wings. The White Stork is larger and has a red bill and legs, while its bill does not have the open gap. The Lesser Adjutant is much bulkier, with a largely bare head and a heavier bill. The Great Egret is a heron rather than a stork, with a long slender neck and a sharply pointed bill. The Indian Openbill’s pale body, black flight feathers and distinctive bill gap are the most reliable field marks. Young birds may show a less obvious bill gap, so their overall shape and plumage should also be considered.',
    'sources': [
        'https://animaldiversity.org/accounts/Anastomus_oscitans/',
        'https://watchbirds.org/en/species/asian-openbill',
        'https://www.birdlife.org/'
    ]
},

{
    'name': 'Indian Paradise Flycatcher',
    'scientific': 'Terpsiphone paradisi',
    'description': 'The Indian Paradise Flycatcher is an elegant forest bird best known for the extraordinary elongated tail streamers of adult males. It occurs in both rufous and white plumage forms. Rufous birds have warm chestnut upperparts and tails, contrasting with pale underparts, while white birds are largely white with dark markings on the wings and tail. Adult males may develop extremely long central tail feathers that trail behind them in flight. Females have shorter tails and are generally rufous, with greyish or brownish upperparts and pale underparts. The species has a glossy dark crown, a prominent crest and a distinctive blue eye-ring. It feeds mainly on flying insects, which it catches by making short aerial sallies from shaded perches. Indian Paradise Flycatchers inhabit forests, wooded gardens, groves and riverine vegetation, often remaining in the shaded middle and lower levels of trees.',
    'image': 'IndianParadiseFlycatcher1.jpg',
    'quick_facts': {
        'family': 'Monarchidae',
        'size': 'Body length approximately 19–22 cm, excluding the greatly elongated tail streamers of adult males.',
        'weight': 'Approximately 18.5–21.8 g; published mean body mass approximately 19.2 g.',
        'wingspan': 'Published single-wing length approximately 95 mm. This is not a full wingspan.',
        'diet': 'Mainly flying insects, including flies, moths, butterflies, beetles and other small invertebrates.',
        'habitat': 'Deciduous and evergreen forests, bamboo woodland, wooded gardens, groves and vegetation near streams.',
        'behaviour': 'Frequently catches insects in short aerial sallies from a perch. Often moves through shaded foliage and may join mixed-species feeding flocks.',
        'activity': 'Diurnal.',
        'nesting': 'Builds a neat cup-shaped nest, often on a slender branch. Both sexes participate in nest construction and parental care.',
        'breeding_season': 'Generally March–July in much of its northern breeding range, with regional variation.',
        'clutch_size': 'Usually 3–4 eggs.',
        'call': 'Sharp, high-pitched whistles and short chattering or metallic notes.',
        'lifespan': 'No dependable species-specific wild-lifespan figure established in the cited references.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Across the Indian subcontinent and parts of Asia. In India, look in wooded areas, forest edges, groves, shaded gardens and vegetation along streams.'
    },
    'similar_birds': 'The Indian Paradise Flycatcher is distinctive, but its rufous plumage can be confused with other small woodland birds. The Asian Brown Flycatcher is much smaller-looking, has a short ordinary tail and lacks the paradise flycatcher’s crest and elongated streamers. The Black-naped Monarch has a different head pattern and lacks the extremely long tail of an adult male. The White-throated Fantail has a fan-shaped tail with white markings and a different flight style. The Indian Robin has a much shorter tail and a more compact body, with no long central streamers. The Verditer Flycatcher is unmistakably turquoise-blue and lacks the rufous or white plumage of the paradise flycatcher. The Rufous Treepie is considerably larger, with a longer bill and a different body shape. The Asian Paradise Flycatcher’s blue eye-ring, glossy crest, rufous or white body and, in adult males, long central tail feathers make it distinctive. When identifying females and young males, the shorter tail and rufous plumage should be considered alongside the head pattern and eye-ring.',
    'sources': [
        'https://animaldiversity.org/accounts/Terpsiphone_paradisi/',
        'https://watchbirds.org/en/species/indian-paradise-flycatcher',
        'https://neeriathome.neeri.res.in/biodiversity/Catcher.php',
        'https://featherbase.info/en/species/terpsiphone/paradisi'
    ]
},
{
    'name': 'Indian Peafowl',
    'scientific': 'Pavo cristatus',
    'description': 'The Indian Peafowl is a large pheasant native to the Indian subcontinent and is famous for the spectacular appearance of the adult male. The peacock has a glossy metallic-blue head, neck and breast, a small upright crest, and an extraordinarily long train of elongated upper-tail coverts decorated with iridescent eyespots. The train is not the bird’s actual tail, although it is often mistakenly called one. The peahen is smaller and much less conspicuous, with brown and grey plumage, a greenish neck and a shorter tail. Both sexes have a fan-shaped crest and strong legs adapted for walking and running. Indian Peafowl inhabit open forests, scrub, cultivated landscapes and the edges of villages, generally remaining near reliable sources of water. They feed on seeds, fruits, insects and other small animals, and usually roost in trees at night.',
    'image': 'IndianPeafowl1.jpg',
    'quick_facts': {
        'family': 'Phasianidae',
        'size': 'Male: approximately 180–225 cm including the train; female: approximately 90–110 cm.',
        'weight': 'Male: 4–6 kg; female: 2.75–4 kg.',
        'wingspan': 'Male: approximately 130–160 cm; female: approximately 80–130 cm.',
        'diet': 'Omnivorous; seeds, grains, fruits, flowers, insects, reptiles and other small animals.',
        'habitat': 'Open and deciduous forests, scrubland, agricultural land, village edges and wooded grassland.',
        'behaviour': 'Mostly terrestrial; forages on the ground, often in small groups, and flies to trees to roost.',
        'activity': 'Diurnal, with much feeding activity during the cooler morning and evening hours.',
        'nesting': 'A shallow scrape concealed among vegetation on the ground.',
        'breeding_season': 'Generally spring and summer, with timing varying geographically and with rainfall.',
        'clutch_size': 'Usually 3–8 eggs.',
        'call': 'A loud, far-carrying, nasal call, often rendered as “may-awe” or “may-yow”.',
        'lifespan': 'Approximately 15–20 years is reported in managed populations; wild longevity varies.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Throughout much of India, particularly in forest edges, scrub, farmland and rural landscapes.'
    },
    'similar_birds': 'The Green Peafowl is the closest familiar relative, but it has a greener overall appearance and a different facial pattern. The Congo Peafowl is much smaller and has a markedly different body shape and plumage. A male Indian Peafowl is unmistakable when its train is fully developed, but a young male may initially resemble a female. A female Indian Peafowl can be confused with other large brown pheasants, although its distinctive crest and facial pattern help identify it. Grey Junglefowl is smaller and has a more intricately patterned body, without the peafowl’s long train. Red Junglefowl has a brighter red and golden male plumage and lacks the peafowl’s enormous size. The Common Pheasant is generally more slender and has a different head pattern, while its male lacks the Indian Peafowl’s blue neck and elaborate train.',
    'sources': [
        'https://www.nzbirdsonline.org.nz/assets/95597/1691919405-010_peafowl.pdf',
        'https://www.dudleyzoo.org.uk/animal/indian-blue-peacock/',
        'https://animaldiversity.org/accounts/Pavo_cristatus/'
    ]
},

{
    'name': 'Indian Pied Starling',
    'scientific': 'Gracupica contra',
    'description': 'The Indian Pied Starling is a medium-sized, strikingly patterned starling found across much of the Indian subcontinent. Its plumage is predominantly black and white, with a dark crown, black upperparts and contrasting white areas on the face, neck and underparts. The pale sides of the head and the conspicuous white markings around the eyes give it a distinctive expression. Its bill is yellowish to orange, and its legs are orange-yellow. Males and females look very similar, making them difficult to distinguish in the field. It is commonly found around villages, towns, agricultural fields, wetlands and open country, where it searches for insects and other food on the ground. It is sociable and is often encountered in pairs or small groups, although larger flocks may gather where food is plentiful.',
    'image': 'IndianPiedStarling1.jpg',
    'quick_facts': {
        'family': 'Sturnidae',
        'size': 'Approximately 20–24 cm in length.',
        'weight': 'Approximately 72–82 g.',
        'wingspan': 'Approximately 34–38 cm.',
        'diet': 'Omnivorous; insects, earthworms, fruits, nectar, seeds, grain and food scraps.',
        'habitat': 'Open country, farmland, grassland, wetland margins, gardens, parks and settlements.',
        'behaviour': 'Usually seen in pairs or small groups; frequently feeds on the ground and sometimes associates with other mynas.',
        'activity': 'Diurnal.',
        'nesting': 'A large, untidy domed nest made from twigs, grass, leaves and other available material, usually placed in a tree.',
        'breeding_season': 'Generally March–September in much of India, with regional variation.',
        'clutch_size': 'Usually 4–5 eggs; some references give a wider range of 4–6.',
        'call': 'A varied collection of whistles, chatters, squeaks and musical notes.',
        'lifespan': 'A dependable average wild lifespan is not well established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Across much of India, especially in the northern, central and eastern regions, around settlements and cultivated land.'
    },
    'similar_birds': 'The Asian Pied Starling is extremely similar and is sometimes treated as part of the same species complex, so location and the precise plumage pattern matter. The Common Myna is brown rather than black and white and has a prominent yellow patch of bare skin behind the eye. The Bank Myna is smaller and has a reddish patch of bare skin behind the eye. The Brahminy Starling has a brown body, a pale head and a distinctive black crest, rather than the Indian Pied Starling’s sharply contrasting pattern. The Rosy Starling is pink and black, with a pale head in breeding plumage. The Common Starling is much darker overall and has pale spotting rather than large white areas. The White-cheeked Starling has a different facial pattern and is generally associated with East Asian populations.',
    'sources': [
        'https://wildlifevagabond.com/wildlife/birds/passerines/old-world-flycatchers-and-allies/starlings/indian-pied-myna/',
        'https://www.birdforum.net/opus/Indian_Pied_Starling',
        'https://www.birds.cornell.edu/clementschecklist/updates-and-corrections-october-2026-page-2/'
    ]
},

{
    'name': 'Indian Pitta',
    'scientific': 'Pitta brachyura',
    'description': 'The Indian Pitta is a compact, brightly coloured forest bird with a short tail, strong legs and a remarkably colourful plumage. Its upperparts are predominantly green, while the crown and nape are warm brown and a bold black stripe passes through the eye. A conspicuous white patch on the wing is particularly useful for identification. The underparts are richly coloured, with yellowish and buff tones, a blue area on the shoulder and a vivid red patch beneath the tail. Although it can look rather plump, it is an active ground-forager that spends much of its time searching through leaf litter. It feeds mainly on earthworms, insects and other small invertebrates. The species breeds in parts of northern and central India during the monsoon and moves southwards during the non-breeding season.',
    'image': 'IndianPitta1.jpg',
    'quick_facts': {
        'family': 'Pittidae',
        'size': 'Approximately 18 cm in length.',
        'weight': 'Approximately 55–66 g; published samples include a mean body mass of 55.5 g.',
        'wingspan': 'Published field references do not consistently provide a wingspan; measured wing length averages approximately 104.8 mm in the AVONET sample.',
        'diet': 'Mainly earthworms, insects, larvae, beetles and other small invertebrates.',
        'habitat': 'Deciduous forest, evergreen forest, dense scrub, woodland and well-vegetated gardens during migration.',
        'behaviour': 'A secretive ground-dwelling bird that turns over leaf litter while searching for food; often remains concealed in dense vegetation.',
        'activity': 'Diurnal.',
        'nesting': 'A rounded or domed nest with a side entrance, usually placed on the ground or low in vegetation.',
        'breeding_season': 'Generally June–August, coinciding with the south-west monsoon in its breeding range.',
        'clutch_size': 'Usually 4–5 eggs.',
        'call': 'A loud, clear, two-part whistle, often repeated from dense cover.',
        'lifespan': 'A published species database gives an estimated mean longevity of approximately 2.5 years; this should not be treated as a maximum lifespan.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Breeds in the Himalayan foothills and hills of central and western India; winters across peninsular India and Sri Lanka.'
    },
    'similar_birds': 'The Blue-winged Pitta is a close relative, but it has a different distribution and a more extensive blue area on the wings. The Indian Pitta’s distinctive white wing patch is a useful feature when it briefly opens its wings. The Mangrove Pitta is associated with mangrove habitats and has a different combination of head and underpart colours. The Hooded Pitta has a much more conspicuous dark hood and is found farther east in Asia. The Blue-naped Pitta has a blue patch on the nape and is generally associated with forest habitats in northeastern India. The Indian Pitta is considerably smaller and shorter-tailed than most thrushes that share its forest habitat. A juvenile Indian Pitta is duller than an adult, but its compact shape, short tail and characteristic ground-foraging behaviour remain useful clues.',
    'sources': [
        'https://watchbirds.org/en/species/indian-pitta',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf',
        'https://www.oiseaux.net/en/oiseaux/indian.pitta.html'
    ]
},

{
    'name': 'Indian Pond Heron',
    'scientific': 'Ardeola grayii',
    'description': 'The Indian Pond Heron is a small, stocky heron commonly encountered around freshwater wetlands throughout the Indian subcontinent. In its non-breeding plumage it appears rather dull, with streaked brown upperparts, a brown head and neck, and pale underparts. During the breeding season, its head and neck become a warmer buff colour, while elongated feathers develop on the back and head. Its most striking feature is the contrast between its earthy brown body and its brilliant white wings, which become especially obvious when it takes flight. The bill is relatively short and stout, with a yellow base and a darker tip, while the legs are generally yellowish. It feeds by standing motionless or walking slowly through shallow water before striking at small aquatic animals. It is highly adaptable and can be found around ponds, paddy fields, canals, marshes and even drainage ditches.',
    'image': 'IndianPondHeron1.jpg',
    'quick_facts': {
        'family': 'Ardeidae',
        'size': 'Approximately 42–46 cm in length.',
        'weight': 'Approximately 230–276 g; a published measurement sample gives a mean of 253 g.',
        'wingspan': 'Approximately 75–90 cm.',
        'diet': 'Fish, frogs, tadpoles, crustaceans, insects, worms and small reptiles.',
        'habitat': 'Ponds, lakes, marshes, rivers, canals, paddy fields, flooded grassland and other shallow wetlands.',
        'behaviour': 'Often hunts alone, standing still or moving slowly through shallow water before striking at prey.',
        'activity': 'Diurnal.',
        'nesting': 'A platform of sticks in a tree or shrub, often in a mixed-species heronry.',
        'breeding_season': 'Generally before and during the monsoon, with regional variation.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A harsh, short squawk; also gives softer calls around nesting sites.',
        'lifespan': 'A reliable average wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Widespread across India, especially around ponds, wetlands, canals and rice fields.'
    },
    'similar_birds': 'The Chinese Pond Heron is a close relative, but it is generally larger and has a different breeding plumage pattern. The Javan Pond Heron also resembles it, although its breeding plumage is more strongly coloured. The Squacco Heron is paler and has a different head and neck pattern. The Cattle Egret is generally more upright and has a shorter, thicker neck, while its breeding plumage develops orange-buff patches. The Little Egret is white throughout and has a slender black bill and black legs. The Indian Pond Heron’s white wings are often the easiest way to identify it in flight. The Striated Heron is darker, more heavily patterned and tends to hunt from shaded vegetation rather than open muddy margins.',
    'sources': [
        'https://heronconservation.org/herons-of-the-world/list/indian-pond-heron/',
        'https://watchbirds.org/en/species/indian-pond-heron',
        'https://www.cairnindia.com/wp-content/uploads/2025/02/AviFauna_2_Kr_lw.pdf'
    ]
},

{
    'name': 'Indian Robin',
    'scientific': 'Copsychus fulicatus',
    'description': 'The Indian Robin is a small, active member of the Old World flycatcher family, widely distributed across the Indian subcontinent. Adult males are mostly glossy black or dark brown, depending on the population, and have a conspicuous chestnut-red patch beneath the tail. Many males also show a white shoulder patch, which is particularly noticeable when the wings are folded. Females are generally greyish-brown and less strongly patterned, although they retain the characteristic reddish vent. The bird has long legs, a slender bill and a relatively long tail that it frequently holds upright. It favours dry, open habitats and is commonly seen around rocky ground, scrub, walls, buildings and cultivated land. It feeds mainly on insects, often making short dashes from a perch to capture prey on the ground.',
    'image': 'IndianRobin1.jpg',
    'quick_facts': {
        'family': 'Muscicapidae',
        'size': 'Approximately 15–17 cm in length.',
        'weight': 'Approximately 17–20 g.',
        'wingspan': 'Approximately 20–22 cm.',
        'diet': 'Mainly insects and other small invertebrates, including beetles, ants, termites and spiders.',
        'habitat': 'Dry scrub, rocky ground, open woodland, agricultural edges, gardens and settlements.',
        'behaviour': 'Frequently perches on rocks, walls and low branches, flicking or raising its tail and making short feeding flights.',
        'activity': 'Diurnal.',
        'nesting': 'A cup-shaped nest in a hole, crevice, wall cavity or similar sheltered site.',
        'breeding_season': 'Generally varies by region, with much breeding activity during the warmer months and before or during the monsoon.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'A varied series of whistles, chatters and sharp metallic notes; males sing from exposed perches.',
        'lifespan': 'A dependable average wild lifespan is not well established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Common across much of India, especially in dry open country, scrub and urban or rural habitats.'
    },
    'similar_birds': 'The Indian Black Robin is an older common name for this same species, not a separate bird. The Oriental Magpie-Robin is larger and has much more extensive white markings on its body and wings. The White-rumped Shama has a longer, more graduated tail and a conspicuous white rump. The male Pied Bushchat is black with a white rump and shoulder patch, but lacks the Indian Robin’s characteristic chestnut vent. The male Common Stonechat has a different head pattern and a shorter, more compact appearance. The female Indian Robin can be confused with other brown chats, but its upright tail and reddish vent are useful clues. The male Indian Robin’s dark body and chestnut vent distinguish it from the more uniformly black male Oriental Magpie-Robin.',
    'sources': [
        'https://www.birdfact.com/birds/indian-robin',
        'https://featherlibrary.com/specimen/ftlbgj097001/',
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf'
    ]
},

{
    'name': 'Indian Roller',
    'scientific': 'Coracias benghalensis',
    'description': 'The Indian Roller is a striking bird of open country, easily recognised by its vivid blue wings and broad, heavy appearance. When perched, it has a brownish head and back, a pinkish face and throat, and a pale turquoise crown. Its most spectacular colours become visible in flight, when the wings reveal contrasting bands of bright blue, turquoise and darker blue. The bird has a large head, short neck, strong bill and relatively short legs. It often watches from an exposed perch, such as a tree, fence post or overhead wire, before dropping to the ground to catch prey. Its diet consists mainly of insects, especially grasshoppers, beetles and other large arthropods, although it may also take small vertebrates. During courtship, pairs perform energetic aerial displays involving rolls and dives, which give the species its name.',
    'image': 'IndianRoller1.jpg',
    'quick_facts': {
        'family': 'Coraciidae',
        'size': 'Approximately 30–34 cm in length.',
        'weight': 'Approximately 166–176 g; a published measurement sample gives a mean of 157.5 g.',
        'wingspan': 'Approximately 65–74 cm.',
        'diet': 'Mainly insects, including grasshoppers, crickets, beetles, mantises, termites and other arthropods; occasionally small vertebrates.',
        'habitat': 'Open woodland, farmland, grassland, scrub, roadsides, parks and cultivated landscapes.',
        'behaviour': 'A sit-and-wait hunter that watches from exposed perches and swoops down to catch prey.',
        'activity': 'Diurnal.',
        'nesting': 'Nests in a natural tree cavity or hole, sometimes using an existing cavity in a building or other structure.',
        'breeding_season': 'Generally March–June in much of India, with local variation.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A harsh, repeated chack or chattering call, especially during flight and territorial displays.',
        'lifespan': 'A published species database gives a typical estimate of approximately 8.9 years; individual longevity varies.',
        'conservation_status': 'Least Concern (IUCN); the State of India’s Birds assessment has nevertheless recorded concerning population trends.',
        'where_to_find': 'Throughout much of India in open countryside, farmland, roadside trees and urban outskirts.'
    },
    'similar_birds': 'The European Roller is a close relative, but it has a much bluer head and body and is a passage migrant or winter visitor in parts of the Indian region. The Indian Roller has a brownish head and back, which are useful identification features. The Oriental Dollarbird is darker and has a conspicuous pale blue-white circular spot on the wing. The Blue-tailed Bee-eater is slimmer, has a longer pointed bill and a much more streamlined shape. The White-throated Kingfisher has a chestnut body and a large red bill, unlike the roller’s blue-and-brown pattern. The Common Kingfisher is much smaller and has a proportionately longer bill. The Indian Roller’s broad wings and bright blue flight feathers make it especially distinctive when compared with other birds perched on wires and roadside trees.',
    'sources': [
        'https://india.wildlifeofeverywhere.com/species/indian-roller',
        'https://www.ainpvpm.in/Archive/Technical%20Bulletin/Birds%20of%20agricultural%20importance%20in%20Kerla.pdf',
        'https://watchbirds.org/en/species/indian-roller',
        'https://www.coraciiformestag.com/Research/Roller/IBRO_Breeding.pdf'
    ]
},

{
    'name': 'Indian Silverbill',
    'scientific': 'Euodice malabarica',
    'description': 'The Indian Silverbill is a tiny, sociable finch-like bird commonly found in dry open country across the Indian subcontinent. It has a stout, conical bill of silvery-grey or bluish-grey colour, which gives the species its name. The upperparts are pale sandy brown, while the underparts are whitish with a subtle buff wash along the flanks. Its dark wings contrast with a conspicuous white rump, and the long, pointed black tail is particularly noticeable in flight. The sexes are very similar, while juveniles are generally duller and have shorter tails. Indian Silverbills feed mainly on small grass seeds and grains, often gathering in small flocks to forage on the ground or among grass heads. They are also known to take small insects and occasionally visit flowers for nectar.',
    'image': 'IndianSilverbill1.jpg',
    'quick_facts': {
        'family': 'Estrildidae',
        'size': 'Approximately 11–11.5 cm in length.',
        'weight': 'Approximately 10–14 g; a published measurement sample gives a mean of 12 g.',
        'wingspan': 'Approximately 16–18 cm.',
        'diet': 'Mainly grass seeds and grains; also small insects and occasional nectar.',
        'habitat': 'Dry scrub, grassland, open farmland, fallow fields, gardens and the edges of settlements.',
        'behaviour': 'Usually seen in pairs or small flocks, feeding on the ground and among grass heads.',
        'activity': 'Diurnal.',
        'nesting': 'A loosely constructed ball of grass, usually placed in a thorny bush or other dense vegetation.',
        'breeding_season': 'Varies geographically; winter breeding occurs in parts of southern India, while northern populations often breed after summer.',
        'clutch_size': 'Usually 4–6 eggs.',
        'call': 'A soft, continuous series of squeaky chip-chip or tsip notes, often exchanged between flock members.',
        'lifespan': 'A dependable average wild lifespan is not well established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Common in dry and semi-arid parts of India, including scrubland, grassland and cultivated areas.'
    },
    'similar_birds': 'The African Silverbill is extremely similar, but it has a dark rump rather than the Indian Silverbill’s white rump. The Scaly-breasted Munia has a darker bill and distinctive scale-like markings on its underparts. The White-rumped Munia has a different body pattern and generally darker plumage. The Indian Silverbill can be confused with a young House Sparrow, but its bill is distinctly silvery and its underparts are much less streaked. The House Sparrow also has a shorter, less pointed tail. The Indian Silverbill is smaller and paler than most other common seed-eating birds around settlements. Its white rump, visible during flight, is one of the most useful features for separating it from similar small finches.',
    'sources': [
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf',
        'https://watchbirds.org/en/species/indian-silverbill',
        'https://www.vorstman.com/vogelgids_namo/en/species/indian-silverbill.html',
        'https://wildlifevagabond.com/wildlife/birds/passerines/sparrows-finches-and-allies/estrildid-finches/indian-silverbill/'
    ]
},

{
    'name': 'Indian Spot-billed Duck',
    'scientific': 'Anas poecilorhyncha',
    'description': 'The Indian Spot-billed Duck is a medium-to-large dabbling duck found across the Indian subcontinent and parts of East Asia. Its body is predominantly brown and grey, with dark-edged feathers that create a finely scaled appearance. The bill is black with a bright yellow tip, and birds of the nominate Indian subspecies usually show a red spot near the base of the bill. A green speculum on the wing is bordered by white, while the pale tertial feathers form a conspicuous stripe along the folded wing. Males and females are broadly similar, although females are often slightly smaller and may have a less conspicuous bill marking. The species inhabits freshwater lakes, marshes, ponds, rice fields and slow-moving rivers, where it feeds by dabbling and grazing at the water’s edge. It is often found in pairs or small groups, although larger gatherings occur outside the breeding season.',
    'image': 'IndianSpot-billedDuck1.jpg',
    'quick_facts': {
        'family': 'Anatidae',
        'size': 'Approximately 55–63 cm in length.',
        'weight': 'Approximately 790–1,500 g; a published measurement sample gives a mean of 1,000 g.',
        'wingspan': 'Approximately 83–95 cm.',
        'diet': 'Mainly aquatic vegetation, seeds, grasses and grains; also insects, molluscs and other small aquatic animals.',
        'habitat': 'Freshwater lakes, marshes, ponds, reservoirs, rice fields, flooded grassland and slow-moving rivers.',
        'behaviour': 'Dabbles at the water surface and tips forward to reach submerged food; often rests on banks or open water.',
        'activity': 'Diurnal.',
        'nesting': 'A nest concealed in vegetation near water, lined with plant material and down.',
        'breeding_season': 'Generally varies with rainfall and region; much breeding activity occurs during the monsoon period.',
        'clutch_size': 'Usually 6–14 eggs.',
        'call': 'Females give a loud, hoarse quack; males produce quieter, softer nasal calls.',
        'lifespan': 'A reliable average wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Across the Indian subcontinent, especially at freshwater wetlands, village ponds and paddy fields.'
    },
    'similar_birds': 'The Eastern Spot-billed Duck is very similar, but it generally lacks the red spot at the base of the bill and has differences in the wing pattern and underpart coloration. The Mallard is usually larger and has a different head pattern, particularly in the adult male. The female Mallard has an orange-and-black bill rather than the Indian Spot-billed Duck’s characteristic yellow-tipped black bill. The Gadwall is greyer and has a more finely patterned body, while its bill is usually darker and lacks the same yellow tip. The Northern Pintail is more slender and has a longer neck and pointed tail, especially in the male. The Eurasian Wigeon has a shorter bill and a different head pattern. The Indian Spot-billed Duck’s white tertial stripe and yellow-tipped bill are especially useful when identifying it among other dabbling ducks.',
    'sources': [
        'https://www.waterfowl.org.uk/wildfowl/true-ducks/indian-spot-billed-duck-2/',
        'https://duckspecies.org/indian-spot-billed-duck/',
        'https://watchbirds.org/en/species/indian-spot-billed-duck'
    ]
},

{
    'name': 'Indian Thick-knee',
    'scientific': 'Burhinus indicus',
    'description': 'The Indian Thick-knee, also known as the Indian Stone-curlew, is a large-eyed, cryptically coloured wader of dry open country. Its upperparts are sandy brown with dark streaks and mottling, allowing it to blend remarkably well with stones, bare soil and dry vegetation. The head is relatively large, the bill is stout and dark with a yellowish base, and the long legs have conspicuously thickened joints. Its enormous yellow eyes are an especially striking feature and are adapted to its largely nocturnal and crepuscular habits. During the day it often remains motionless in the shade, relying on its camouflage rather than immediately flying away. It becomes more active around dusk and at night, when it searches for insects, worms and other small animals. It nests directly on the ground, usually laying its eggs in a shallow scrape among stones or sparse vegetation.',
    'image': 'IndianThick-Knee1.jpg',
    'quick_facts': {
        'family': 'Burhinidae',
        'size': 'Approximately 40–44 cm in length.',
        'weight': 'Approximately 307–475 g; a published measurement sample gives a mean of 307 g.',
        'wingspan': 'Approximately 75–85 cm.',
        'diet': 'Mainly insects, worms and other invertebrates; also small reptiles and occasionally small vertebrates.',
        'habitat': 'Dry grassland, scrub, open woodland, stony riverbeds, dry fields and sparsely vegetated country.',
        'behaviour': 'Usually rests motionless during the day and walks slowly while foraging; relies heavily on camouflage.',
        'activity': 'Mainly crepuscular and nocturnal.',
        'nesting': 'A shallow scrape on bare ground, often among stones or near a small bush.',
        'breeding_season': 'Generally March–April in parts of its range, although timing varies geographically.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A loud, wailing or whistling series of notes, often heard after dark.',
        'lifespan': 'A published species database gives an estimated typical longevity of approximately 17.8 years; this is an estimate, not a guaranteed lifespan.',
        'conservation_status': 'Least Concern (IUCN); listed under Schedule II of India’s Wildlife (Protection) Act.',
        'where_to_find': 'Resident across much of India, particularly in dry scrub, open country and stony or sandy ground.'
    },
    'similar_birds': 'The Eurasian Thick-knee is the closest look-alike, but the Indian species is generally smaller, darker and more heavily streaked. The Eurasian Thick-knee also tends to have a longer tail and a different pattern on the upperparts. The Great Thick-knee is much larger and has a heavier, more conspicuous bill. The Beach Stone-curlew is associated with coastal habitats and has a much larger, strongly curved bill. The Black-winged Stilt is far more slender, with extremely long legs and a thin straight bill. The Red-wattled Lapwing has a more upright appearance and a conspicuous red facial wattle, which the Indian Thick-knee lacks. The Indian Thick-knee’s enormous yellow eyes, thickened leg joints and cryptic sandy plumage are the best combination of features for identifying it.',
    'sources': [
        'https://watchbirds.org/en/species/indian-stone-curlew',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf',
        'https://tgfa.telangana.gov.in/Sharepath/TSFA/Feathered_Friends_of_Forest_Academy_Dulapally_Hyd_190215.pdf',
        'https://stateofindiasbirds.in/species/kl-indthk1'
    ]
},

{
    'name': 'Italian Sparrow',
    'scientific': 'Passer italiae',
    'description': 'The Italian Sparrow is a small, familiar sparrow found primarily in Italy and neighbouring parts of southern Europe. It is closely related to the House Sparrow and Spanish Sparrow, and its appearance reflects this close relationship. Adult males have a chestnut-brown crown and nape, dark markings around the throat and a greyish underside. The upperparts are brown with black streaking, while the cheeks are pale. Females are much plainer, with brown and grey plumage and a less strongly marked face. The species is highly adaptable and occurs in towns, villages, agricultural areas and open countryside, often nesting close to buildings. It feeds mainly on seeds and grains, but also takes insects, fruit and scraps, particularly when feeding young.',
    'image': 'ItalianSparrow1.jpg',
    'quick_facts': {
        'family': 'Passeridae',
        'size': 'Approximately 14–16 cm in length.',
        'weight': 'Approximately 28–30 g.',
        'wingspan': 'Approximately 24–26 cm.',
        'diet': 'Mainly seeds and grains; also insects, fruit and food scraps.',
        'habitat': 'Urban areas, villages, farmland, open countryside, parks and gardens.',
        'behaviour': 'Social and adaptable; often feeds in small flocks and nests in cavities in buildings.',
        'activity': 'Diurnal.',
        'nesting': 'A loosely constructed nest of dried grass and other plant material in roof spaces, wall cavities, holes or tree cavities.',
        'breeding_season': 'Generally begins in March, with the possibility of several broods in a season.',
        'clutch_size': 'Usually 3–6 eggs.',
        'call': 'A familiar series of short, chirping and chattering notes.',
        'lifespan': 'A dependable average wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern (IUCN); some local populations have experienced declines.',
        'where_to_find': 'Primarily Italy and nearby parts of southern Europe, especially in towns, villages and agricultural landscapes.'
    },
    'similar_birds': 'The House Sparrow is the most important comparison, but adult males usually have a grey crown rather than the Italian Sparrow’s chestnut crown. The Spanish Sparrow male has a more heavily streaked breast and flanks and a broader chestnut area on the head. Female House Sparrows and female Italian Sparrows can be extremely difficult to distinguish without careful attention to subtle plumage details and location. The Eurasian Tree Sparrow has a chestnut crown and a conspicuous black spot on its white cheek. The Dead Sea Sparrow is smaller and has a different head and breast pattern. The Russet Sparrow has a much warmer overall colour and is associated with a different geographical range. The Italian Sparrow’s combination of chestnut crown, grey underside and geographic distribution is particularly useful when separating it from the House and Spanish Sparrows.',
    'sources': [
        'https://bam.milano.it/en/birds/passera-ditalia/',
        'https://watchbirds.org/en/species/italian-sparrow'
    ]
},
{
    'name': 'Jungle Babbler',
    'scientific': 'Argya striata',
    'description': 'The Jungle Babbler is a familiar, highly sociable bird of the Indian subcontinent, often encountered in noisy groups moving through gardens, scrubland and open woodland. Its plumage is predominantly greyish-brown, with darker streaking and subtle variations in shade across the head, back and wings. The throat and breast are pale grey-brown, while the belly is somewhat lighter. Its yellow bill is relatively stout, its eyes are pale yellow to whitish, and its long tail is often held slightly raised. The wings are short and rounded, making its flight appear rather weak and fluttering. Jungle Babblers forage together, frequently turning over leaves, probing soil and searching through low vegetation for insects and other food. Their constant chatter and close social relationships have earned them the popular name “Seven Sisters” in parts of India, although groups do not always contain exactly seven birds.',
    'image': 'JungleBabbler1.jpg',
    'quick_facts': {
        'family': 'Leiothrichidae',
        'size': 'Approximately 25 cm in length.',
        'weight': 'Mean body mass approximately 66 g; published captive and field references give a broader range of approximately 55–84 g.',
        'wingspan': 'Approximately 32–36 cm.',
        'diet': 'Insects, grubs, spiders, fruits, berries, seeds and occasionally nectar or food scraps.',
        'habitat': 'Open woodland, scrub, gardens, parks, agricultural land and the edges of settlements.',
        'behaviour': 'Highly social; usually moves in noisy groups and forages together on the ground and in low vegetation.',
        'activity': 'Diurnal.',
        'nesting': 'A cup-shaped nest of twigs, grass and other plant material, usually concealed in a bush or tree.',
        'breeding_season': 'Often March–September in northern India, with regional variation.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'A continuous mixture of harsh chatter, squeaks, whistles and nasal calls.',
        'lifespan': 'A reliable average wild lifespan is not firmly established; published longevity records should not be confused with typical life expectancy.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Common throughout much of India, especially in gardens, scrub, open woodland and cultivated areas.'
    },
    'similar_birds': 'The Large Grey Babbler is larger and has a more elongated appearance, with a noticeably longer tail. The Yellow-billed Babbler is generally paler and has a more obvious yellow bill; it is particularly common in southern India. The Common Babbler is smaller and more associated with dry, open country. The Striated Babbler has stronger streaking on its body and is more closely associated with wet grassland and marsh vegetation. The Rufous Babbler has warmer brown and rufous tones and is associated with the Western Ghats. The Brown-cheeked Fulvetta is much smaller and has a different head pattern. The Jungle Babbler is best recognised by its pale eye, yellow bill, grey-brown plumage and habit of travelling in conspicuous, noisy groups.',
    'sources': [
        'https://watchbirds.org/en/species/jungle-babbler',
        'https://www.cairnindia.com/wp-content/uploads/2025/02/AviFauna_2_Kr_lw.pdf',
        'https://www.zootierliste.de/en/index.php?art=50907140&familie=250122&klasse=2&ordnung=250'
    ]
},

{
    'name': 'Jungle Owlet',
    'scientific': 'Glaucidium radiatum',
    'description': 'The Jungle Owlet is a small, compact owl native to the Indian subcontinent. Its rounded head lacks prominent ear tufts, and its yellow eyes give it an alert expression. The upperparts are dark brown, closely barred with white, while the underparts are pale buff or whitish with narrow dark bars. The wings show contrasting pale and rufous markings, and the relatively short tail is also barred. Unlike many larger owls, it does not possess an especially prominent facial disc. It inhabits forests, wooded countryside, plantations and areas of scattered trees, where it often perches quietly among branches. It feeds on insects, small reptiles, rodents and occasionally small birds. Although primarily active around dawn and dusk, it may also be seen hunting during daylight.',
    'image': 'JungleOwlet1.jpg',
    'quick_facts': {
        'family': 'Strigidae',
        'size': 'Approximately 20 cm in length.',
        'weight': 'Mean body mass approximately 101 g.',
        'wingspan': 'Approximately 38–42 cm.',
        'diet': 'Insects, beetles, grasshoppers, small reptiles, rodents and occasionally small birds.',
        'habitat': 'Deciduous woodland, forest edges, plantations, scrub and wooded agricultural landscapes.',
        'behaviour': 'Usually solitary or found in pairs; often perches quietly before making short hunting flights.',
        'activity': 'Mainly crepuscular, but also active during daylight.',
        'nesting': 'Nests in natural tree cavities or old woodpecker and barbet holes.',
        'breeding_season': 'Generally February–May in much of its Indian range.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'A repeated series of clear, evenly spaced whistles, often given from an exposed perch.',
        'lifespan': 'A dependable average wild lifespan is not established; a precise typical figure should not be assumed.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Resident across much of India, including parts of the Western Ghats and central Indian forests.'
    },
    'similar_birds': 'The Asian Barred Owlet is larger and has more widely spaced barring, making the Jungle Owlet appear smaller and more finely patterned. The Collared Owlet is smaller and has a more distinctive false-eye pattern on the back of its head. The Spotted Owlet has prominent white spots on its upperparts rather than the Jungle Owlet’s closely spaced bars. The Forest Owlet is considerably rarer and has a different facial pattern and overall appearance. The Brown Hawk-Owl is much larger, has conspicuous ear tufts and a longer tail. The Oriental Scops Owl has prominent ear tufts and a more rounded facial disc. The Jungle Owlet’s compact shape, yellow eyes and fine barring across both upperparts and underparts are particularly useful identification features.',
    'sources': [
        'https://watchbirds.org/en/species/jungle-owlet',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf',
        'https://www.featherbase.info/en/species/glaucidium/radiatum',
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf'
    ]
},

{
    'name': 'Laughing Dove',
    'scientific': 'Spilopelia senegalensis',
    'description': 'The Laughing Dove is a small, elegant dove with a warm pinkish-brown appearance and a distinctive spotted patch on the lower neck. Its head and breast are generally pinkish or vinous, while the back is sandy brown and the wings show a contrasting blue-grey panel. The lower neck bears a characteristic black-and-copper spotted patch, which is particularly useful for identification. Its long tail has conspicuous white corners that become visible when the bird flies. The sexes are very similar, although males may show slightly richer colouring. Laughing Doves are commonly found in gardens, agricultural land, scrub, open woodland and around human settlements. They usually feed on the ground, collecting small seeds and grains, and are frequently encountered in pairs. Their gentle, repetitive cooing has a soft, laughing quality that gives the species its name.',
    'image': 'LaughingDove1.jpg',
    'quick_facts': {
        'family': 'Columbidae',
        'size': 'Approximately 23–27 cm in length.',
        'weight': 'Mean body mass approximately 82 g.',
        'wingspan': 'Approximately 40–45 cm.',
        'diet': 'Mainly small seeds and grains; also fallen fruit and occasional small invertebrates.',
        'habitat': 'Open woodland, scrub, farmland, gardens, parks and settlements.',
        'behaviour': 'Usually seen in pairs or small groups, feeding on the ground and resting on low branches or buildings.',
        'activity': 'Diurnal.',
        'nesting': 'A flimsy platform of twigs, usually placed in a tree, shrub or sometimes on a building.',
        'breeding_season': 'Can breed during much of the year where conditions are suitable; timing varies with rainfall and food availability.',
        'clutch_size': 'Usually 2 eggs.',
        'call': 'A soft, repetitive coo of several notes, rising and falling in a laughing rhythm.',
        'lifespan': 'A dependable average wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Throughout much of India, particularly in gardens, dry scrub, farmland and around villages.'
    },
    'similar_birds': 'The Spotted Dove is generally larger and has a conspicuous black collar covered with white spots, rather than the Laughing Dove’s smaller spotted breast shield. The Eurasian Collared Dove is paler and has a narrow black half-collar at the back of the neck. The Red Collared Dove has a more obvious dark neck collar and a different body shape. The Oriental Turtle Dove is larger and has a grey head and a striped neck patch. The Rock Pigeon is bulkier, has a shorter tail and usually displays a different wing pattern. The African Collared Dove is similar in general colour but has a different neck pattern and a more restricted distribution. The Laughing Dove’s warm pinkish breast, spotted coppery neck patch, blue-grey wing panel and white tail corners form a distinctive combination.',
    'sources': [
        'https://vorstman.com/vogelgids_namo/en/species/laughing-dove.html',
        'https://watchbirds.org/en/species/laughing-dove',
        'https://pzda.org.au/wp-content/uploads/2024/04/LAUGHING-DOVE.pdf'
    ]
},

{
    'name': 'Laughing Kookaburra',
    'scientific': 'Dacelo novaeguineae',
    'description': 'The Laughing Kookaburra is a large Australian kingfisher famous for its loud, laughing territorial call. It has a broad head, stout body, short legs and a powerful dagger-shaped bill. Its head and underparts are predominantly pale cream or whitish, while a dark brown stripe passes through the eye. The back and wings are brown, with patches of blue and turquoise on the wing coverts. The long tail is reddish-brown with dark bars, and the sexes can be distinguished partly by differences in the amount of blue on the rump and tail. It inhabits open forests, woodland, parks, gardens and agricultural landscapes, often perching patiently before swooping down on prey. Its diet includes insects, reptiles, small mammals, amphibians and other small animals. It commonly lives in cooperative family groups in which older offspring may help the breeding pair raise young.',
    'image': 'LaughingKookaburra1.jpg',
    'quick_facts': {
        'family': 'Halcyonidae',
        'size': 'Approximately 40–48 cm in length.',
        'weight': 'Males approximately 196–450 g; females approximately 190–468 g.',
        'wingspan': 'Approximately 66–80 cm.',
        'diet': 'Insects, worms, reptiles, snakes, frogs, small mammals, fish and occasionally small birds.',
        'habitat': 'Open eucalyptus woodland, forests, farmland, parks and suburban gardens.',
        'behaviour': 'Perches quietly before swooping down on prey; lives in territorial family groups, sometimes with helper birds.',
        'activity': 'Diurnal.',
        'nesting': 'Nests in a natural tree cavity, hollow branch or suitable hole in a termite mound.',
        'breeding_season': 'Generally September–January in much of Australia, with regional variation.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'A loud, rising and falling series of chuckles and cackles, often performed by several members of a group.',
        'lifespan': 'Wild individuals may live for around 10 years or longer; exceptional captive records can be substantially higher.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Eastern and south-eastern Australia, including Tasmania, with introduced populations in parts of south-western Australia and New Zealand.'
    },
    'similar_birds': 'The Blue-winged Kookaburra is the closest relative and has a much more extensive blue area on the wings and rump. The Blue-winged Kookaburra also has a different tail pattern, which helps separate the two species. The Rufous-bellied Kookaburra is smaller and has a more strongly rufous underbody. The Sacred Kingfisher is much smaller and has a bright turquoise-blue back and crown. The Forest Kingfisher is also smaller and has a more compact body with extensive blue upperparts. The Collared Kingfisher has a conspicuous white collar and a different facial pattern. The Laughing Kookaburra is unmistakable when its large size, pale head, dark eye stripe, barred reddish tail and famous group call are considered together.',
    'sources': [
        'https://www.absa.asn.au/wp-content/uploads/2015/01/Laughing-Kookaburra.pdf',
        'https://www.wildlife.vic.gov.au/__data/assets/pdf_file/0024/671262/Part-B-Birds-Chapter1.pdf',
        'https://www.nzbirdsonline.org.nz/assets/95597/1691915659-301_laughing-20kookaburra.pdf',
        'https://australian.museum/learn/animals/birds/laughing-kookaburra/'
    ]
},

{
    'name': 'Lesser Adjutant',
    'scientific': 'Leptoptilos javanicus',
    'description': 'The Lesser Adjutant is a very large stork of wetlands and open landscapes in South and South-East Asia. It has a massive, wedge-shaped bill, long legs and a mostly dark upper body contrasting with a pale underside. The head and neck are largely bare, with dark grey skin and a relatively small amount of sparse hair-like feathering. Its large bill is generally pale or horn-coloured, while the wings and back appear dark grey to black. Unlike many other storks, it often feeds alone or in small groups rather than gathering in enormous flocks. It searches for fish, amphibians, reptiles, crustaceans and other animals in marshes, shallow water and muddy areas. It also scavenges opportunistically. The species is threatened by wetland degradation, disturbance and the loss of suitable nesting trees, and is classified as Near Threatened.',
    'image': 'LesserAdjutant1.jpg',
    'quick_facts': {
        'family': 'Ciconiidae',
        'size': 'Approximately 110–120 cm in length.',
        'weight': 'Mean body mass approximately 4.65 kg.',
        'wingspan': 'Approximately 210–250 cm.',
        'diet': 'Fish, amphibians, reptiles, crustaceans, insects, small mammals and carrion.',
        'habitat': 'Freshwater wetlands, marshes, flooded fields, river margins, mangroves and open agricultural landscapes.',
        'behaviour': 'Usually solitary or found in small groups; walks slowly through shallow water while searching for food.',
        'activity': 'Diurnal.',
        'nesting': 'A large platform of sticks placed high in a tree, often in a colony with other large waterbirds.',
        'breeding_season': 'Generally varies geographically; breeding in parts of India often takes place during the dry season.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'Generally quiet; may produce bill-clattering sounds and occasional low grunts or hisses.',
        'lifespan': 'A reliable average wild lifespan has not been established.',
        'conservation_status': 'Near Threatened (IUCN).',
        'where_to_find': 'Scattered populations in India, especially in the north-east, the Gangetic plains and suitable large wetlands.'
    },
    'similar_birds': 'The Greater Adjutant is larger and has a more conspicuous yellowish or orange head and neck, as well as a distinctive hanging throat pouch. The Marabou Stork is also very large but has a prominent inflatable throat sac and a different head and neck pattern. The Asian Openbill is considerably smaller and has a characteristic gap between the mandibles when its bill is closed. The Painted Stork has a colourful yellow bill and pinkish tertial feathers, with a much more patterned body. The Woolly-necked Stork has a white neck and head, making it immediately different from the largely bare-headed Lesser Adjutant. The Black-necked Stork is more boldly black and white and has a massive straight bill. The Lesser Adjutant’s bare head, dark upperparts, pale underside and enormous stature distinguish it from most other wetland birds.',
    'sources': [
        'https://watchbirds.org/en/species/lesser-adjutant',
        'https://www.birdlife.org/species/lesser-adjutant/',
        'https://www.iucnredlist.org/species/22697713/110062852'
    ]
},

{
    'name': 'Lesser Whistling Duck',
    'scientific': 'Dendrocygna javanica',
    'description': 'The Lesser Whistling Duck is a medium-sized, warm-brown duck widely distributed across South and South-East Asia. It has a chestnut-brown head and neck, a darker back, and a buff-coloured face and lower neck. Its flanks are marked with pale and dark bars, while the underparts are generally warm brown. The bill is relatively small and dark, and the legs are long compared with those of many other ducks. It is a highly social species, often gathering in large flocks on lakes, reservoirs, marshes and flooded agricultural fields. Unlike many typical ducks, it frequently rests and roosts in trees, especially during the day. It feeds mainly on aquatic plants, seeds and grains, but also consumes insects and other small aquatic animals. Its distinctive whistling calls are often heard when flocks move between feeding and resting sites.',
    'image': 'LesserWhistlingDuck1.jpg',
    'quick_facts': {
        'family': 'Anatidae',
        'size': 'Approximately 38–42 cm in length.',
        'weight': 'Mean body mass approximately 520 g.',
        'wingspan': 'Approximately 70–80 cm.',
        'diet': 'Aquatic vegetation, seeds, grains, grasses, insects, molluscs and other small aquatic animals.',
        'habitat': 'Freshwater lakes, marshes, ponds, reservoirs, rice fields and flooded grassland.',
        'behaviour': 'Highly social; often forms large flocks and regularly roosts in trees or on sheltered banks.',
        'activity': 'Mainly nocturnal and crepuscular when feeding, but may also feed during daylight.',
        'nesting': 'A nest of grass and other plant material, usually concealed in dense vegetation or placed in a tree cavity.',
        'breeding_season': 'Generally associated with the monsoon and local rainfall patterns; timing varies considerably across its range.',
        'clutch_size': 'Usually 7–12 eggs.',
        'call': 'A series of clear, high-pitched whistling notes, often given in flight or by resting flocks.',
        'lifespan': 'A dependable average wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Common across much of India at freshwater wetlands, reservoirs, village ponds and paddy fields.'
    },
    'similar_birds': 'The Fulvous Whistling Duck is larger and has a much more uniformly tawny or fulvous body, with darker streaking on the back. The Lesser Whistling Duck is generally smaller and more richly patterned. The White-faced Whistling Duck has a striking white face and a darker body, making it easy to distinguish. The Wandering Whistling Duck has a different facial pattern and is associated mainly with Australia and nearby islands. The Indian Spot-billed Duck is larger and has a much more typical dabbling-duck shape, with a distinctive yellow-tipped bill. The Cotton Pygmy Goose is considerably smaller and more compact, with a different head and wing pattern. The Lesser Whistling Duck’s chestnut head, barred flanks, longish legs and characteristic whistling calls are useful identification features.',
    'sources': [
        'https://watchbirds.org/en/species/lesser-whistling-duck',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf',
        'https://www.birdlife.org/species/lesser-whistling-duck/'
    ]
},

{
    'name': 'Little Cormorant',
    'scientific': 'Microcarbo niger',
    'description': 'The Little Cormorant is a small, dark waterbird commonly found at freshwater wetlands throughout much of the Indian subcontinent. Its body is compact and relatively short-necked, with a slender hooked bill and a long, narrow tail. Adults in breeding plumage are mostly glossy black, sometimes showing a slight greenish sheen, while non-breeding birds may appear browner and paler around the throat. Juveniles are generally browner, with paler underparts. It is an accomplished underwater hunter, diving beneath the surface to catch small fish and other aquatic animals. After fishing, it frequently perches on an exposed branch, rock or post with its wings spread to dry. It is often seen alone or in small groups, although larger gatherings may form at productive wetlands and communal roosts.',
    'image': 'LittleCormorant1.jpg',
    'quick_facts': {
        'family': 'Phalacrocoracidae',
        'size': 'Approximately 50 cm in length.',
        'weight': 'Mean body mass approximately 427 g.',
        'wingspan': 'Approximately 80–90 cm.',
        'diet': 'Mainly small fish; also aquatic insects, crustaceans, tadpoles and other small aquatic animals.',
        'habitat': 'Freshwater lakes, ponds, marshes, rivers, reservoirs, canals and flooded fields.',
        'behaviour': 'Dives underwater to catch prey and often rests with its wings spread to dry after fishing.',
        'activity': 'Diurnal.',
        'nesting': 'A platform of twigs placed in a tree or shrub, commonly in a mixed-species waterbird colony.',
        'breeding_season': 'Varies regionally and often follows the monsoon or periods of suitable water levels.',
        'clutch_size': 'Usually 2–6 eggs.',
        'call': 'Generally quiet away from colonies; produces croaks, grunts and harsh calls at nesting sites.',
        'lifespan': 'A reliable average wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Widespread across India, especially around ponds, lakes, rivers and urban wetlands.'
    },
    'similar_birds': 'The Indian Cormorant is larger and has a longer, more slender neck and a noticeably longer bill. The Great Cormorant is much larger and bulkier, with a heavier bill and a more elongated neck. The Little Pied Cormorant is black and white, unlike the Little Cormorant’s largely dark plumage. The Oriental Darter has an extremely long, slender neck and a pointed bill, giving it a snake-like appearance when swimming. The Black-crowned Night Heron has a shorter neck, a different bill shape and much paler underparts. The Little Grebe is far smaller and has a rounded body and short bill, rather than the cormorant’s long neck and hooked bill. The Little Cormorant’s compact size, short neck, dark plumage and characteristic wing-drying posture help separate it from other waterbirds.',
    'sources': [
        'https://watchbirds.org/en/species/little-cormorant',
        'https://creaturedata.com/animals/little-cormorant',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf'
    ]
},

{
    'name': 'Little Egret',
    'scientific': 'Egretta garzetta',
    'description': 'The Little Egret is a graceful, medium-sized white heron found around wetlands across much of the Old World. Its entire plumage is white, and its slender black bill contrasts sharply with its long dark legs. The feet are usually bright yellow, a particularly useful feature when identifying the species. During the breeding season, adults develop delicate ornamental plumes on the back, breast and nape, while the facial skin near the base of the bill becomes more brightly coloured. It has a long neck, narrow body and broad wings, giving it an elegant appearance in flight. The Little Egret feeds in shallow water, where it walks slowly, runs after prey or uses its yellow feet to disturb aquatic animals. Its diet includes fish, amphibians, crustaceans, insects and other small animals.',
    'image': 'LittleEgret1.jpg',
    'quick_facts': {
        'family': 'Ardeidae',
        'size': 'Approximately 55–65 cm in length.',
        'weight': 'Approximately 300–390 g.',
        'wingspan': 'Approximately 88–106 cm.',
        'diet': 'Fish, frogs, tadpoles, crustaceans, aquatic insects, worms and other small animals.',
        'habitat': 'Freshwater and coastal wetlands, marshes, lakes, rivers, estuaries, tidal flats and rice fields.',
        'behaviour': 'Wades through shallow water, often using its feet to disturb prey before striking with its bill.',
        'activity': 'Diurnal, with some feeding activity continuing around dusk.',
        'nesting': 'A platform of sticks placed in a tree or shrub, often in a mixed-species heronry.',
        'breeding_season': 'Generally varies with region; breeding in India commonly coincides with the monsoon or suitable wetland conditions.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'Generally quiet when feeding; gives harsh croaks and short calls around nesting colonies.',
        'lifespan': 'A dependable average wild lifespan is not firmly established; longevity varies considerably between individuals.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Common throughout much of India at ponds, marshes, rivers, reservoirs, estuaries and coastal wetlands.'
    },
    'similar_birds': 'The Intermediate Egret is larger and has a heavier body, a thicker neck and a yellow bill during much of the year. The Great Egret is considerably larger, with a longer neck and a much longer bill. The Cattle Egret is stockier and has a shorter, thicker neck; breeding adults develop orange-buff patches. The Western Reef Heron occurs in coastal habitats and has both pale and dark colour forms, unlike the consistently white Little Egret. The Snowy Egret of the Americas is extremely similar but is not a regular species of the Indian subcontinent. The Black-crowned Night Heron is more compact, with a black crown and back and a much shorter neck. The Little Egret’s black bill, dark legs and bright yellow feet provide one of the most reliable combinations for identification.',
    'sources': [
        'https://www.nzbirdsonline.org.nz/assets/95597/1691730814-150_little-20egret.pdf',
        'https://absa.asn.au/wp-content/uploads/2019/09/Little-Egret.pdf',
        'https://www.bto.org/learn/about-birds/birdfacts/little-egret'
    ]
},

{
    'name': 'Little Grebe',
    'scientific': 'Tachybaptus ruficollis',
    'description': 'The Little Grebe is a small, rounded diving bird found on freshwater lakes, ponds, marshes and slow-moving waterways. It has a short neck, compact body and a short, pointed bill. In breeding plumage, the cheeks and throat become rich chestnut-red, while the dark head and upperparts create a striking contrast. A small pale patch near the base of the bill is particularly noticeable during the breeding season. Outside the breeding season, the bird becomes much browner, with a pale throat and cheeks. Its feet are positioned far back on the body, making it an excellent swimmer and diver but rather awkward when walking on land. It feeds mainly on small fish and aquatic invertebrates, diving repeatedly beneath the surface to catch prey. It usually builds a floating nest from aquatic vegetation, often anchored to submerged plants.',
    'image': 'LittleGrebe1.jpg',
    'quick_facts': {
        'family': 'Podicipedidae',
        'size': 'Approximately 25–29 cm in length.',
        'weight': 'Approximately 140 g as a commonly published reference value; body mass varies seasonally.',
        'wingspan': 'Approximately 40–45 cm.',
        'diet': 'Small fish, aquatic insects, larvae, crustaceans, molluscs, tadpoles and other small aquatic animals.',
        'habitat': 'Freshwater ponds, lakes, marshes, reservoirs, canals and slow-moving rivers with suitable vegetation.',
        'behaviour': 'A skilful diver that frequently disappears underwater while feeding; often swims low in the water.',
        'activity': 'Diurnal.',
        'nesting': 'A floating platform of aquatic vegetation, usually anchored to submerged plants or reeds.',
        'breeding_season': 'Generally varies with rainfall and water conditions; breeding can occur during much of the year in tropical regions.',
        'clutch_size': 'Usually 4–6 eggs.',
        'call': 'A loud, rapidly repeated whinnying trill, especially during the breeding season.',
        'lifespan': 'Approximately 10 years is a published average-lifespan estimate in some regional references; individual wild longevity varies.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Common across India at ponds, lakes, reservoirs, marshes and vegetated freshwater wetlands.'
    },
    'similar_birds': 'The Little Grebe is much smaller than the Great Crested Grebe, which has a longer neck and conspicuous breeding crests. The Black-necked Grebe is generally larger and has a more elegant neck and different breeding plumage. The Red-necked Grebe is also substantially larger and has a longer, heavier bill. The Dabchick is an alternative common name for the Little Grebe itself, not a separate species. The White-breasted Waterhen is larger and has a longer body, a more obvious tail and a different bill shape. The Common Moorhen has long legs and a conspicuous red-and-yellow bill, unlike the grebe’s short bill. The Little Grebe’s rounded body, short neck, diving behaviour and chestnut breeding cheeks make it distinctive among small wetland birds.',
    'sources': [
        'https://www.iucn-uk-peatlandprogramme.org/wildlife-explorer/grebes-and-divers/little-grebe',
        'https://birds-europe.linnaeus.naturalis.nl/linnaeus_ng/app/views/species/taxon.php?id=130331',
        'https://www.bto.org/learn/about-birds/birdfacts/little-grebe'
    ]
},

{
    'name': 'Little Ringed Plover',
    'scientific': 'Anarhynchus dubius',
    'description': 'The Little Ringed Plover is a small, delicately built wader found around freshwater wetlands, riverbanks, gravel beds and exposed muddy margins. Its upperparts are sandy grey-brown, while the underparts are white. Adults in breeding plumage have a conspicuous black band across the forehead, a black eye-mask and a black breast band, creating a distinctive ring-like pattern around the head and chest. The bill is short and dark, while the legs are yellowish and the eye has a noticeable yellow ring. Females are generally similar to males but may have slightly less sharply defined black markings. It feeds by running a short distance, stopping suddenly and picking small invertebrates from the ground. Its nest is a shallow scrape on open gravel or sand, where the eggs are remarkably well camouflaged.',
    'image': 'Little-RingedPlover1.jpg',
    'quick_facts': {
        'family': 'Charadriidae',
        'size': 'Approximately 15–18 cm in length.',
        'weight': 'Mean adult body mass approximately 37.5 g in the British Trust for Ornithology sample.',
        'wingspan': 'Approximately 35–45 cm.',
        'diet': 'Insects, insect larvae, worms, small crustaceans and other tiny invertebrates.',
        'habitat': 'Gravel banks, sandy river margins, exposed mud, freshwater wetlands, reservoirs and shallow pools.',
        'behaviour': 'Runs in short bursts, pauses to locate prey and frequently gives a quick bobbing movement while feeding.',
        'activity': 'Diurnal.',
        'nesting': 'A shallow scrape on open gravel, sand or bare ground, often lined with small stones.',
        'breeding_season': 'Generally spring and summer in temperate regions; breeding timing varies across its extensive range.',
        'clutch_size': 'Usually 4 eggs.',
        'call': 'A clear, high-pitched piping or repeated weet call, especially when alarmed or in flight.',
        'lifespan': 'The BTO records a typical life expectancy of approximately 4 years for birds reaching breeding age; a ringed individual has reached more than 17 years.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Across India at freshwater wetlands, riverbanks, reservoirs, exposed gravel beds and muddy shorelines.'
    },
    'similar_birds': 'The Common Ringed Plover is larger and has a broader breast band and a conspicuous white wing-bar in flight. The Kentish Plover has a less complete breast band and usually lacks the Little Ringed Plover’s strong yellow eye-ring. The Semipalmated Plover is an American species and has a different pattern of webbing between its toes. The Snowy Plover is paler and has less extensive dark markings on the face and breast. The Greater Sand Plover is much larger, with a heavier bill and longer legs. The Lesser Sand Plover is also larger and has a different bill and head proportions. The Little Ringed Plover is best identified by its small size, yellow eye-ring, yellowish legs and the lack of a conspicuous white wing-bar in flight.',
    'sources': [
        'https://www.bto.org/learn/about-birds/birdfacts/little-ringed-plover',
        'https://watchbirds.org/en/species/little-ringed-plover',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf'
    ]
},
{
    'name': 'Long-tailed Shrike',
    'scientific': 'Lanius schach',
    'description': 'The Long-tailed Shrike is a medium-sized predatory songbird found across much of Asia. It has a distinctive combination of grey, black, white and rufous plumage, together with a remarkably long, narrow tail. Adults generally have a grey head and mantle, a broad black mask extending through the eyes, and pale underparts. The wings are dark, with a small but noticeable white patch on the primaries, while the flanks and sides of the tail are often rufous. Plumage varies considerably between geographical subspecies: birds of peninsular India may have a grey rather than rufous back. Its powerful, hooked bill is adapted for capturing and tearing animal prey. The species usually hunts from an exposed perch, such as a bush, fence or electrical wire, before swooping down on insects, small reptiles and other animals. Like other shrikes, it may impale prey on thorns or sharp branches, creating a food store that can be eaten later.',
    'image': 'Long-TailedShrike1.jpg',
    'quick_facts': {
        'family': 'Laniidae',
        'size': 'Approximately 25 cm in length.',
        'weight': 'Mean body mass approximately 51.5 g.',
        'wingspan': 'Approximately 30–35 cm.',
        'diet': 'Large insects, grasshoppers, beetles, lizards, small snakes, frogs, small birds and occasionally small mammals.',
        'habitat': 'Open scrub, grassland with scattered bushes, agricultural land, gardens and woodland edges.',
        'behaviour': 'Usually hunts from exposed perches; may impale prey on thorns or sharp branches and defend a territory.',
        'activity': 'Diurnal.',
        'nesting': 'A cup-shaped nest made from twigs, grass and other plant material, usually placed in a bush or small tree.',
        'breeding_season': 'Generally February–July in parts of India, although timing varies geographically.',
        'clutch_size': 'Usually 3–6 eggs.',
        'call': 'A varied collection of harsh, chattering and musical notes; its song may include imitations of other birds.',
        'lifespan': 'A reliable average wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Widespread across India in scrubland, farmland, gardens and open countryside.'
    },
    'similar_birds': 'The Bay-backed Shrike is generally smaller and has a more obvious chestnut-coloured back, contrasting with its grey head. The Grey-backed Shrike has much greyer upperparts and lacks the Long-tailed Shrike’s characteristic rufous tones in most populations. The Brown Shrike is usually smaller and has a brown rather than grey crown and mantle. The Isabelline Shrike has sandy-brown upperparts and a much paler overall appearance. The Burmese Shrike has a different combination of head and wing markings and occurs farther east. The Southern Grey Shrike is larger and has a more substantial bill, although it belongs to a different geographical range. The Long-tailed Shrike is best recognised by its long black tail, broad black facial mask, grey head, white underparts and small white wing patch.',
    'sources': [
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf',
        'https://datazone.birdlife.org/species/factsheet/long-tailed-shrike-lanius-schach',
        'https://watchbirds.org/en/species/long-tailed-shrike?pais=IN'
    ]
},

{
    'name': 'Magpie-lark',
    'scientific': 'Grallina cyanoleuca',
    'description': 'The Magpie-lark is a familiar black-and-white Australian bird, commonly seen walking across lawns, roadsides and open ground. Despite its name, it is neither a true magpie nor a lark. It belongs to the monarch flycatcher family and has a slender body, long legs and a straight, pointed bill. Its plumage is sharply divided into black and white areas, although the precise facial pattern differs between the sexes. Adult males have a black throat and a white eyebrow, while females have a white throat and a different black facial marking. Both sexes have a dark back, white underparts and a long tail with a broad dark band. Magpie-larks feed mainly on insects and other small invertebrates, which they collect from lawns, mud and shallow water. They are particularly well known for their loud duet calls, in which members of a pair often alternate notes. Their nests are distinctive bowl-shaped structures made from mud and plant material, usually placed on a horizontal branch.',
    'image': 'Magpie-Lark1.jpg',
    'quick_facts': {
        'family': 'Monarchidae',
        'size': 'Approximately 26–30 cm in length.',
        'weight': 'Males approximately 69–118 g; females approximately 70–95 g.',
        'wingspan': 'Approximately 40–45 cm.',
        'diet': 'Insects, worms, spiders, small crustaceans, snails and other small invertebrates; occasionally seeds.',
        'habitat': 'Open woodland, grassland, farmland, wetlands, parks, gardens and suburban areas.',
        'behaviour': 'Usually found in pairs or small family groups; pairs defend territories and frequently perform loud duets.',
        'activity': 'Diurnal.',
        'nesting': 'A distinctive bowl-shaped mud nest reinforced with plant material, usually built on a horizontal branch or artificial structure.',
        'breeding_season': 'Generally August–February in Australia, with regional variation and breeding sometimes following rainfall.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A loud, musical sequence of alternating notes, often performed as a duet by a pair.',
        'lifespan': 'Approximately 10 years is a published longevity figure; individual wild lifespans vary.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Common across much of mainland Australia and Tasmania, especially in open areas near water and in suburban parks.'
    },
    'similar_birds': "The Australian Magpie is considerably larger and has a heavier bill, a more robust body and a different black-and-white wing pattern. The Pied Butcherbird has a larger hooked bill and a more powerful appearance, with a different distribution of black and white on its head. The White-winged Chough is much larger, has red eyes and usually travels in noisy family groups. The Willie Wagtail is smaller and has a distinctive habit of constantly wagging its tail. The Australian Raven is entirely different in shape, with a much heavier bill and predominantly black plumage. The White-browed Woodswallow has a different facial pattern and is generally more aerial in its feeding behaviour. The Magpie-lark is most easily identified by its slender shape, long legs, straight bill, sharply contrasting black-and-white plumage and the male's distinctive black throat.",
    'sources': [
        'https://australian.museum/learn/animals/birds/magpie-lark/',
        'https://www.absa.asn.au/wp-content/uploads/2015/04/Magpie-lark.pdf',
        'https://fieldofmar-e.schools.nsw.gov.au/fact-sheets/birds/magpie-lark-fact-sheet',
        'https://bwvp.ecolinc.vic.edu.au/fieldguide/fauna/magpie-lark'
    ]
},
{
    'name': 'Malabar Pied Hornbill',
    'scientific': 'Anthracoceros coronatus',
    'description': 'The Malabar Pied Hornbill is a large forest-dwelling hornbill found in the Indian subcontinent, including the Western Ghats. It has predominantly black upperparts and white underparts, with conspicuous white markings on the wings and outer tail feathers. Its most striking feature is its enormous curved bill, topped by a large casque. Adult males have a particularly prominent ivory-yellow and black casque, while females have a smaller bill and casque. The bare skin surrounding the male’s eye is dark, whereas the female has paler facial skin that may become pinkish during the breeding season. Its strong wings allow it to fly between forest patches and isolated fruiting trees, often producing loud wingbeats. Fruit forms the main part of its diet, especially figs, although it also eats insects, lizards and other small animals. Like many hornbills, it nests in a tree cavity, with the female remaining inside while the male brings food during the nesting period.',
    'image': 'MalabarPiedHornbill1.jpg',
    'quick_facts': {
        'family': 'Bucerotidae',
        'size': 'Approximately 65–92 cm in length.',
        'weight': 'Females approximately 1,000 g; adult males are generally heavier.',
        'wingspan': 'Approximately 90–110 cm.',
        'diet': 'Mainly fruits, particularly figs; also insects, lizards and other small animals.',
        'habitat': 'Tropical and subtropical forest, evergreen forest margins, moist deciduous woodland and wooded agricultural landscapes.',
        'behaviour': 'Usually moves in pairs or small groups; often gathers at fruiting trees and communal roosts.',
        'activity': 'Diurnal.',
        'nesting': 'Nests in a natural tree cavity. The female seals the entrance with mud and other material, leaving a narrow opening through which the male supplies food.',
        'breeding_season': 'Generally associated with the dry season; timing varies across its range.',
        'clutch_size': 'Usually 1–3 eggs.',
        'call': 'A series of deep, loud calls, whistles and squawks, often heard when birds arrive at feeding sites or roosts.',
        'lifespan': 'A dependable average wild lifespan is not firmly established.',
        'conservation_status': 'Near Threatened (IUCN).',
        'where_to_find': 'The Western Ghats, parts of central India, north-eastern India and Sri Lanka, particularly in suitable forest habitats.'
    },
    'similar_birds': 'The Oriental Pied Hornbill is generally smaller and has a less massive casque, making the Malabar Pied Hornbill appear more imposing where the two overlap. The Great Hornbill is considerably larger, with a much more enormous yellow casque and a prominent black stripe along it. The Indian Grey Hornbill is smaller and has greyish plumage rather than the Malabar Pied Hornbill’s black-and-white pattern. The Malabar Grey Hornbill is also smaller and has a different bill and casque structure. The Wreathed Hornbill is larger and has a very different casque, with prominent ridges along its upper surface. The Rhinoceros Hornbill has a spectacular upward-curving casque and is found mainly in South-East Asia. The Malabar Pied Hornbill is distinguished by its large black-and-white body, enormous pale bill and casque, and the characteristic white markings visible on its wings and tail.',
    'sources': [
        'https://iucnhornbills.org/malabar-pied-hornbill-2/',
        'https://www.birdlife.org/species/malabar-pied-hornbill/',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf'
    ]
},

{
    'name': 'Malabar Whistling Thrush',
    'scientific': 'Myophonus horsfieldii',
    'description': 'The Malabar Whistling Thrush is a large, striking thrush native to the forests and hills of peninsular India. Its plumage appears almost entirely black from a distance, but close observation reveals brilliant metallic-blue markings on the forehead, shoulders, wings and body. The male is especially glossy, with blue scaling across the back and underparts, while the female is generally somewhat duller. Its powerful dark bill and legs suit its habit of searching for food among rocks, leaf litter and damp ground. It is commonly associated with shaded streams, forested valleys and rocky watercourses, although it also occurs in plantations and wooded gardens. Its diet includes insects, worms, small crustaceans and other invertebrates, as well as some small vertebrate prey. The species is famous for its remarkably clear whistling song, often heard around dawn and sometimes resembling a human whistle. This unusual vocalisation has earned it the local nickname “Whistling Schoolboy”.',
    'image': 'MalabarWhistlingThrush1.jpg',
    'quick_facts': {
        'family': 'Muscicapidae',
        'size': 'Approximately 25–30 cm in length.',
        'weight': 'Approximately 101–130 g.',
        'wingspan': 'Approximately 38–42 cm.',
        'diet': 'Insects, earthworms, snails, crabs, small crustaceans and occasionally small vertebrates.',
        'habitat': 'Shaded forest streams, rocky riverbanks, evergreen and moist deciduous forests, plantations and wooded hillsides.',
        'behaviour': 'Usually solitary or found in pairs; often searches among rocks, damp soil and leaf litter near streams.',
        'activity': 'Mainly diurnal, with particularly noticeable calling activity around dawn.',
        'nesting': 'A cup-shaped nest made from moss, roots, leaves and other plant material, usually placed on a ledge, bank or sheltered location near water.',
        'breeding_season': 'Generally March–December, with regional variation and a tendency to breed during the wetter months.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A clear, loud and melodious series of whistles, often delivered at dawn; also produces sharp alarm notes.',
        'lifespan': 'A published mean longevity estimate is approximately 4.3 years; exceptional recorded longevity is higher.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Resident in the Western Ghats and associated hills of peninsular India, including suitable forested areas in Kerala.'
    },
    'similar_birds': 'The Blue Whistling Thrush is larger and has a more extensive blue appearance, with conspicuous blue scaling across much of its body. The Taiwan Whistling Thrush is geographically restricted to Taiwan and has a different plumage pattern. The Javan Whistling Thrush is native to Indonesia and has a different distribution and regional appearance. The Malabar Whistling Thrush is often confused with the Blue Rock Thrush, but the latter has a more slender body and a different pattern of blue and dark plumage. The Indian Blackbird is generally smaller and lacks the Malabar Whistling Thrush’s extensive metallic-blue markings. The White-capped Water Redstart is much smaller, with a conspicuous white cap and chestnut underparts. The Malabar Whistling Thrush is best recognised by its large size, dark plumage with brilliant blue scaling, association with rocky streams and distinctive whistling song.',
    'sources': [
        'https://www.oiseaux.net/en/oiseaux/malabar.whistling.thrush.html',
        'https://india.wildlifeofeverywhere.com/species/malabar-whistling-thrush',
        'https://stateofindiasbirds.in/species/kl-orhthr1'
    ]
},

{
    'name': 'Masked Lapwing',
    'scientific': 'Vanellus miles',
    'description': 'The Masked Lapwing is a large, conspicuous Australian wader, easily recognised by its yellow facial wattles and loud, penetrating calls. It has a grey-brown back, white underparts and a black crown, face and chest markings. Its most distinctive feature is the pair of bright yellow fleshy wattles extending from either side of the face. The legs are long and reddish, and the wings are broad and rounded, with dark markings that become particularly noticeable in flight. A sharp spur on each wing gives the species its alternative name, Spur-winged Plover. It usually feeds on open ground, searching for insects, worms and other small invertebrates. Masked Lapwings are famously defensive around their nests and young, sometimes swooping at people or animals that approach too closely. They commonly nest on open ground, including lawns, sports fields and other surprisingly exposed locations.',
    'image': 'MaskedLapwing1.jpg',
    'quick_facts': {
        'family': 'Charadriidae',
        'size': 'Approximately 30–38 cm in length.',
        'weight': 'Approximately 230–440 g.',
        'wingspan': 'Approximately 75–85 cm.',
        'diet': 'Insects, earthworms, spiders, small crustaceans and other ground-dwelling invertebrates.',
        'habitat': 'Grassland, farmland, wetlands, beaches, mudflats, open parks and suburban lawns.',
        'behaviour': 'Usually found in pairs or small groups; strongly defends its nest and young from potential threats.',
        'activity': 'Diurnal.',
        'nesting': 'A shallow scrape on open ground, sometimes lined with small stones, grass or other material.',
        'breeding_season': 'Generally November–May in many parts of Australia, with regional variation.',
        'clutch_size': 'Usually 3–4 eggs.',
        'call': 'A loud, piercing series of repeated alarm calls, often given when people or predators approach the nest.',
        'lifespan': 'A reliable average wild lifespan is not firmly established; long-lived individuals have been recorded.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Common across much of Australia, including Tasmania and parts of New Guinea, especially in open grassland and near wetlands.'
    },
    'similar_birds': 'The Banded Lapwing is smaller and has a more obvious dark breast band, while lacking the Masked Lapwing’s large yellow facial wattles. The Spur-winged Lapwing of Africa is a different species and has a different facial pattern. The Northern Lapwing has a long, thin crest and lacks the yellow facial wattles. The Red-wattled Lapwing is an Asian species with red facial wattles and a different black-and-white head pattern. The Blacksmith Lapwing has a striking black-and-white pattern and lacks the Masked Lapwing’s yellow wattles. The Pacific Golden Plover is smaller and has a different seasonal plumage pattern, with no prominent facial wattles. The Masked Lapwing is readily recognised by its large size, yellow wattles, reddish legs, black facial markings and strong defensive behaviour around its nest.',
    'sources': [
        'https://australian.museum/learn/animals/birds/masked-lapwing/',
        'https://absa.asn.au/wp-content/uploads/2016/12/Masked-Lapwing.pdf',
        'https://www.nzbirdsonline.org.nz/assets/95597/1725852925-243_spur-winged-20plover.pdf',
        'https://www.wildlife.vic.gov.au/__data/assets/pdf_file/0028/671239/Part-B-Birds-Chapter-3.pdf'
    ]
},

{
    'name': 'Noisy Miner',
    'scientific': 'Manorina melanocephala',
    'description': 'The Noisy Miner is a highly social Australian honeyeater known for its constant vocal activity and aggressive defence of its territory. It has a grey body, a black crown and cheeks, and a conspicuous yellow bill. A small patch of bare yellow skin behind the eye is another useful identification feature. Its wings are greyish, with subtle olive-green tones, while the underparts are paler and often show fine scalloping. Noisy Miners live in colonies and frequently gather in groups to feed, communicate and drive away potential intruders. They consume nectar, fruit and insects, taking food from flowering trees, shrubs and the ground. Their social behaviour is especially noticeable during territorial disputes, when several birds may mob a much larger bird together. They also practise cooperative breeding: additional birds, usually males, may help the breeding pair feed and raise their young.',
    'image': 'NoisyMiner1.jpg',
    'quick_facts': {
        'family': 'Meliphagidae',
        'size': 'Approximately 24–29 cm in length.',
        'weight': 'Approximately 55–90 g.',
        'wingspan': 'Approximately 36–45 cm.',
        'diet': 'Nectar, fruits, insects, spiders and occasionally small reptiles or amphibians.',
        'habitat': 'Open woodland, eucalyptus forest, parks, gardens and suburban areas.',
        'behaviour': 'Highly social and territorial; lives in colonies and often mob other birds. Groups may contain cooperative helpers.',
        'activity': 'Diurnal.',
        'nesting': 'A cup-shaped nest made from grass, bark and other plant material, usually placed in a tree or shrub.',
        'breeding_season': 'Generally July–December in Australia, although breeding can vary with local conditions.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'A loud, repeated series of piping and chattering notes, including a characteristic “pwee pwee pwee” call.',
        'lifespan': 'Approximately 7–9 years is a published longevity estimate.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Eastern and south-eastern Australia, particularly in open woodland, parks and suburban gardens.'
    },
    'similar_birds': 'The Yellow-throated Miner has a more obvious yellow throat and a different facial pattern, with a less extensive black crown. The Black-eared Miner is much rarer and has darker facial markings and a more restricted distribution in south-eastern Australia. The Common Myna is brown rather than grey, has a yellow eye patch and belongs to the starling family. The Noisy Miner is a native honeyeater, whereas the Common Myna is an introduced starling. The Bell Miner is smaller and has a more olive-green appearance, with a distinctive red eye and red-orange bill. The Little Wattlebird is larger and has a more heavily streaked appearance. The Noisy Miner is most easily identified by its grey body, black crown and cheeks, yellow bill, yellow skin behind the eye and extremely noisy colonial behaviour.',
    'sources': [
        'https://australian.museum/learn/animals/birds/noisy-miner/',
        'https://birdlife.org.au/bird-profiles/noisy-miner/',
        'https://www.wildlife.vic.gov.au/__data/assets/pdf_file/0024/671262/Part-B-Birds-Chapter1.pdf',
        'https://fieldofmar-e.schools.nsw.gov.au/fact-sheets/birds/noisy-miner-fact-sheet',
        'https://www.mdahlem.net/birds/18/noisymin.php'
    ]
},

{
    'name': 'Northern Cardinal',
    'scientific': 'Cardinalis cardinalis',
    'description': 'The Northern Cardinal is a familiar and colourful songbird of North America, especially recognised for the brilliant red plumage of the adult male. Males have a vivid red body, a prominent pointed crest, a thick orange-red bill and a black mask surrounding the bill and throat. Females are quite different in appearance, being mostly warm brown or greyish-brown with reddish highlights on the wings, tail and crest. Both sexes have the same strong conical bill, long tail and distinctive crest. Young birds resemble females but initially have a darker, greyish bill. Northern Cardinals inhabit woodland edges, dense shrubs, gardens and parks, where they often feed close to the ground. Their diet consists mainly of seeds and fruits, although insects become particularly important when feeding young. Pairs frequently remain together throughout the year and communicate using a variety of clear whistles and sharp calls.',
    'image': 'NorthernCardinal1.jpg',
    'quick_facts': {
        'family': 'Cardinalidae',
        'size': 'Approximately 21–23 cm in length.',
        'weight': 'Approximately 42–48 g.',
        'wingspan': 'Approximately 25–31 cm.',
        'diet': 'Seeds, grains, berries, fruits, insects and other small invertebrates.',
        'habitat': 'Woodland edges, dense shrubs, thickets, gardens, parks and suburban areas.',
        'behaviour': 'Usually seen in pairs or small groups; often feeds on the ground or among dense vegetation.',
        'activity': 'Diurnal.',
        'nesting': 'A cup-shaped nest made from twigs, grasses, leaves and other plant material, usually concealed in a shrub or small tree.',
        'breeding_season': 'Generally March–September in much of its range, with regional variation.',
        'clutch_size': 'Usually 2–5 eggs.',
        'call': 'A varied series of clear whistles, including repeated phrases often described as “cheer-cheer-cheer” and sharp metallic chips.',
        'lifespan': 'Approximately 3 years is a commonly reported average life expectancy; some wild individuals live considerably longer.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Eastern and central North America, extending into parts of the south-western United States and Mexico.'
    },
    'similar_birds': 'The Pyrrhuloxia is a close relative found in the south-western United States and Mexico; it has a curved yellow bill and a more greyish body. The Vermilion Cardinal of South America has a red crest and red plumage but a different facial pattern and distribution. The Scarlet Tanager is smaller and has a different bill shape, without the Northern Cardinal’s prominent crest. The Summer Tanager has a more uniformly red body but lacks the cardinal’s black facial mask and prominent crest. The House Finch has a smaller, less powerful bill and lacks the cardinal’s crest. The Purple Finch has a more streaked appearance and a different body shape. The Northern Cardinal is distinguished by its heavy orange-red bill, pointed crest, long tail and the striking difference between the brilliant red male and the warm brown female.',
    'sources': [
        'https://www.allaboutbirds.org/guide/Northern_Cardinal/id',
        'https://www.allaboutbirds.org/guide/Northern_cardinal/lifehistory',
        'https://animaldiversity.org/accounts/Cardinalis_cardinalis/'
    ]
},

{
    'name': 'Northern Hawk-Owl',
    'scientific': 'Surnia ulula',
    'description': 'The Northern Hawk-Owl is a distinctive owl of the boreal forests of northern Europe, Asia and North America. Unlike most owls, it has a long tail, relatively pointed wings and a habit of hunting during daylight. Its appearance is somewhat hawk-like, although its round head, yellow eyes and facial markings clearly identify it as an owl. The upperparts are dark brown with white spots, while the breast and belly are pale and crossed by narrow brown bars. Its facial disc is relatively small and framed by dark markings, and it has no prominent ear tufts. Northern Hawk-Owls often perch conspicuously near forest clearings, where they scan the surrounding ground for prey. They feed mainly on rodents and other small mammals, although birds may also be taken. Their ability to hunt in daylight makes them an unusual member of the owl family.',
    'image': 'NorthernHawk-Owl1.jpg',
    'quick_facts': {
        'family': 'Strigidae',
        'size': 'Approximately 36–46 cm in length.',
        'weight': 'Approximately 344–349 g in the Animal Diversity Web reference sample.',
        'wingspan': 'Approximately 79–89 cm.',
        'diet': 'Mainly voles and other small mammals; also lemmings, squirrels, small birds and occasionally other vertebrates.',
        'habitat': 'Boreal coniferous forest, forest edges, clearings and open woodland in northern regions.',
        'behaviour': 'Usually solitary; often hunts from exposed perches and makes swift, hawk-like flights after prey.',
        'activity': 'Primarily diurnal, although it may also hunt at other times.',
        'nesting': 'Nests in tree cavities, old woodpecker holes, abandoned nests or occasionally on sheltered ledges.',
        'breeding_season': 'Generally March–June, depending on latitude and local conditions.',
        'clutch_size': 'Usually 3–13 eggs, with clutch size strongly influenced by food availability.',
        'call': 'A series of clear, repeated whistles and other short calls; vocal activity increases around the breeding season.',
        'lifespan': 'A wild lifespan of around 10 years has been recorded in published natural-history accounts.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Boreal regions of northern North America, Scandinavia, Russia and northern Asia.'
    },
    'similar_birds': 'The Northern Pygmy-Owl is much smaller and has a more rounded body, shorter tail and prominent false eye-spots on the back of its head. The Boreal Owl has a much larger facial disc and a shorter tail, giving it a more conventional owl-like appearance. The Great Grey Owl is far larger and has an enormous facial disc with concentric rings. The Short-eared Owl has a different facial pattern and is more associated with open grassland and marshes. The Eurasian Pygmy Owl is much smaller and has a rounded head and short tail. The Eurasian Hawk-Owl is another name sometimes encountered for the Northern Hawk-Owl, not a separate species. The Northern Hawk-Owl is most easily distinguished by its long tail, small facial disc, yellow eyes, barred underparts and conspicuous daytime hunting behaviour.',
    'sources': [
        'https://www.allaboutbirds.org/guide/Northern_Hawk_Owl/overview',
        'https://www.animaldiversity.org/accounts/Surnia_ulula/',
        'https://natureworks.nhpbs.org/animals/northern-hawk-owl/'
    ]
},

{
    'name': 'Northern Lapwing',
    'scientific': 'Vanellus vanellus',
    'description': 'The Northern Lapwing is a medium-sized wader of open farmland, wet grassland and wetlands across Europe and Asia. It has a distinctive long, narrow crest that curls upwards from the back of the head. The upperparts are dark green with an iridescent purple sheen, while the face and underparts show a contrasting mixture of black and white. Its broad, rounded wings are particularly noticeable in flight, where the bird performs dramatic twisting and tumbling displays. The sexes are similar, although males usually have a longer crest and more sharply defined facial markings. Northern Lapwings feed mainly on earthworms, insects and other small invertebrates, which they collect from the ground. They often gather in large flocks outside the breeding season, especially on wet fields and exposed mudflats. Their distinctive calls and aerial displays have made them familiar birds of European countryside.',
    'image': 'NorthernLapwing1.jpg',
    'quick_facts': {
        'family': 'Charadriidae',
        'size': 'Approximately 28–31 cm in length.',
        'weight': 'Approximately 128–330 g; adult birds in the BTO sample averaged about 250 g.',
        'wingspan': 'Approximately 82–87 cm.',
        'diet': 'Earthworms, insects, insect larvae, spiders, small molluscs and other soil invertebrates.',
        'habitat': 'Wet grassland, marshes, damp farmland, pastures, fallow fields and coastal mudflats.',
        'behaviour': 'Often gathers in flocks outside the breeding season; performs distinctive tumbling display flights during courtship.',
        'activity': 'Diurnal, with some feeding activity at night during migration or under suitable conditions.',
        'nesting': 'A shallow scrape on the ground, often in short vegetation or open farmland.',
        'breeding_season': 'Generally April–July across much of its temperate breeding range.',
        'clutch_size': 'Usually 4 eggs.',
        'call': 'A loud, nasal “pee-wit” call, often repeated during display flights and when alarmed.',
        'lifespan': 'A typical life expectancy of approximately 4 years is reported in some regional references; individual birds can live much longer.',
        'conservation_status': 'Near Threatened (IUCN).',
        'where_to_find': 'Breeds across much of Europe and temperate Asia; many populations migrate south in winter, reaching parts of South Asia.'
    },
    'similar_birds': 'The Red-wattled Lapwing is an Asian species with a red facial wattle and a different black-and-white head pattern. The Yellow-wattled Lapwing is smaller and has yellow facial wattles, with a brown breast band. The Grey-headed Lapwing has a grey head and a different black-and-white wing pattern. The Sociable Lapwing is generally more slender and has a different facial pattern, particularly in breeding plumage. The Blacksmith Lapwing is African and has a sharply contrasting black-and-white appearance without the Northern Lapwing’s long crest. The European Golden Plover has golden and dark upperparts and lacks the Northern Lapwing’s long crest and broad, rounded wings. The Northern Lapwing is best identified by its long curled crest, glossy green upperparts, black-and-white facial pattern and broad wings.',
    'sources': [
        'https://www.bto.org/learn/about-birds/birdfacts/lapwing',
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf',
        'https://animaldiversity.org/accounts/Vanellus_vanellus/',
        'https://birdivi.com/birds/northern-lapwing/'
    ]
},

{
    'name': 'Orange-headed Thrush',
    'scientific': 'Geokichla citrina',
    'description': 'The Orange-headed Thrush is a colourful forest bird found across parts of South and South-East Asia. Adult males have a striking orange head and underparts, contrasting with a greyish-blue or slate-coloured back and wings. The throat is generally pale, and the face may show darker markings around the ear coverts. Females are usually duller, with olive-brown or greenish-brown upperparts rather than the male’s blue-grey mantle. Juveniles are more heavily patterned, with brown upperparts and pale streaks that gradually disappear as they mature. The species usually stays close to the forest floor, where it searches among fallen leaves and damp vegetation for insects, earthworms and other invertebrates. It also eats berries and small fruits. Orange-headed Thrushes are often shy and secretive, although males may sing from a concealed or moderately exposed perch, particularly during the breeding season.',
    'image': 'Orange-HeadedThrush1.jpg',
    'quick_facts': {
        'family': 'Turdidae',
        'size': 'Approximately 20–23 cm in length.',
        'weight': 'Approximately 47–67 g.',
        'wingspan': 'Approximately 35–40 cm.',
        'diet': 'Insects, earthworms, termites, snails, spiders, other small invertebrates, berries and fruits.',
        'habitat': 'Evergreen and semi-evergreen forest, moist deciduous woodland, bamboo thickets, plantations and shaded gardens.',
        'behaviour': 'Usually solitary or found in pairs; forages quietly on the forest floor among leaf litter and low vegetation.',
        'activity': 'Mainly diurnal, with particularly noticeable activity and song around dawn and dusk.',
        'nesting': 'A broad, shallow cup of twigs, roots, moss and other plant material, usually placed in a shrub, small tree or bamboo.',
        'breeding_season': 'Generally May–September in parts of India, although the timing varies geographically.',
        'clutch_size': 'Usually 3–4 eggs; occasionally 5.',
        'call': 'A rich, melodious series of flute-like whistles; alarm calls include short, sharp notes.',
        'lifespan': 'A dependable average wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern (IUCN).',
        'where_to_find': 'Resident or locally moving across much of India, including the Western Ghats, where it inhabits shaded forest and plantation habitats.'
    },
    'similar_birds': 'The Orange-headed Ground Thrush is a different species and has a different pattern of orange and brown plumage, with a more heavily patterned appearance. The Indian Blackbird is larger and has a much darker overall appearance, with a yellow bill in adult males. The Blue Whistling Thrush is considerably larger and has more extensive blue scaling across its body. The Indian Thrush has a different head pattern and generally less vivid orange plumage. The Chestnut Thrush has chestnut-brown upperparts rather than the Orange-headed Thrush’s distinctive orange head and underparts. The White-collared Blackbird is larger and has a conspicuous pale collar and darker body. The Orange-headed Thrush is best identified by its orange head and underparts, contrasting upperparts, pale throat and habit of feeding quietly on the forest floor.',
    'sources': [
        'https://www.birdfact.com/birds/orange-headed-thrush',
        'https://stateofindiasbirds.in/species/kl-orhthr1',
        'https://static.thainationalparks.com/species/orange-headed-thrush',
        'https://www.featherbase.info/en/species/geokichla/citrina'
    ]
},
{
    'name': 'Oriental Darter',
    'scientific': 'Anhinga melanogaster',
    'description': 'The Oriental Darter is a large, long-necked waterbird found across South and Southeast Asia. It has a slender, snake-like neck, a long pointed bill, a narrow head and a particularly long tail. Its body is mainly dark, with silvery-white streaks and markings along the upperwing feathers; males generally have darker plumage than females. It swims with most of its body submerged, leaving its head and neck visible above the water, which explains its alternative name, the Snakebird. It catches fish underwater by thrusting its sharp bill forward and then brings its prey to the surface before swallowing it. Because its feathers are not completely waterproof, it frequently perches with its wings spread to dry. It inhabits freshwater lakes, rivers, reservoirs, marshes and other wetlands, often where trees are available for roosting and nesting.',
    'image': 'OrientalDarter1.jpg',
    'quick_facts': {
        'family': 'Anhingidae',
        'size': '85–97 cm',
        'weight': '1,000–1,800 g',
        'wingspan': '115–128 cm',
        'diet': 'Mainly fish, with occasional aquatic invertebrates and amphibians',
        'habitat': 'Freshwater lakes, rivers, marshes, reservoirs and wooded wetlands',
        'behaviour': 'An expert underwater hunter that swims with its body submerged and often spreads its wings to dry after fishing.',
        'activity': 'Diurnal',
        'nesting': 'Builds a platform of sticks and leaves in trees, commonly overhanging water; often nests in colonies.',
        'breeding_season': 'Varies geographically and with monsoon conditions; often during periods of high water and plentiful fish.',
        'clutch_size': '3–6 eggs',
        'call': 'Usually quiet; gives low croaks, grunts and harsh calls around nesting colonies.',
        'lifespan': 'Approximately 8–12 years in the wild',
        'conservation_status': 'Near Threatened',
        'where_to_find': 'Large freshwater wetlands, lakes, reservoirs and slow-moving rivers across India and much of South and Southeast Asia.'
    },
    'similar_birds': 'The Oriental Darter is often confused with cormorants because both birds dive for fish and frequently perch near water. However, the darter has a much longer and thinner neck, giving it a distinctive snake-like appearance. Its bill is long, straight and sharply pointed, whereas cormorants generally have a more noticeably hooked bill. When swimming, the darter usually keeps most of its body below the surface, while more of a cormorant’s body remains visible. The Indian Cormorant has a shorter neck and a more compact appearance, with a distinctly hooked bill. The Little Cormorant is considerably smaller and has a shorter tail and neck. The Oriental Darter’s habit of drying its wings in a spread-wing posture is shared with cormorants, so this behaviour alone should not be used for identification.',
    'sources': [
        'https://datazone.birdlife.org/species/factsheet/oriental-darter-anhinga-melanogaster',
        'https://animaldiversity.org/accounts/Anhinga_melanogaster/',
        'https://www.wildlifeofborneo.com/species/oriental-darter'
    ]
},

{
    'name': 'Oriental Magpie-Robin',
    'scientific': 'Copsychus saularis',
    'description': 'The Oriental Magpie-Robin is a familiar and highly vocal songbird across the Indian subcontinent and much of Southeast Asia. It has a relatively upright posture, a slender body, a long tail and a strong, pointed bill. Adult males are strikingly patterned, with glossy black upperparts and breast, a white belly and a conspicuous white wing patch. Females resemble males but have greyish rather than glossy black upperparts, making them less sharply contrasting. Juveniles are browner and more mottled, with a less sharply defined pattern. The species commonly feeds on the ground, hopping between patches of vegetation while searching for insects and other small invertebrates. It also visits gardens, parks, woodland edges and cultivated areas, where it often sings from exposed branches, rooftops and other elevated perches. Its varied and melodious song is one of its most recognisable features.',
    'image': 'OrientalMagpie-Robin1.jpg',
    'quick_facts': {
        'family': 'Muscicapidae',
        'size': '19–21 cm',
        'weight': '20–30 g',
        'wingspan': 'Approximately 25–30 cm',
        'diet': 'Insects, spiders, worms and other small invertebrates; occasionally small fruits.',
        'habitat': 'Gardens, parks, forest edges, scrub, plantations, mangroves and open wooded areas',
        'behaviour': 'Frequently hops on the ground while foraging and raises or flicks its long tail. Males are territorial and sing conspicuously.',
        'activity': 'Diurnal',
        'nesting': 'Nests in holes and cavities in trees, walls, buildings and other suitable sheltered locations.',
        'breeding_season': 'Generally spring and summer in much of its range, with local variation.',
        'clutch_size': '3–5 eggs',
        'call': 'A rich, varied and melodious song, accompanied by sharp whistles, chatters and alarm calls.',
        'lifespan': 'Approximately 5–10 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Gardens, parks, village compounds, forest edges and wooded neighbourhoods throughout India.'
    },
    'similar_birds': 'The Oriental Magpie-Robin can be confused with the White-rumped Shama, another black-and-white songbird with a long tail. The Shama, however, has rich chestnut or rufous underparts and a conspicuous white rump, whereas the Magpie-Robin has a white belly and lacks that white rump. The male Oriental Magpie-Robin has a broad white wing patch that is particularly noticeable when it flies. The Indian Robin is smaller and has a different pattern, with the male usually showing chestnut on the lower belly and vent. The Black Redstart is generally slimmer and has a more pronounced reddish tail, especially in the male. The Pied Bushchat is also black and white, but it is shorter-tailed and has a more compact shape. The Magpie-Robin’s upright stance, long tail, contrasting wing patch and rich song together make identification much easier.',
    'sources': [
        'https://datazone.birdlife.org/species/factsheet/oriental-magpie-robin-copsychus-saularis',
        'https://singaporebirds.com/species/oriental-magpie-robin',
        'https://www.nparks.gov.sg/-/media/nparks-real-content/about-us/publications/garden_bird_watch_lowres.pdf'
    ]
},

{
    'name': 'Oriental Skylark',
    'scientific': 'Alauda gulgula',
    'description': 'The Oriental Skylark is a small, ground-dwelling lark found across much of South and Southeast Asia. Its plumage is predominantly sandy brown, buff and dark brown, with streaking across the upperparts and breast that provides excellent camouflage in dry grassland. It has a relatively short, strong bill, a pale eyebrow and a rather compact body. Its hind claw is relatively long, as is typical of larks, and helps distinguish it from many other small ground-feeding birds. It is usually encountered walking or running through grass rather than perching in trees. During the breeding season, the male performs an impressive song flight, rising into the air while delivering a prolonged, musical series of notes. It inhabits open grasslands, agricultural fields, scrubby plains and other relatively open landscapes, where it feeds on seeds and small invertebrates.',
    'image': 'OrientalSkylark1.jpg',
    'quick_facts': {
        'family': 'Alaudidae',
        'size': '13–16 cm',
        'weight': '20–30 g',
        'wingspan': 'Approximately 27–30 cm',
        'diet': 'Seeds, grass shoots, insects and other small invertebrates',
        'habitat': 'Grasslands, agricultural fields, open scrub, plains and lightly vegetated ground',
        'behaviour': 'Usually feeds on the ground and may sing while performing a high, sustained song flight.',
        'activity': 'Diurnal',
        'nesting': 'Builds a small cup-shaped nest on the ground, usually concealed among grass or other low vegetation.',
        'breeding_season': 'Varies with region and rainfall; often associated with the local wet or warm season.',
        'clutch_size': '2–4 eggs',
        'call': 'A varied, musical series of chirps and trills; males give prolonged songs during display flights.',
        'lifespan': 'Approximately 3–5 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Open grassland, fallow fields, agricultural land and grassy plains across India.'
    },
    'similar_birds': 'The Oriental Skylark can be confused with other small, streaked birds that feed on open ground. The Eurasian Skylark is generally larger and has different wing and tail proportions, although separating the two can require careful examination. The Oriental Skylark has a shorter projection of the fifth primary beyond the wingtip than the Eurasian Skylark, a useful feature in close comparison. The Ashy-crowned Sparrow-Lark has a more distinctive head pattern, and adult males show a striking black-and-white facial design. The Indian Bush Lark is another similar species, but it often has a more strongly patterned face and different underpart markings. Pipits can also look similar at a distance, but they usually have slimmer bodies, longer tails and a more obvious habit of bobbing their tails. The skylark’s characteristic song flight is a particularly useful behavioural clue.',
    'sources': [
        'https://britishbirds.co.uk/sites/default/files/pdf-store/V79_N04_P186_197_A037.pdf',
        'https://ebird.org/species/orisky1',
        'https://www.iucnredlist.org/'
    ]
},

{
    'name': 'Oriental Turtle Dove',
    'scientific': 'Streptopelia orientalis',
    'description': 'The Oriental Turtle Dove is a medium-sized dove with a distinctive scaled appearance on its upperparts. Its back and wing coverts are patterned with dark feathers edged in warm rufous, buff or pale brown, creating a striking scaly effect. The head and underparts are generally greyish-brown to pinkish-brown, while the sides of the neck show a conspicuous black-and-white striped patch. It has a relatively long tail, a small dark bill and reddish legs. The species occurs across a broad range of Asia, including the Himalayas, northeastern India and parts of the Indian peninsula, with some populations undertaking seasonal movements. It feeds mainly on seeds and grains, often foraging on the ground in fields, woodland clearings and other open areas. Its flight is strong and direct, and its low, repeated cooing call is typical of many members of the dove family.',
    'image': 'OrientalTurtleDove1.jpg',
    'quick_facts': {
        'family': 'Columbidae',
        'size': '32–35 cm',
        'weight': '150–250 g',
        'wingspan': 'Approximately 47–55 cm',
        'diet': 'Seeds, grains, berries and other plant material',
        'habitat': 'Woodland, forest edges, scrub, cultivated fields, gardens and open country',
        'behaviour': 'Usually feeds on the ground, often singly or in small groups; may gather at feeding and drinking sites.',
        'activity': 'Diurnal',
        'nesting': 'Builds a loose platform of twigs in trees or shrubs.',
        'breeding_season': 'Varies across its extensive range; breeding often occurs during warmer or wetter periods.',
        'clutch_size': 'Usually 2 eggs',
        'call': 'A repeated, low and rhythmic series of cooing notes.',
        'lifespan': 'Approximately 5–10 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Wooded foothills, forest edges, agricultural landscapes and open woodland in parts of northern and northeastern India.'
    },
    'similar_birds': 'The Oriental Turtle Dove may be confused with the Eurasian Collared Dove, but the latter has a much plainer, pale greyish-buff appearance and a narrow black collar on the back of its neck. The Spotted Dove has a distinctive black patch covered in white spots on the sides of its neck, rather than the Oriental Turtle Dove’s striped black-and-white pattern. The Laughing Dove is smaller and has a more pinkish-brown body with a finely spotted neck patch. The Red Collared Dove has a more uniform reddish-brown body and a different collar pattern. The European Turtle Dove is similar in overall pattern but is generally smaller and slimmer, with more delicate markings. The Oriental Turtle Dove’s bold, rufous-edged wing feathers create a particularly noticeable scaled pattern. Its size, neck markings and upperwing pattern are therefore useful features to examine together.',
    'sources': [
        'https://www.audubon.org/field-guide/bird/oriental-turtle-dove',
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf',
        'https://ebird.org/species/ortdov1'
    ]
},

{
    'name': 'Oriental White-eye',
    'scientific': 'Zosterops palpebrosus',
    'description': 'The Oriental White-eye is a tiny, active songbird recognised by its conspicuous white ring of feathers surrounding each eye. Its upperparts are generally olive-green, while the throat and vent are yellow, and the belly is usually paler. The bill is short and pointed, and the legs are relatively strong for a bird of its size. It is highly social and is often seen moving rapidly through foliage in small, noisy flocks. It feeds on insects, nectar and small fruits, using its slender bill to investigate flowers and leaves. Its small size and quick movements can make it difficult to observe for long, but its bright eye-ring is usually unmistakable at close range. It occurs in a wide variety of wooded habitats, including gardens, plantations, scrub, forest edges and hill forests.',
    'image': 'OrientalWhite-Eye1.jpg',
    'quick_facts': {
        'family': 'Zosteropidae',
        'size': '8–10 cm',
        'weight': '7–12 g',
        'wingspan': 'Approximately 14–17 cm',
        'diet': 'Small insects, nectar, berries and other soft fruits',
        'habitat': 'Gardens, woodland, forest edges, scrub, plantations and hill forests',
        'behaviour': 'Highly active and sociable; usually forages in small flocks, moving quickly through foliage.',
        'activity': 'Diurnal',
        'nesting': 'Builds a small, neat cup-shaped nest suspended from a fork in a shrub or small tree.',
        'breeding_season': 'Varies by region; often during spring and the monsoon period in parts of India.',
        'clutch_size': '2–4 eggs',
        'call': 'High-pitched, thin whistles, chirps and rapid twittering notes.',
        'lifespan': 'Approximately 5–8 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Gardens, parks, wooded neighbourhoods, scrub and forest edges throughout much of India.'
    },
    'similar_birds': 'The Oriental White-eye is most easily recognised by its bold white eye-ring, but several small greenish birds may look similar in foliage. The Indian Yellow Tit has a more obvious black-and-yellow head pattern and lacks the white orbital ring. The Common Tailorbird is often similarly active in shrubs, but it has a longer tail and a more noticeable rusty crown in many plumages. The Yellow-browed Bulbul is much larger and has a different facial pattern, including a yellow eyebrow rather than a complete white eye-ring. The Tickell’s Leaf Warbler is smaller and more subdued, with wing bars and no complete white ring around the eye. The White-bellied Erpornis has a more substantial body and a different head pattern. The Oriental White-eye’s tiny size, olive-green plumage, yellow throat and unmistakable white eye-ring should be considered together when identifying it.',
    'sources': [
        'https://pahar.in/pahar/Books%20and%20Articles/Indian%20Subcontinent/1999%20Handbook%20of%20Birds%20of%20India%20and%20Pakistan%20Vol%2010%20by%20Ali%20and%20Ripley%20s.pdf',
        'https://ebird.org/species/oriwhi1',
        'https://www.iucnredlist.org/'
    ]
},

{
    'name': 'Pacific Black Duck',
    'scientific': 'Anas superciliosa',
    'description': 'The Pacific Black Duck is a medium-sized dabbling duck found across Australia, New Zealand and several Pacific islands. It has a dark brown body with buff and brown markings, a pale face crossed by dark stripes and a distinctive dark crown. Its bill is greyish and its legs are generally dull olive or grey. Although its name suggests that the entire bird is black, its plumage is actually patterned and intricately mottled. It frequents a wide range of aquatic habitats, from freshwater lakes and ponds to estuaries, tidal mudflats and farm dams. It feeds by dabbling at the water surface, upending in shallow water and searching among aquatic vegetation for food. Its diet includes seeds, aquatic plants, insects, molluscs and crustaceans. It is adaptable and can occur in both natural wetlands and human-modified water bodies.',
    'image': 'PacificBlackDuck1.jpg',
    'quick_facts': {
        'family': 'Anatidae',
        'size': '50–60 cm',
        'weight': '600–1,400 g',
        'wingspan': 'Approximately 80–100 cm',
        'diet': 'Aquatic plants, seeds, insects, molluscs and crustaceans',
        'habitat': 'Freshwater lakes, ponds, rivers, farm dams, estuaries and tidal mudflats',
        'behaviour': 'Feeds by dabbling and upending in shallow water; often gathers in groups.',
        'activity': 'Diurnal',
        'nesting': 'Nests in sheltered vegetation, tree hollows and other protected sites near water.',
        'breeding_season': 'Varies geographically, with breeding often linked to rainfall and local water conditions.',
        'clutch_size': '8–12 eggs',
        'call': 'The female gives a familiar series of loud quacks; males produce softer whistles and other calls.',
        'lifespan': 'Approximately 5–10 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Wetlands, ponds, lakes, reservoirs and estuaries across Australia and the wider Pacific region; not a regular wild species in India.'
    },
    'similar_birds': 'The Pacific Black Duck can be confused with other dark, mottled dabbling ducks. The Mallard is generally more familiar and has a different head pattern, with the male showing a green head and the female a more uniformly mottled brown appearance. The Indian Spot-billed Duck has a more obvious yellow-tipped bill and a different facial pattern, including a pale head and dark eye stripe. The Grey Teal is smaller and more compact, with a different head shape and a more uniform grey-brown appearance. The Northern Pintail is much slimmer, with a longer neck and, in adult males, an elongated central tail. The Eurasian Wigeon has a shorter bill and a different head pattern, particularly in the male. The Pacific Black Duck’s dark crown, pale striped face and heavily mottled body are the most useful features when distinguishing it from other brown ducks.',
    'sources': [
        'https://australian.museum/learn/animals/birds/pacific-black-duck/',
        'https://www.wildlife.vic.gov.au/__data/assets/pdf_file/0028/671239/Part-B-Birds-Chapter-3.pdf',
        'https://www.ari.vic.gov.au/__data/assets/pdf_file/0016/415330/ARI-Technical-Report-294-Ageing-and-sexing-Victorian-native-game-birds-using-plumage-characters.pdf'
    ]
},

{
    'name': 'Painted Stork',
    'scientific': 'Mycteria leucocephala',
    'description': 'The Painted Stork is a large wading bird of South and Southeast Asia, easily recognised by its colourful bill and patterned wings. Its body is mainly white, with black flight feathers and a distinctive band of black-and-white markings across the breast. The tertial feathers are elongated and have a pinkish or rosy appearance, particularly noticeable when the bird is standing. Its long yellow bill curves slightly downwards near the tip, allowing it to search for fish in shallow water. The face is largely bare and yellowish, while the long legs are pink to reddish. Painted Storks often forage in groups, sweeping their partly open bills through the water and snapping them shut when they encounter prey. They inhabit marshes, lakes, reservoirs, flooded fields and rice paddies, and commonly nest in large colonies in trees near wetlands.',
    'image': 'PaintedStork1.jpg',
    'quick_facts': {
        'family': 'Ciconiidae',
        'size': '93–102 cm',
        'weight': '2,000–5,000 g',
        'wingspan': 'Approximately 150–160 cm',
        'diet': 'Fish, frogs, aquatic invertebrates, crustaceans and other small aquatic animals',
        'habitat': 'Marshes, lakes, reservoirs, flooded fields, rice paddies and shallow wetlands',
        'behaviour': 'Often feeds in groups, sweeping its partly open bill through shallow water to detect prey.',
        'activity': 'Diurnal',
        'nesting': 'Builds large stick nests in trees, often in noisy colonies with other waterbirds.',
        'breeding_season': 'Often associated with the monsoon and post-monsoon period, varying with regional rainfall.',
        'clutch_size': '2–5 eggs',
        'call': 'Generally quiet away from colonies; gives grunts, bill-clattering and other harsh sounds at nesting sites.',
        'lifespan': 'Approximately 15–20 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Large wetlands, lakes, reservoirs, marshes and flooded agricultural fields across India.'
    },
    'similar_birds': 'The Painted Stork may be confused with other large storks and wading birds, especially when viewed at a distance. The Asian Openbill is smaller and has a distinctive gap between the upper and lower mandibles when its bill is closed. The Woolly-necked Stork has a dark body and a conspicuous white neck, rather than the Painted Stork’s predominantly white body and patterned wings. The Black-necked Stork is considerably larger and has a striking black-and-white body pattern, with a much heavier bill. The Lesser Adjutant is darker and has a bare head and neck, giving it a very different appearance. The Great Egret is slimmer, has a straight spear-like bill and lacks the Painted Stork’s broad wings and colourful tertial feathers. The Painted Stork’s yellow downcurved bill, black breast band and pinkish wing feathers are its most useful identifying features.',
    'sources': [
        'https://datazone.birdlife.org/species/factsheet/painted-stork-mycteria-leucocephala',
        'https://animaldiversity.org/accounts/Mycteria_leucocephala/',
        'https://watchbirds.org/en/species/painted-stork'
    ]
},

{
    'name': 'Pied Bushchat',
    'scientific': 'Saxicola caprata',
    'description': 'The Pied Bushchat is a small, upright perching bird commonly found in open country across South and Southeast Asia. Adult males are predominantly black, with conspicuous white patches on the lower back and wings. Females are browner and more heavily streaked, with a less sharply contrasting pattern. The species has a short tail, a relatively stout bill and a characteristic habit of sitting on exposed perches such as fence posts, shrubs and grass stems. From these vantage points it watches for insects before dropping to the ground or making a short aerial pursuit. It favours grasslands, agricultural fields, scrub, open woodland and other habitats with scattered low vegetation. Its compact build and conspicuous male plumage make it a familiar bird in many rural landscapes.',
    'image': 'PiedBushchat1.jpg',
    'quick_facts': {
        'family': 'Muscicapidae',
        'size': '13 cm',
        'weight': '14–16 g',
        'wingspan': 'Approximately 19–22 cm',
        'diet': 'Insects and other small invertebrates',
        'habitat': 'Grassland, open scrub, agricultural fields, fallow land and open woodland',
        'behaviour': 'Frequently perches in exposed positions before dropping to the ground or flying after insects.',
        'activity': 'Diurnal',
        'nesting': 'Nests in cavities, holes in banks, walls and other sheltered locations, using grass and other soft material.',
        'breeding_season': 'Varies geographically, often during the warmer and wetter months.',
        'clutch_size': '3–5 eggs',
        'call': 'Short, sharp whistles, clicks, chacks and a variable, rather scratchy song.',
        'lifespan': 'Approximately 3–6 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Open grassland, scrub, farmland, roadside vegetation and dry open country across India.'
    },
    'similar_birds': 'The Pied Bushchat is sometimes confused with other small black-and-white or dark perching birds. The male Oriental Magpie-Robin has a longer tail, a more prominent white wing patch and a much more musical song. The male Indian Robin has chestnut on the lower belly and vent, which is absent from the Pied Bushchat. The male Black Redstart has a reddish-orange tail and often shows a more noticeable habit of tail flicking. The Common Stonechat has a different pattern, with a more prominent pale collar and orange tones on the breast in many plumages. The Siberian Stonechat is generally more richly coloured in the male and has a different head and breast pattern. Female Pied Bushchats are brown and can be particularly difficult to separate from other female chats, so their compact build, habitat and characteristic perch-and-pounce feeding behaviour are useful clues.',
    'sources': [
        'https://watchbirds.org/en/species/pied-bush-chat?pais=PK',
        'https://creaturedata.com/animals/pied-bush-chat',
        'https://ebird.org/species/piebus1'
    ]
},

{
    'name': 'Pied Cuckoo',
    'scientific': 'Clamator jacobinus',
    'description': 'The Pied Cuckoo is a medium-sized, boldly patterned cuckoo found across parts of Africa and South Asia. Its plumage is mainly black and white, with a dark head, back and wings contrasting with pale underparts. It has a slender body, a relatively long graduated tail and a strong, slightly curved bill. Some individuals show a prominent crest, giving the head a more distinctive shape. The species is known for its seasonal movements in parts of India, where its arrival has traditionally been associated with the monsoon. It feeds mainly on insects, including caterpillars and other large invertebrates, which it searches for among foliage and branches. Like several other cuckoos, it is a brood parasite: females lay their eggs in the nests of other bird species rather than building and raising a nest of their own.',
    'image': 'PiedCuckoo1.jpg',
    'quick_facts': {
        'family': 'Cuculidae',
        'size': 'Approximately 33 cm',
        'weight': 'Approximately 50–80 g',
        'wingspan': 'Approximately 45–55 cm',
        'diet': 'Caterpillars, beetles, grasshoppers and other insects',
        'habitat': 'Open woodland, scrub, grassland, cultivated landscapes and forest edges',
        'behaviour': 'Often perches conspicuously and searches foliage for insects; some populations undertake seasonal movements.',
        'activity': 'Diurnal',
        'nesting': 'A brood parasite that lays eggs in the nests of other birds, commonly babblers and related species.',
        'breeding_season': 'Varies by region; in India, breeding is often associated with the monsoon season.',
        'clutch_size': 'Usually 1 egg per host nest',
        'call': 'A distinctive series of whistles and repeated, ringing notes.',
        'lifespan': 'Approximately 5–10 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Open country, scrub, woodland edges and agricultural landscapes across much of India, especially during the monsoon.'
    },
    'similar_birds': 'The Pied Cuckoo can be confused with other black-and-white cuckoos, especially when it is flying. The Jacobin Cuckoo is another name commonly used for this same species, rather than a separate bird. The Asian Koel is much larger and has a very different appearance, with a long tail and mostly dark plumage in the male. The Common Hawk-Cuckoo is brown and barred rather than boldly black and white. The Indian Cuckoo is also more uniformly greyish and lacks the Pied Cuckoo’s striking contrast. The Black Drongo has a deeply forked tail and a more compact body, and it is not a brood-parasitic cuckoo. The Pied Cuckoo’s black-and-white plumage, long tail, cuckoo-like shape and distinctive calls help separate it from these species.',
    'sources': [
        'https://avibase.bsc-eoc.org/species.jsp?avibaseid=0340EB1D0AA6C45B&lang=EN',
        'https://ebird.org/species/jaccuc1',
        'https://www.iucnredlist.org/'
    ]
},

{
    'name': 'Pied Currawong',
    'scientific': 'Strepera graculina',
    'description': 'The Pied Currawong is a large, intelligent and adaptable songbird native to eastern Australia. Its plumage is predominantly glossy black, with small white patches on the wings, a white rump and white markings beneath the tail. The eyes are a striking yellow, and the bill is strong and slightly hooked. It has a long tail and a powerful build, making it considerably larger than many familiar garden birds. Pied Currawongs inhabit forests, woodlands, parks, gardens and suburban areas, often becoming especially conspicuous when calling from tall trees. Their diet is varied and includes insects, fruits, seeds, small vertebrates and eggs. They are known for their rich, ringing calls, which can carry over long distances, and they frequently forage both in trees and on the ground.',
    'image': 'PiedCurrawong1.jpg',
    'quick_facts': {
        'family': 'Artamidae',
        'size': '44–51 cm',
        'weight': '240–385 g',
        'wingspan': '55–67 cm',
        'diet': 'Insects, fruits, seeds, small vertebrates, eggs and carrion',
        'habitat': 'Eucalypt forests, rainforests, woodlands, parks, gardens and suburban areas',
        'behaviour': 'An adaptable and opportunistic feeder that forages in trees and on the ground; often gathers in groups.',
        'activity': 'Diurnal',
        'nesting': 'Builds a large, deep stick nest high in a tree, usually lined with softer material.',
        'breeding_season': 'Generally spring and early summer in Australia.',
        'clutch_size': '2–4 eggs',
        'call': 'A loud, clear and ringing series of whistles, often described as musical or bell-like.',
        'lifespan': 'Approximately 10–15 years in the wild',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Forests, woodland reserves, parks and suburban gardens across eastern Australia.'
    },
    'similar_birds': 'The Pied Currawong is often confused with the Australian Magpie because both are large black-and-white birds. However, the Australian Magpie has a more sharply contrasting pattern of white on the back and shoulders, while the Pied Currawong is mostly black with smaller white patches. The Pied Currawong also has a bright yellow eye, whereas the Australian Magpie has a reddish-brown eye. The Grey Currawong is generally greyer and has a different distribution, occurring mainly in southern and western parts of Australia. The Black Currawong is almost entirely black and is restricted to Tasmania and nearby islands. The Australian Raven is also large and dark, but it lacks the Pied Currawong’s white tail markings and has a different bill and throat-feather structure. The Pied Currawong’s yellow eye, mostly black plumage and white markings beneath the tail are particularly useful identification features.',
    'sources': [
        'https://australian.museum/learn/animals/birds/pied-currawong/',
        'https://absa.asn.au/wp-content/uploads/2015/07/Pied-Currawong-2.pdf',
        'https://fieldofmar-e.schools.nsw.gov.au/fact-sheets/birds/pied-currawong-fact-sheet'
    ]
},
{
    'name': 'Pied Kingfisher',
    'scientific': 'Ceryle rudis',
    'description': 'The Pied Kingfisher is a striking black-and-white kingfisher found across Africa and much of southern Asia. Its large head, long dagger-shaped bill and compact body give it a powerful appearance despite its relatively modest size. The upperparts are white, patterned with black spots and markings, while the head has a dark crest and bold facial stripes. Adult males usually have two black breast bands; females generally have one complete band and a second that is broken or incomplete. It is particularly famous for hovering above water before plunging down to seize fish, a hunting technique that makes it unusually conspicuous among kingfishers. It also hunts from exposed branches, posts and wires, especially when the water is too rough for hovering. Rivers, lakes, reservoirs, estuaries and coastal lagoons all provide suitable feeding habitat.',
    'image': 'PiedKingfisher1.jpg',
    'quick_facts': {
        'family': 'Alcedinidae',
        'size': '25–29 cm',
        'weight': '70–100 g',
        'wingspan': 'A dependable wingspan range was not established in the sources consulted; published wing-length measurements are not wingspan.',
        'diet': 'Mainly fish, with aquatic insects, tadpoles and small amphibians occasionally taken.',
        'habitat': 'Rivers, lakes, reservoirs, estuaries, lagoons, canals and other open-water habitats.',
        'behaviour': 'Hovers over water before diving for prey. It also hunts from perches and may breed cooperatively, with additional birds helping a nesting pair.',
        'activity': 'Diurnal',
        'nesting': 'Excavates a tunnel in a sandy or earthen bank, with the eggs laid in a chamber at its end.',
        'breeding_season': 'Varies geographically; tropical populations may breed over an extended period.',
        'clutch_size': 'Usually 4–5 eggs.',
        'call': 'A sharp, rapid rattling chatter, often repeated during flight.',
        'lifespan': 'A reliable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Lakes, rivers, reservoirs, canals and estuaries across India, including suitable wetlands in Kerala.'
    },
    'similar_birds': 'The White-throated Kingfisher is much larger and far more colourful, with a chestnut head and body, bright blue wings and a conspicuous white throat. The Common Kingfisher is considerably smaller, with orange underparts and brilliant blue upperparts; it usually hunts from a perch rather than hovering for extended periods. The Stork-billed Kingfisher is unmistakable when seen well because of its enormous red bill and bulky chestnut body. The Crested Kingfisher is substantially larger and has a much more prominent crest. The Pied Kingfisher is also distinctive in its sexual differences: males normally have two complete breast bands, while females have one complete band and a broken second band. Its black-and-white plumage is heavily spotted rather than uniformly dark. Most importantly, its habit of hovering above open water is a particularly useful behavioural clue that separates it from several other local kingfishers.',
    'sources': [
        'https://animaldiversity.org/accounts/Ceryle_rudis/',
        'https://stateofindiasbirds.in/species/kl-piekin1/'
    ]
},

{
    'name': 'Pied Oystercatcher',
    'scientific': 'Haematopus longirostris',
    'description': 'The Pied Oystercatcher is a large, unmistakable shorebird native to Australia. Its black upperparts and breast contrast sharply with a white lower breast and belly, while its long orange-red bill and matching legs provide a vivid splash of colour. The eye is also red, surrounded by a conspicuous red orbital ring. Juveniles are browner and have less intensely coloured bills and legs, so they lack the crisp appearance of adults. The bird spends much of its time walking along beaches, tidal flats and estuaries, searching for shellfish and other coastal invertebrates. Its powerful bill is specially adapted for opening bivalve molluscs by cutting the muscle that holds their shells together. Pairs often defend feeding and nesting territories, and their nests are simple scrapes in sand or shingle above the high-water line.',
    'image': 'PiedOystercatcher1.jpg',
    'quick_facts': {
        'family': 'Haematopodidae',
        'size': '48–51 cm',
        'weight': 'Approximately 500–800 g',
        'wingspan': 'A reliable wingspan range was not confirmed in the species account consulted.',
        'diet': 'Mussels, cockles, other bivalve molluscs, worms, crustaceans and marine invertebrates.',
        'habitat': 'Sandy beaches, tidal mudflats, estuaries, sandbanks and coastal lagoons.',
        'behaviour': 'Walks along shorelines searching for shellfish, which it opens with its powerful bill. Breeding pairs defend territories.',
        'activity': 'Diurnal; feeding activity is also influenced by tides.',
        'nesting': 'Lays eggs in a shallow scrape on sand, shell grit or shingle, usually above the high-water mark.',
        'breeding_season': 'Generally October–January in much of Australia, with regional variation.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A loud, clear piping or whistling call, particularly when alarmed or in flight.',
        'lifespan': 'Can live for well over a decade; a typical wild lifespan is not firmly established here.',
        'conservation_status': 'Least Concern globally; some regional populations face local pressures.',
        'where_to_find': 'Coastal Australia, especially sandy beaches, estuaries and tidal mudflats.'
    },
    'similar_birds': 'The Sooty Oystercatcher is the closest obvious comparison, but it is almost entirely black, whereas the Pied Oystercatcher has a broad white belly and lower breast. Both have red bills and legs, so the distribution of white plumage is particularly important. The Black-winged Stilt is much more slender, with extremely long pink legs and a thin, straight bill. The Pied Avocet has a delicate upcurved bill and a different black-and-white pattern. The Red-necked Avocet has a chestnut head and neck, as well as a long, slender bill that curves upwards. The Pied Oystercatcher is also noticeably heavier and more robust than most small shorebirds seen on beaches. Its combination of a heavy orange-red bill, red eye, red legs and sharply contrasting black-and-white plumage makes it relatively easy to identify once seen clearly.',
    'sources': [
        'https://australian.museum/learn/animals/birds/pied-oystercatcher/'
    ]
},

{
    'name': 'Plain Prinia',
    'scientific': 'Prinia inornata',
    'description': 'The Plain Prinia is a small, energetic warbler found in grassland, scrub, agricultural fields and open countryside across much of Asia. Its plumage is mostly brown above and pale buff or whitish below, with subtle streaking that varies between populations and seasons. It has a slender, slightly curved bill, short rounded wings and a relatively long, graduated tail. The tail is frequently held upright or flicked from side to side as the bird moves through low vegetation. Plain Prinias are restless foragers, searching leaves and grass stems for small insects and other invertebrates. Although they can be overlooked because of their subdued colours, their sharp calls and persistent movement often reveal their presence. They are adaptable birds and readily occupy cultivated land, gardens, marsh edges and scrubby patches close to human settlements.',
    'image': 'PlainPrinia1.jpg',
    'quick_facts': {
        'family': 'Cisticolidae',
        'size': 'Approximately 13–15 cm',
        'weight': 'Approximately 6–10 g',
        'wingspan': 'A reliable species-specific wingspan figure was not established in the sources consulted.',
        'diet': 'Small insects, spiders and other tiny invertebrates.',
        'habitat': 'Grassland, scrub, cultivated fields, gardens, marsh edges and open countryside.',
        'behaviour': 'Moves restlessly through low vegetation, frequently flicking its long tail and calling from exposed stems.',
        'activity': 'Diurnal',
        'nesting': 'Builds a small, enclosed or cup-like nest among grass, weeds or low shrubs, using plant fibres and other soft material.',
        'breeding_season': 'Varies geographically and often follows local rainfall; breeding can occur during much of the year in favourable tropical conditions.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A sharp, repetitive series of chirps and trills, often delivered from a grass stem or shrub.',
        'lifespan': 'A dependable typical wild lifespan is not available in the references consulted.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Grassland, scrub, farmland, gardens and wetland margins across India, including Kerala.'
    },
    'similar_birds': 'The Ashy Prinia is a close relative and can look very similar, but it often has greyer upperparts and a more contrasting head pattern. The Zitting Cisticola is smaller and has a shorter, more rounded appearance, with a different pattern of streaking and a characteristic display flight. The Common Tailorbird has a longer tail that is often held upright, a more distinctive face and, in many populations, a rufous crown. The Grey-breasted Prinia has a more noticeably grey breast and can appear more contrasting than the Plain Prinia. The Blyth’s Reed Warbler is generally less restless in its movements through dense vegetation and has a different overall structure. Plain Prinia plumage can vary with season, so colour alone is not always sufficient. Its long graduated tail, compact body, repeated calls and preference for low open vegetation should be considered together.',
    'sources': [
        'https://datazone.birdlife.org/species/factsheet/plain-prinia-prinia-inornata',
        'https://stateofindiasbirds.in/species/2025/kl-plapri1/'
    ]
},

{
    'name': 'Puff-throated Babbler',
    'scientific': 'Pellorneum ruficeps',
    'description': 'The Puff-throated Babbler is a secretive, ground-dwelling bird of woodland undergrowth across the Indian subcontinent and parts of Southeast Asia. Its upperparts are warm brown, often with a chestnut tone on the crown, while the underparts are pale and heavily streaked across the breast and flanks. A long buff eyebrow and dusky facial markings give the head a distinctive expression. The throat is pale and may be puffed out when the bird calls, giving the species its familiar English name. It has strong legs and spends much of its time scratching through leaf litter in search of insects and other small invertebrates. Although it is often heard before it is seen, patient observation near dense undergrowth may reveal it moving along the forest floor. It is especially associated with moist woodland, bamboo thickets and shaded scrub.',
    'image': 'Puff-ThroatedBabbler1.jpg',
    'quick_facts': {
        'family': 'Pellorneidae',
        'size': 'Approximately 15–17 cm',
        'weight': 'A dependable species-specific weight range was not established in the sources consulted.',
        'wingspan': 'A reliable wingspan figure was not established in the sources consulted.',
        'diet': 'Insects, spiders, small invertebrates and other tiny animals found in leaf litter.',
        'habitat': 'Moist forest undergrowth, bamboo thickets, woodland edges and well-vegetated countryside.',
        'behaviour': 'Usually stays close to the ground, scratching through leaf litter and moving quietly through dense cover. Often detected by its calls.',
        'activity': 'Diurnal',
        'nesting': 'Builds a domed nest of leaves and twigs, usually on or close to the ground among vegetation.',
        'breeding_season': 'Mainly during the rainy season in parts of India, with regional variation.',
        'clutch_size': 'Usually 2–4 eggs; clutch information varies among populations.',
        'call': 'A distinctive, repetitive series of clear whistles and bubbling notes, often delivered from dense cover.',
        'lifespan': 'A reliable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Forest undergrowth and bamboo thickets in parts of India, including suitable wooded habitats in the Western Ghats.'
    },
    'similar_birds': "The Brown-cheeked Fulvetta is another small bird of forest undergrowth, but it has a different head pattern and generally moves in more active mixed-species flocks. The Indian Scimitar Babbler has a much longer, curved bill that gives it a distinctive profile. The Jungle Babbler is larger, greyer and usually much more conspicuous, often travelling in noisy groups. The Indian Rufous Babbler is also more strongly associated with dense vegetation, but its overall colour and vocalisations differ. The Spotted Babbler has a more spotted appearance and is not identical in its facial pattern. The Puff-throated Babbler's pale throat, chestnut crown, buff eyebrow and streaked breast are useful features when it briefly emerges from cover. Its habit of foraging on the forest floor is another important clue, particularly when distinguishing it from canopy-feeding babblers.",
    'sources': [
        'https://stateofindiasbirds.in/species/putbab1',
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf',
        'https://forest.goa.gov.in/sites/default/files/2024-04/Status%20and%20Distribution%20of%20Avifauna.pdf'
    ]
},

{
    'name': 'Purple Heron',
    'scientific': 'Ardea purpurea',
    'description': 'The Purple Heron is a tall, elegant wading bird that inhabits wetlands across parts of Europe, Africa and Asia. It has a long neck, a dagger-like bill and long legs suited to walking through shallow water and dense marsh vegetation. Its plumage is a mixture of grey, chestnut, purple-brown and black, with a dark crown and long black head plumes in breeding adults. The neck is particularly distinctive, with dark streaks running down its warm reddish-brown sides. Unlike the more conspicuous Grey Heron, the Purple Heron often keeps to reedbeds and thick waterside vegetation, where its narrow body and colouring provide excellent camouflage. It hunts by standing motionless or moving slowly through shallow water before striking at fish, frogs and other small animals. When disturbed, it may stretch its neck vertically and point its bill upwards, blending into the surrounding reeds.',
    'image': 'PurpleHeron1.jpg',
    'quick_facts': {
        'family': 'Ardeidae',
        'size': '78–97 cm',
        'weight': 'Approximately 500–1,350 g',
        'wingspan': 'Approximately 120–152 cm',
        'diet': 'Fish, frogs, aquatic insects, crustaceans, small reptiles and other small animals.',
        'habitat': 'Freshwater marshes, reedbeds, lakes, flooded fields, swamps and vegetated waterways.',
        'behaviour': 'Hunts patiently among reeds and shallow water, often remaining motionless before striking at prey. Tends to be more secretive than the Grey Heron.',
        'activity': 'Mainly diurnal, though it may also feed at dusk.',
        'nesting': 'Builds a platform of sticks and reeds in dense marsh vegetation or in trees, often in colonies.',
        'breeding_season': 'Varies geographically; often during spring and summer in temperate regions and according to local wetland conditions in tropical areas.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A harsh, guttural croak, especially around breeding colonies.',
        'lifespan': 'A typical wild lifespan is not consistently established in the sources consulted.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Large marshes, reedbeds, lakes and vegetated wetlands across India.'
    },
    'similar_birds': "The Grey Heron is larger and bulkier, with a much greyer body and a more conspicuous black-and-white head pattern. The Purple Heron has a slimmer profile and a richer chestnut and purplish-brown colouration. The Indian Pond Heron is dramatically smaller and stockier, with a short neck and a different pattern of streaked brown plumage. The Great Egret is entirely white and has a straight yellow bill outside the breeding season, making it very different in appearance. The Little Egret is much smaller, with black legs and yellow feet. The Black-crowned Night Heron has a shorter neck and heavier body, and it is most active around dusk and at night. The Purple Heron's long, narrow neck, dark crown, chestnut neck markings and preference for dense reedbeds are the most useful features for separating it from other large herons.",
    'sources': [
        'https://www.bto.org/learn/about-birds/birdfacts/purple-heron'
    ]
},

{
    'name': 'Purple Sunbird',
    'scientific': 'Cinnyris asiaticus',
    'description': 'The Purple Sunbird is a tiny, energetic nectar-feeding bird found across much of the Indian subcontinent and neighbouring regions. The breeding male is glossy metallic purple-black, with iridescent feathers that can appear almost black in poor light and flash violet or blue when the sun catches them. Outside the breeding season, males become less uniformly dark and may show yellowish underparts with a dark central stripe. Females are olive-brown above and pale yellow below, with a more subdued appearance. Both sexes have a slender, down-curved bill and a brush-tipped tongue adapted for collecting nectar from flowers. The species is frequently seen visiting flowering trees, shrubs and garden plants, but it also catches small insects, particularly when feeding young. Its rapid movements and high-pitched calls make it a familiar visitor to gardens, parks and cultivated areas.',
    'image': 'PurpleSunbird1.jpg',
    'quick_facts': {
        'family': 'Nectariniidae',
        'size': 'Approximately 8–10 cm',
        'weight': 'Approximately 5–10 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Nectar, small insects, spiders and other tiny invertebrates.',
        'habitat': 'Gardens, parks, groves, scrub, cultivated land, woodland edges and open forests.',
        'behaviour': 'Feeds actively among flowers, often hovering briefly or clinging to blossoms. Also catches insects from foliage and in flight.',
        'activity': 'Diurnal',
        'nesting': 'Builds a hanging, pouch-like nest from plant fibres, cobwebs and other materials, often with a small entrance near the top.',
        'breeding_season': 'Varies regionally; breeding is often associated with the warmer and wetter parts of the year.',
        'clutch_size': 'Usually 2 eggs.',
        'call': 'A rapid series of high-pitched chirps, whistles and twittering notes.',
        'lifespan': 'A reliable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Flowering gardens, parks, groves and scrub throughout India, including urban and rural Kerala.'
    },
    'similar_birds': "The Purple-rumped Sunbird is a close relative and can be confused with female or non-breeding Purple Sunbirds, but the male has a conspicuous purple rump and a different arrangement of metallic colours. The male Loten’s Sunbird is larger and has a noticeably longer, more strongly curved bill and a longer tail. The male Purple Sunbird is generally more uniformly glossy purple-black during the breeding season. Female sunbirds are harder to distinguish because several species share olive upperparts and yellowish underparts, so bill length, facial markings and local distribution become important. The Oriental White-eye may visit the same flowering plants, but it has a complete white eye-ring and a short, straight bill. Flowerpeckers are also small nectar and fruit feeders, but they have shorter, thicker bills and a different body shape. The Purple SunBird's very small size, short curved bill and the male's metallic purple plumage are its strongest identification clues.",
    'sources': [
        'https://neeriathome.neeri.res.in/biodiversity/Sunbird.php'
    ]
},

{
    'name': 'Purple-rumped Sunbird',
    'scientific': 'Leptocoma zeylonica',
    'description': 'The Purple-rumped Sunbird is a small nectar-feeding bird of the Indian subcontinent, especially common in gardens, scrub and lightly wooded habitats. The male is particularly attractive, with a dark maroon upper body, a glossy blue-green crown, a bright green shoulder patch and a violet-purple rump that may be hidden when the bird is perched. Its underparts are pale, with a dark throat and a maroon breast band; iridescent patches can flash different colours as the bird changes position. The female is much more subdued, with olive-brown upperparts, a pale throat and yellowish underparts. Like other sunbirds, it has a slender down-curved bill and a brush-tipped tongue suited to feeding on nectar. It is a restless visitor to flowering shrubs and trees, and it supplements its diet with small insects and spiders. It is especially familiar in gardens and cultivated landscapes where flowers are abundant.',
    'image': 'Purple-RumpedSunbird1.jpg',
    'quick_facts': {
        'family': 'Nectariniidae',
        'size': 'Approximately 8–10 cm',
        'weight': 'Approximately 5–8 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Nectar, small insects, spiders and other tiny invertebrates.',
        'habitat': 'Gardens, scrub, cultivation, woodland edges and open areas with flowering trees and shrubs.',
        'behaviour': 'Moves rapidly among flowers, probing blossoms with its curved bill and sometimes catching small insects in foliage.',
        'activity': 'Diurnal',
        'nesting': 'Builds a hanging, pouch-like nest from plant fibres, cobwebs and other soft materials.',
        'breeding_season': 'Varies geographically; breeding is often associated with favourable rainfall and flowering conditions.',
        'clutch_size': 'Usually 2 eggs.',
        'call': 'A high-pitched series of thin chirps and twittering notes.',
        'lifespan': 'A reliable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Gardens, plantations, scrub and wooded neighbourhoods across much of peninsular India, including Kerala.'
    },
    'similar_birds': "The Purple Sunbird is the species most likely to cause confusion, particularly when the birds are seen briefly among flowers. The male Purple-rumped Sunbird has a distinctive violet rump, a blue-green crown and a green shoulder patch, while the male Purple Sunbird is more uniformly glossy purple-black in breeding plumage. The Loten’s Sunbird is larger, with a much longer, more curved bill and a longer tail. Female Purple-rumped Sunbirds are olive-brown above and yellowish below, and may resemble female Purple Sunbirds, so their smaller structure and local distribution should be considered. The Oriental White-eye is also small and greenish, but its complete white eye-ring is unmistakable. The Tickell’s Flowerpecker has a shorter, thicker bill and a different pattern of colour on the underparts. The Purple-rumped Sunbird's combination of tiny size, curved bill and the male's coloured rump is the most useful identification combination.",
    'sources': [
        'https://neeriathome.neeri.res.in/biodiversity/PurpleRumpedSunbirds.php',
        'https://stateofindiasbirds.in/species/kl-pursun3/'
    ]
},

{
    'name': 'Rainbow Lorikeet',
    'scientific': 'Trichoglossus moluccanus',
    'description': "The Rainbow Lorikeet is one of Australia's most colourful parrots, with a brilliant mixture of blue, green, orange, yellow and red. Its head and belly are blue, the back and wings are green, and the breast is orange-yellow, often with darker edging to the feathers. The bill is bright red, and the tongue has a specialised brush-like tip that helps the bird collect nectar and pollen from flowers. Both sexes look very similar, and the species is usually seen in noisy pairs or fast-moving flocks. It feeds mainly in the canopy, visiting flowering eucalypts and other nectar-rich trees, but also takes fruit and some insects. Rainbow Lorikeets are highly adaptable and regularly use parks, gardens and suburban streets where suitable flowering trees are available. They nest in tree hollows, especially in eucalypts, and may gather in large communal roosts at dusk.",
    'image': 'RainbowLorikeet1.jpg',
    'quick_facts': {
        'family': 'Psittaculidae',
        'size': '28–32 cm',
        'weight': 'Approximately 100–160 g',
        'wingspan': 'Approximately 45–50 cm',
        'diet': 'Nectar, pollen, flowers, fruit, seeds and some insects.',
        'habitat': 'Rainforest edges, eucalypt woodland, coastal forests, parks, gardens and well-treed suburbs.',
        'behaviour': 'Highly social and noisy, often feeding in flocks. Uses its brush-tipped tongue to collect nectar and pollen.',
        'activity': 'Diurnal',
        'nesting': 'Nests in tree hollows, usually in a suitable hollow limb or trunk.',
        'breeding_season': 'Often June–January in parts of Australia, with regional variation.',
        'clutch_size': 'Usually 2 eggs.',
        'call': 'Loud, rapid screeches and chattering calls, especially when flying in flocks.',
        'lifespan': 'Can live for more than 20 years; longevity varies considerably.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Northern and eastern Australia, particularly flowering woodland, parks and suburban gardens.'
    },
    'similar_birds': 'The Scaly-breasted Lorikeet is a close relative, but its breast is green with yellow scalloped markings rather than the Rainbow Lorikeet\'s orange-yellow breast. The Musk Lorikeet is generally darker green and has a red forehead and blue crown, without the Rainbow Lorikeet\'s full range of bright colours. The Little Lorikeet is much smaller and mostly green, with red facial markings. The Red-collared Lorikeet has a red collar across the neck and is found mainly in northern Australia. The Varied Lorikeet is also smaller and has a different facial and breast pattern. The Rainbow Lorikeet\'s blue head, orange breast, green wings and red bill form an especially vivid combination. Its noisy flocking behaviour around flowering trees is another useful clue, although plumage remains the most reliable way to identify it.',
    'sources': [
        'https://australian.museum/learn/animals/birds/rainbow-lorikeet/',
        'https://fieldofmar-e.schools.nsw.gov.au/fact-sheets/birds/rainbow-lorikeet-fact-sheet'
    ]
},

{
    'name': 'Red Wattlebird',
    'scientific': 'Anthochaera carunculata',
    'description': 'The Red Wattlebird is a large, noisy honeyeater native to southern Australia. Its grey-brown plumage is heavily streaked with white, while the belly has yellow markings and the long tail ends in white. The most distinctive feature is the fleshy reddish wattle hanging from each side of the neck, although these can be less obvious in younger birds. It has a long, slender, curved bill suited to reaching nectar inside flowers. Red Wattlebirds feed heavily on nectar but also catch insects, take berries and consume honeydew. They are often assertive around flowering trees and may chase away other birds that attempt to feed in their territory. Their harsh, sometimes cough-like calls carry a considerable distance, making them easier to hear than to overlook.',
    'image': 'RedWattlebird1.jpg',
    'quick_facts': {
        'family': 'Meliphagidae',
        'size': '34–36 cm',
        'weight': 'Approximately 82–140 g, varying by sex and population.',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Nectar, insects, spiders, berries and honeydew.',
        'habitat': 'Eucalypt forests, woodlands, heathland, parks and gardens with flowering plants.',
        'behaviour': 'A noisy and assertive honeyeater that defends flowering trees and shrubs from other nectar-feeding birds.',
        'activity': 'Diurnal',
        'nesting': 'Builds a cup-shaped nest of twigs and plant material in a tree or shrub.',
        'breeding_season': 'July–December in much of its range, although breeding may occur at other times locally.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'Harsh, grating calls, including cough-like notes and loud repeated chatter.',
        'lifespan': 'Can live for more than 10 years in the wild.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Forests, woodlands, heathland and suburban gardens across southern Australia.'
    },
    'similar_birds': 'The Yellow Wattlebird is larger and has a more prominent yellowish wattle, with a distribution centred on Tasmania. The Little Wattlebird is generally smaller and lacks the conspicuous red facial wattle of the Red Wattlebird. The Noisy Friarbird has a largely bare dark head and a prominent knob above the bill, rather than the Red Wattlebird\'s streaked face and red wattles. The Noisy Miner is much smaller and has a yellow bill and yellow eye patch. The New Holland Honeyeater is also smaller and has striking white facial markings and yellow wing panels. The Red Wattlebird\'s long body, grey-brown streaked plumage, yellow belly markings and fleshy red neck wattles are the main field marks. Its loud, rough calls and aggressive behaviour around flowering trees provide further clues.',
    'sources': [
        'https://australian.museum/learn/animals/birds/red-wattlebird-anthochaera-carunculata/',
        'https://fieldofmar-e.schools.nsw.gov.au/fact-sheets/birds/red-wattlebird-fact-sheet'
    ]
},

{
    'name': 'Red-naped Ibis',
    'scientific': 'Pseudibis papillosa',
    'description': 'The Red-naped Ibis is a large, dark ibis found across the Indian subcontinent, especially in open country and wetlands. Its body is mostly blackish-brown, with a subtle green or bronze gloss that can become visible in good light. The bare skin around the head and neck is reddish, with a conspicuous red patch at the nape that gives the bird its name. Its long, down-curved bill is adapted for probing soil and shallow mud in search of food. Unlike some other ibises, it is often encountered in relatively dry habitats, including agricultural fields, grassland and open scrub, although it also feeds around wetlands. It is frequently seen singly, in pairs or in small groups, walking steadily across open ground. Its broad wings and slow, deliberate flight make it a striking sight when it rises from a field or wetland edge.',
    'image': 'Red-NapedIbis1.jpg',
    'quick_facts': {
        'family': 'Threskiornithidae',
        'size': 'Approximately 60–68 cm',
        'weight': 'Approximately 500–800 g',
        'wingspan': 'Approximately 90–110 cm',
        'diet': 'Insects, worms, molluscs, crustaceans, frogs and other small animals; also takes some plant material.',
        'habitat': 'Open grassland, agricultural fields, scrub, marshes, riverbanks and wetland margins.',
        'behaviour': 'Walks slowly while probing soil and mud with its long curved bill. Often occurs in pairs or small groups.',
        'activity': 'Diurnal',
        'nesting': 'Builds a platform nest of sticks in trees, often in loose colonies or near other waterbirds.',
        'breeding_season': 'Often associated with the dry season and early monsoon in parts of India, but varies geographically.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'Generally quiet away from nesting sites; gives harsh grunts and croaks around colonies.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Open fields, grassland, marsh edges and agricultural landscapes across India.'
    },
    'similar_birds': 'The Glossy Ibis is smaller and has a more slender, strongly curved bill, with glossy chestnut and iridescent plumage rather than the Red-naped Ibis\'s dark brown body. The Black-headed Ibis has a mostly white body and a bare black head and neck, making it very different at close range. The Oriental White Ibis is also largely white and has a black bare head. The Red-naped Ibis is sometimes confused with other dark wading birds at a distance, but its bare reddish head and nape are important clues. The Black Ibis is another name historically used for this same species, rather than a separate bird. The Painted Stork is much larger, with a long yellow bill and white body patterned with black and pink. The Red-naped Ibis\'s dark body, red bare skin, curved bill and preference for open terrestrial feeding grounds help separate it from these other large waders.',
    'sources': [
        'https://datazone.birdlife.org/species/factsheet/red-naped-ibis-pseudibis-papillosa'
    ]
},

{
    'name': 'Red-vented Bulbul',
    'scientific': 'Pycnonotus cafer',
    'description': 'The Red-vented Bulbul is a familiar and adaptable songbird across the Indian subcontinent. It has a dark head with a short, slightly pointed crest, brown upperparts with a scaly appearance and a darker tail tipped in white. Its most obvious feature is the bright red patch beneath the tail, which contrasts with the otherwise subdued plumage. The species is commonly seen in gardens, open woodland, scrub, cultivated land and even busy urban neighbourhoods. It feeds on a wide variety of foods, including fruits, flower nectar, insects and occasionally small reptiles. Red-vented Bulbuls are active and vocal, often making short flights between shrubs and exposed perches. They readily adapt to human-modified environments and can become particularly common where fruiting plants and flowering shrubs are plentiful.',
    'image': 'Red-VentedBulbul1.jpg',
    'quick_facts': {
        'family': 'Pycnonotidae',
        'size': 'Approximately 20 cm',
        'weight': 'Approximately 20–30 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Fruits, berries, nectar, flower petals, insects and occasionally small reptiles.',
        'habitat': 'Dry scrub, open woodland, gardens, cultivated land, plantations and urban areas.',
        'behaviour': 'Active and adaptable; often feeds in pairs or small groups and makes short flights between shrubs and exposed perches.',
        'activity': 'Diurnal',
        'nesting': 'Builds a cup-shaped nest of grass, roots and plant fibres in a shrub, small tree or sometimes a building.',
        'breeding_season': 'Often June–September in parts of the Indian subcontinent, with local variation.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A varied series of sharp notes, whistles and chatter; one familiar call is often rendered as a repeated phrase resembling “ginger beer”.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Gardens, scrub, plantations, parks and urban neighbourhoods throughout India.'
    },
    'similar_birds': 'The Red-whiskered Bulbul is the species most likely to be confused with it in many Indian gardens. The Red-whiskered Bulbul has a prominent pointed crest, a white cheek patch and a red patch behind the eye, while the Red-vented Bulbul has a darker face and a red vent. The White-eared Bulbul has a conspicuous white ear patch and a different facial pattern. The Himalayan Bulbul has a more obvious white cheek and a different distribution. The Yellow-vented Bulbul has yellow beneath the tail rather than red and is found farther east and southeast. The Black-crested Bulbul has a more prominent black crest and yellow underparts. The Red-vented Bulbul\'s short crest, scaly brown body, dark head and unmistakable red vent are the features to check together.',
    'sources': [
        'https://neeriathome.neeri.res.in/biodiversity/Bulbul.php',
        'https://datazone.birdlife.org/species/factsheet/red-vented-bulbul-pycnonotus-cafer'
    ]
},

{
    'name': 'Red-wattled Lapwing',
    'scientific': 'Vanellus indicus',
    'description': 'The Red-wattled Lapwing is a large, noisy plover found across much of South Asia. Its long yellow legs, reddish bill with a black tip and bright red facial wattles make it one of the most recognisable birds of open fields and wetlands. The upperparts are earthy brown with a subtle metallic sheen, while the face, throat and breast are black, sharply separated from the white belly. In flight, its broad wings show prominent white patches that are especially noticeable against the darker flight feathers. It prefers open ground near water, including riverbanks, marsh edges, cultivated fields and short grassland. Pairs are highly alert and often give loud alarm calls when people or potential predators approach their nesting territory. The nest is little more than a shallow scrape on the ground, which makes the eggs and chicks surprisingly vulnerable to disturbance.',
    'image': 'Red-WattledLapwing1.jpg',
    'quick_facts': {
        'family': 'Charadriidae',
        'size': '32–35 cm',
        'weight': 'Approximately 150–250 g',
        'wingspan': 'Approximately 80–85 cm',
        'diet': 'Insects, worms, molluscs, crustaceans and other small invertebrates; occasionally seeds and other plant material.',
        'habitat': 'Open ground near water, including wetlands, riverbanks, flooded fields, grassland and agricultural land.',
        'behaviour': 'Walks across open ground searching for prey. Breeding pairs are territorial and give loud alarm calls when disturbed.',
        'activity': 'Diurnal',
        'nesting': 'Lays eggs in a shallow scrape on open ground, sometimes with small stones or plant fragments around the nest.',
        'breeding_season': 'Often March–September in India, with local variation.',
        'clutch_size': 'Usually 3–4 eggs.',
        'call': 'A loud, repeated, metallic call commonly rendered as “did-he-do-it” or “pity-to-do-it”.',
        'lifespan': 'A reliable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Wetland margins, riverbanks, fields, open grassland and urban open spaces across India.'
    },
    'similar_birds': 'The Yellow-wattled Lapwing is smaller and has yellow facial wattles rather than the Red-wattled Lapwing\'s red ones. It is also more strongly associated with dry open ground, often away from wetlands. The River Lapwing has a darker face and throat, a different breast pattern and is more closely tied to rivers and sandbanks. The Northern Lapwing has a long, narrow crest and a different black-and-white head pattern. The Grey-headed Lapwing is a winter visitor to parts of northeastern India and has a grey head and yellow bill. The Red-wattled Lapwing\'s black head and breast, white belly, yellow legs and red facial wattles form a distinctive combination. Its loud alarm call is also a useful clue, particularly when the bird is heard before it is seen.',
    'sources': [
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf',
        'https://www.cairnindia.com/wp-content/uploads/2025/02/AviFauna_2_Kr_lw.pdf',
        'https://indianbirds.in/pdfs/IB_Mono1_Vyas_DelhiBirds1.pdf'
    ]
},

{
    'name': 'Red-whiskered Bulbul',
    'scientific': 'Pycnonotus jocosus',
    'description': 'The Red-whiskered Bulbul is a lively and attractive songbird recognised by its pointed black crest, white cheeks and red patch behind the eye. Its upperparts are brown, while the underparts are pale and the breast has a darker necklace-like marking. The long tail is dark with white tips, and the bright red vent is particularly noticeable when the bird flies or raises its tail. It is a sociable species that often occurs in pairs or small groups, moving through shrubs and trees in search of food. Fruits and berries form a major part of its diet, although it also takes insects and nectar. Its varied calls and melodious song make it a familiar presence in gardens, parks, plantations and forest edges. The species adapts readily to human-modified landscapes and is often seen around fruiting bushes.',
    'image': 'Red-WhiskeredBulbul1.jpg',
    'quick_facts': {
        'family': 'Pycnonotidae',
        'size': 'Approximately 20 cm',
        'weight': 'Approximately 23–42 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Fruits, berries, insects, nectar and other small invertebrates.',
        'habitat': 'Gardens, parks, scrub, plantations, woodland edges and open forest.',
        'behaviour': 'Usually seen in pairs or small groups, moving through shrubs and trees while searching for fruit and insects.',
        'activity': 'Diurnal',
        'nesting': 'Builds a neat cup-shaped nest of grass, roots and plant fibres in a shrub or small tree.',
        'breeding_season': 'Varies geographically; often during spring and the warmer or wetter months.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A varied series of whistles, chirps and melodious phrases, often repeated from an exposed perch.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Gardens, parks, plantations, scrub and forest edges across much of India.'
    },
    'similar_birds': 'The Red-vented Bulbul is the closest common comparison, but it lacks the Red-whiskered Bulbul\'s prominent white cheek patch and red whisker-like marking behind the eye. The Red-vented Bulbul instead has a more uniformly dark face and a conspicuous red patch beneath the tail. The White-eared Bulbul has a large white ear patch and a different head pattern. The Himalayan Bulbul has a prominent white cheek and is associated more strongly with Himalayan and adjoining regions. The Black-crested Bulbul has a black crest but is generally more yellow below and has a different facial pattern. The Sooty-headed Bulbul has a dark head and a different distribution and plumage pattern. The Red-whiskered Bulbul\'s pointed crest, white cheek, red facial patch and red vent should be examined together rather than relying on the red marking alone.',
    'sources': [
        'https://stateofindiasbirds.in/species/2025/rewbul',
        'https://stateofindiasbirds.in/species/kl-rewbul/'
    ]
},

{
    'name': 'Red-browed Finch',
    'scientific': 'Neochmia temporalis',
    'description': 'The Red-browed Finch is a small, colourful Australian grassfinch commonly found in eastern parts of the country. It has olive-green upperparts, greyish underparts and a striking bright red eyebrow that extends towards the eye. The rump and bill are also red, creating a distinctive pattern against the otherwise subdued plumage. Both sexes look similar, although individuals can vary slightly in the intensity of their colours. The species usually travels in small flocks and spends much of its time feeding on grass seeds and other small plant material. It is often found near dense vegetation, gardens, grassy woodland edges and watercourses. Its small size and quick movements can make it difficult to follow through grass, but the red eyebrow and rump are excellent identification features.',
    'image': 'Red-BrowedFinch1.jpg',
    'quick_facts': {
        'family': 'Estrildidae',
        'size': '10–12 cm',
        'weight': 'Approximately 8–11 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Grass seeds and other small seeds; also takes insects and other tiny invertebrates.',
        'habitat': 'Grassy woodland, forest edges, gardens, dense shrubs and vegetation near water.',
        'behaviour': 'Usually seen in small flocks, feeding on the ground or among grasses and low vegetation.',
        'activity': 'Diurnal',
        'nesting': 'Builds a domed or enclosed nest from grass and other plant material, often in dense vegetation.',
        'breeding_season': 'Varies with local conditions; breeding may occur over an extended period in favourable areas.',
        'clutch_size': 'Usually 4–6 eggs.',
        'call': 'High-pitched chirps, thin whistles and soft twittering notes.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Eastern Australia, particularly grassy woodland, gardens and dense vegetation near water.'
    },
    'similar_birds': 'The Red-browed Finch can be confused with other small Australian finches, especially when seen feeding in grass. The Beautiful Firetail is larger and has a different pattern of white spots and red markings. The Diamond Firetail has conspicuous white spots on its black flanks and a different head pattern. The Double-barred Finch has a distinctive double black breast band and a white face, making it very different when seen well. The Zebra Finch has orange cheek patches in males and a more strongly patterned breast and flank. The Red-browed Finch is especially recognisable by its bright red eyebrow, red rump and red bill against olive-green upperparts. The Silvereye may also be seen in similar vegetation, but it has a prominent white eye-ring and a different bill shape. A close look at the face and rump is usually enough to separate the Red-browed Finch from these species.',
    'sources': [
        'https://australian.museum/learn/animals/birds/red-browed-finch/'
    ]
},

{
    'name': 'Red-legged Partridge',
    'scientific': 'Alectoris rufa',
    'description': 'The Red-legged Partridge is a stocky gamebird native to southwestern Europe and introduced to several other regions, including parts of Britain. It has a grey-brown body, a pale face and throat bordered by a bold black necklace, and bright red legs and bill. The flanks are particularly striking, with alternating black, chestnut and pale bars that create a finely patterned appearance. It usually walks or runs through open country, relying on its camouflage to remain inconspicuous before flushing into short, rapid flight when disturbed. The species favours farmland, grassland, heathland and stony slopes, especially where low vegetation provides both food and cover. It feeds mainly on seeds and other plant material, but insects are also important, particularly for young birds. Outside the breeding season, small coveys may gather in open countryside.',
    'image': 'Red-LeggedPartridge1.jpg',
    'quick_facts': {
        'family': 'Phasianidae',
        'size': '32–34 cm',
        'weight': 'Approximately 400–550 g',
        'wingspan': '47–50 cm',
        'diet': 'Seeds, leaves, roots, shoots, berries and insects.',
        'habitat': 'Open farmland, grassland, heathland, scrub, rocky slopes and dry countryside.',
        'behaviour': 'Usually walks or runs through low vegetation; often gathers in small groups outside the breeding season.',
        'activity': 'Diurnal',
        'nesting': 'Nests on the ground in a shallow scrape concealed among vegetation.',
        'breeding_season': 'Mainly spring and early summer in its native European range.',
        'clutch_size': 'Usually 10–16 eggs.',
        'call': 'A loud, harsh, repeated clucking or chattering call, especially when alarmed.',
        'lifespan': 'A BTO estimate for a bird reaching breeding age is approximately 1 year of expected life thereafter; maximum recorded ringed age is over 7 years.',
        'conservation_status': 'Least Concern globally',
        'where_to_find': 'Native to southwestern Europe, particularly France and Spain; introduced populations occur in Britain and elsewhere.'
    },
    'similar_birds': 'The Grey Partridge is a close relative but has a more rounded body, a grey face and a different pattern on the breast. The Chukar is extremely similar and can be difficult to separate in areas where both species occur; the Chukar has a slightly different facial pattern and a different distribution. The Barbary Partridge has a more strongly patterned throat and different markings on the head and breast. The Common Pheasant is much larger, with a longer tail and a very different body shape. The female Red-legged Partridge is less brightly coloured than the male but retains the red legs and distinctive barred flanks. The black necklace bordering the pale throat is a useful feature, especially when combined with the red bill and legs. Its compact shape and preference for open, dry country also help distinguish it from many other ground-dwelling birds.',
    'sources': [
        'https://www.bto.org/learn/about-birds/birdfacts/red-legged-partridge',
        'https://www.rspb.org.uk/birds-and-wildlife/red-legged-partridge/'
    ]
},

{
    'name': 'Red-winged Blackbird',
    'scientific': 'Agelaius phoeniceus',
    'description': 'The Red-winged Blackbird is a familiar and widespread songbird of North American wetlands and open country. Adult males are glossy black and have bright scarlet shoulder patches, often bordered below by a narrow yellow band. These patches are especially conspicuous when the male displays, but can be partly concealed when he is resting. Females look quite different, with heavily streaked brown plumage that can resemble a large, dark sparrow. The species is strongly associated with marshes, where males establish territories and sing from prominent reeds or shrubs. During the breeding season it feeds heavily on insects, while seeds and grains become more important at other times of the year. Outside the breeding season, large flocks gather in fields and wetlands, sometimes mixing with other blackbirds and starlings.',
    'image': 'Red-WingedBlackbird1.jpg',
    'quick_facts': {
        'family': 'Icteridae',
        'size': '17–23 cm',
        'weight': 'Approximately 32–77 g',
        'wingspan': 'Approximately 31–40 cm',
        'diet': 'Insects, seeds, grains, aquatic invertebrates and other small animals.',
        'habitat': 'Freshwater and saltwater marshes, wet meadows, rice fields, grassland and agricultural land.',
        'behaviour': 'Males defend breeding territories from prominent perches. Outside the breeding season, the species often forms large flocks.',
        'activity': 'Diurnal',
        'nesting': 'The female builds a cup-shaped nest woven around upright stems in reeds, grasses or shrubs, often close to water.',
        'breeding_season': 'Spring and summer in North America.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'The male gives a distinctive, ringing song often rendered as “conk-la-ree”; other calls include sharp checks and whistles.',
        'lifespan': 'A typical wild lifespan varies; some banded birds have survived for more than a decade.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Wetlands, marshes, rice fields and agricultural areas across much of North America.'
    },
    'similar_birds': 'The Tricolored Blackbird is very similar to the male Red-winged Blackbird, but its scarlet shoulder patch is bordered by white rather than yellow. The male Yellow-headed Blackbird has a bright yellow head and breast, making it much easier to distinguish. The Common Grackle is larger and has an iridescent body and a long keel-shaped tail. The Brown-headed Cowbird has a dark body and brown head in the male, without the red-and-yellow shoulder patch. Female Red-winged Blackbirds can resemble female grackles or cowbirds, but they are more heavily streaked and usually show a more distinct eyebrow and facial pattern. The male\'s red shoulder patches are the species\' best-known feature, although they may be hidden when the bird is not displaying. Habitat is also useful: Red-winged Blackbirds are particularly characteristic of marshes and wet fields.',
    'sources': [
        'https://www.allaboutbirds.org/guide/Red-winged_Blackbird/overview',
        'https://www.allaboutbirds.org/guide/Red-winged_Blackbird/lifehistory'
    ]
},

{
    'name': 'Rose-ringed Parakeet',
    'scientific': 'Psittacula krameri',
    'description': 'The Rose-ringed Parakeet is a graceful, long-tailed green parakeet native to parts of Africa and South Asia, with introduced populations established in several other regions. Its plumage is predominantly bright green, with a red bill, a long pointed tail and a narrow dark line around the chin. Adult males develop a rose-pink and black collar around the neck, while females and immature birds lack the complete adult male ring. The species is highly adaptable and occurs in woodland, farmland, parks, gardens and large cities. It feeds on fruits, seeds, flowers, buds and cultivated crops, often gathering in noisy flocks at feeding and roosting sites. Its strong flight and loud, repeated calls make it conspicuous even when it is high above the trees. It commonly nests in tree cavities, including holes that it excavates or enlarges itself.',
    'image': 'Rose-RingedParakeet1.jpg',
    'quick_facts': {
        'family': 'Psittaculidae',
        'size': '38–42 cm, including the long tail',
        'weight': 'Approximately 100–140 g',
        'wingspan': 'Approximately 40–48 cm',
        'diet': 'Fruits, seeds, nuts, buds, flowers and cultivated crops.',
        'habitat': 'Woodland, farmland, scrub, parks, gardens and urban environments.',
        'behaviour': 'Social and noisy, often gathering in flocks at feeding and roosting sites. Strong, fast flier.',
        'activity': 'Diurnal',
        'nesting': 'Nests in tree cavities, including natural hollows and holes excavated or enlarged in trees and sometimes buildings.',
        'breeding_season': 'Varies geographically; in parts of India breeding often occurs from September to December.',
        'clutch_size': 'Usually 3–4 eggs.',
        'call': 'A loud, repeated, harsh screech or ringing chatter, particularly in flight.',
        'lifespan': 'Can live for several decades, although a typical wild lifespan is not firmly established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Wooded areas, farmland, parks and cities across much of India, including Kerala.'
    },
    'similar_birds': 'The Alexandrine Parakeet is larger and has a heavier red bill, a maroon shoulder patch and a more substantial body. The Plum-headed Parakeet has a distinctive purple or plum-coloured head in the male and a greyish head in the female. The Malabar Parakeet has a bluish head and is restricted to the Western Ghats, making distribution a useful clue. The Blossom-headed Parakeet has a softer pinkish head pattern in the male and lacks the Rose-ringed Parakeet\'s adult male collar. The Red-breasted Parakeet has a more complex head and breast pattern and is associated with northeastern parts of the region. Female Rose-ringed Parakeets can be confused with juveniles because both lack the complete male collar. The species\' long, pointed tail, green body, red bill and adult male\'s pink-and-black neck ring should be considered together.',
    'sources': [
        'https://stateofindiasbirds.in/species/kl-rorpar',
        'https://dfe.gov.in/uploads/documents/chidiya-the-flight-of-colors-publication-01-07-2023.pdf'
    ]
},

{
    'name': 'Rose-breasted Grosbeak',
    'scientific': 'Pheucticus ludovicianus',
    'description': 'The Rose-breasted Grosbeak is a striking North American songbird, particularly the adult male, whose black-and-white plumage is sharply contrasted by a brilliant rose-red patch on the breast. The male also has a large, pale bill, white wing patches and a black head and back. Females and immature birds are quite different, with brown-and-white streaked plumage and a bold facial pattern that can make them resemble large sparrows. The species breeds in deciduous and mixed woodland, especially along forest edges, clearings and second-growth vegetation. During the breeding season it consumes many insects, but fruit and seeds become important at other times. Its song is rich and melodious, often compared with that of the American Robin, though it has a sweeter, more varied quality. Both sexes take part in caring for the nest, and the male also incubates the eggs for part of the day.',
    'image': 'Rose-BreastedGrosbeak1.jpg',
    'quick_facts': {
        'family': 'Cardinalidae',
        'size': '18–22 cm',
        'weight': 'Approximately 35–65 g',
        'wingspan': 'Approximately 29–33 cm',
        'diet': 'Insects, berries, fruit, seeds and buds.',
        'habitat': 'Deciduous and mixed forests, woodland edges, second-growth scrub, orchards, parks and gardens.',
        'behaviour': 'Feeds among foliage and branches, sometimes hovering briefly to take food. Migrates between North American breeding grounds and Central and South America.',
        'activity': 'Diurnal',
        'nesting': 'Builds a loose, open cup of twigs, grasses and other plant material in a shrub or small tree.',
        'breeding_season': 'Spring and summer in North America.',
        'clutch_size': 'Usually 1–5 eggs.',
        'call': 'A sweet, robin-like song and a sharp metallic “chink” call.',
        'lifespan': 'Some banded individuals have survived to nearly 13 years.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Eastern and central North American woodland during the breeding season; Central and South America during winter.'
    },
    'similar_birds': 'The Black-headed Grosbeak is the closest comparison, particularly where the two species\' ranges approach one another. The male Black-headed Grosbeak has orange or cinnamon underparts rather than the Rose-breasted Grosbeak\'s rose-red breast. The male Scarlet Tanager is also red and black, but it has a slimmer bill and lacks the broad white wing patches. The male Northern Cardinal has a crest and a red body, while the Rose-breasted Grosbeak has a black-and-white body with a red breast patch. Female grosbeaks can resemble female finches, but their bills are noticeably large and heavy. The female Rose-breasted Grosbeak has a bold facial pattern and strong streaking, while the female Black-headed Grosbeak has different facial and wing markings. The enormous pale bill, white wing patches and male\'s sharply defined rose-red breast are the most useful features for identifying this species.',
    'sources': [
        'https://www.allaboutbirds.org/guide/Rose-breasted_Grosbeak/overview',
        'https://www.allaboutbirds.org/guide/Rose-breasted_Grosbeak/lifehistory'
    ]
},

{
    'name': 'Rufous Treepie',
    'scientific': 'Dendrocitta vagabunda',
    'description': 'The Rufous Treepie is a long-tailed member of the crow family found across much of the Indian subcontinent. Its plumage combines warm rufous-brown body feathers with a greyish mantle, black head and throat, and a long graduated tail that is largely black with a pale tip. The wings show contrasting black and white, particularly in flight, and the strong bill is well suited to a varied diet. It is an adaptable bird of woodland, scrub, farmland, plantations and gardens, and it is often seen moving through trees in pairs or small groups. Its diet includes insects, fruit, seeds, eggs and small animals, making it an opportunistic feeder. The Rufous Treepie is highly vocal and produces a varied collection of whistles, harsh calls and chattering notes. Its long tail and rufous body make it a distinctive presence in the canopy and along forest edges.',
    'image': 'RufousTreepie1.jpg',
    'quick_facts': {
        'family': 'Corvidae',
        'size': 'Approximately 46–50 cm, including the long tail',
        'weight': 'Approximately 90–130 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Insects, fruit, seeds, eggs, small reptiles and other small animals.',
        'habitat': 'Open woodland, scrub, forest edges, plantations, farmland and gardens.',
        'behaviour': 'Usually seen in pairs or small groups, moving through trees and searching branches and foliage for food.',
        'activity': 'Diurnal',
        'nesting': 'Builds a cup-shaped nest of twigs in a tree, usually concealed among foliage.',
        'breeding_season': 'Often spring and early summer in parts of India, with regional variation.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A varied collection of whistles, chattering notes and harsh calls.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Woodland, scrub, plantations, gardens and forest edges across much of India.'
    },
    'similar_birds': 'The Grey Treepie is a close relative but has a much greyer body and a different distribution, occurring mainly in parts of northeastern India and Southeast Asia. The Indian Treepie is another name sometimes used for the Rufous Treepie itself, rather than a separate species. The House Crow is smaller and more uniformly grey and black, with a shorter tail. The Large-billed Crow is much larger and almost entirely black. The White-bellied Drongo has a deeply forked tail and a different body pattern, and it often catches insects in flight. The Racket-tailed Drongo has elongated outer tail feathers ending in distinctive racket-shaped tips. The Rufous Treepie\'s warm rufous body, black head, grey mantle and exceptionally long graduated tail are its most useful identifying features.',
    'sources': [
        'https://stateofindiasbirds.in/species/2025/kl-ruftre2',
        'https://datazone.birdlife.org/species/factsheet/rufous-treepie-dendrocitta-vagabunda'
    ]
},

{
    'name': 'Sand Martin',
    'scientific': 'Riparia riparia',
    'description': 'The Sand Martin is a small, agile swallow that breeds across much of the Northern Hemisphere and migrates south for the winter. Its upperparts are plain grey-brown, while the throat and underparts are white, with a distinctive brown band across the upper breast. The wings are narrow and pointed, and the tail is short with only a shallow fork. It spends much of its time flying low over water or open ground, catching small flying insects in rapid pursuit. During the breeding season, Sand Martins gather in colonies and excavate tunnels in sandy banks, cliffs and suitable earth faces. They are among the earliest migrant swallows to arrive in some parts of Europe and also depart relatively early at the end of summer. In South Asia, the species is a passage migrant and winter visitor in many regions, with breeding populations in parts of the northeast.',
    'image': 'SandMartin1.jpg',
    'quick_facts': {
        'family': 'Hirundinidae',
        'size': '12–13 cm',
        'weight': 'Approximately 11–18 g',
        'wingspan': 'Approximately 25–29 cm',
        'diet': 'Small flying insects, including flies, midges, aphids and other aerial invertebrates.',
        'habitat': 'Rivers, lakes, wetlands, open countryside, sandy banks and other areas with abundant flying insects.',
        'behaviour': 'An agile aerial feeder that catches insects in flight, often low over water. Breeds colonially in sandy banks.',
        'activity': 'Diurnal',
        'nesting': 'Excavates a tunnel in a sandy or soft earth bank, with a nesting chamber at the end.',
        'breeding_season': 'Spring and summer in northern breeding areas; timing varies across its broad range.',
        'clutch_size': 'Usually 4–5 eggs.',
        'call': 'A dry, buzzy twitter and short chirping notes, often given in flight or around colonies.',
        'lifespan': 'BTO estimates a typical life expectancy of approximately 2 years for a bird reaching breeding age; a ringed individual has exceeded 7 years.',
        'conservation_status': 'Least Concern globally',
        'where_to_find': 'Wetlands and open water across parts of India during migration and winter; breeds in parts of northeastern India.'
    },
    'similar_birds': 'The Barn Swallow is larger and has a deeply forked tail with long streamers, a chestnut forehead and throat, and a dark blue upper body. The House Martin has a conspicuous white rump and a more deeply forked tail, whereas the Sand Martin\'s rump is brown. The Plain Martin is a resident species in parts of South Asia and has a less sharply defined breast band and paler overall appearance. The Pale Martin is greyer and has a much less distinct breast band. The Wire-tailed Swallow has long outer tail feathers and a pale rump, making it very different in flight. The Sand Martin\'s small size, plain brown upperparts, white underparts and clear brown breast band are the main identification features. Its short, shallowly forked tail and rapid flight close to water provide additional clues.',
    'sources': [
        'https://www.bto.org/learn/about-birds/birdfacts/sand-martin',
        'https://www.rspb.org.uk/birds-and-wildlife/sand-martin',
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf'
    ]
},
{
    'name': 'Black Swan',
    'scientific': 'Cygnus atratus',
    'description': 'The Black Swan is a large waterbird native to Australia and one of the most distinctive members of the swan family. Its plumage is almost entirely black, although the broad white flight feathers become conspicuous when the wings are spread or the bird takes flight. The bill is bright orange-red, with a narrow pale band near its tip, and the neck is exceptionally long and gracefully curved. Young birds are grey-brown rather than black, with a duller bill, and gradually acquire adult plumage as they mature. Black Swans inhabit lakes, lagoons, estuaries and other shallow wetlands, where they feed mainly on aquatic vegetation. They often form pairs or small groups, although much larger flocks may gather where food is plentiful. Their slow, graceful movements on water contrast with their surprisingly powerful flight, during which the white flight feathers are particularly noticeable.',
    'image': 'BlackSwan1.jpg',
    'quick_facts': {
        'family': 'Anatidae',
        'size': '120–142 cm',
        'weight': 'Approximately 3.7–9 kg',
        'wingspan': 'Approximately 1.6–2 m',
        'diet': 'Mainly aquatic plants, algae and submerged vegetation; occasionally grazes on land.',
        'habitat': 'Freshwater lakes, lagoons, marshes, estuaries and shallow coastal wetlands.',
        'behaviour': 'Usually occurs in pairs or groups. Feeds by reaching underwater vegetation with its long neck and may gather in large flocks.',
        'activity': 'Diurnal',
        'nesting': 'Builds a large, untidy mound of reeds and grasses, usually on a small island or floating in shallow water.',
        'breeding_season': 'February–May in northern Australia and June–September in southern Australia.',
        'clutch_size': 'Variable; may reach 10 eggs.',
        'call': 'A range of trumpeting, bugling and hissing sounds; the bird is not entirely silent despite its elegant appearance.',
        'lifespan': 'Can live for several decades, although wild longevity varies.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Freshwater and coastal wetlands throughout much of Australia.'
    },
    'similar_birds': 'The Mute Swan is the most obvious comparison in places where both species occur, but it is predominantly white and has an orange bill with a black knob at its base. The Whooper Swan and Bewick’s Swan are also white, with yellow and black bills rather than the Black Swan’s red one. The Black-necked Swan of South America has a white body and a black neck, almost the reverse of the Black Swan’s colour pattern. The Australian Black Duck is much smaller, has mottled brown plumage and lacks the long neck and heavy body of a swan. Young Black Swans can be confused with other greyish waterbirds at a distance, but their long necks and swan-like proportions remain useful clues. In flight, the broad white flight feathers are especially distinctive. The combination of an almost entirely black body, red bill and long curved neck makes the adult Black Swan unmistakable.',
    'sources': [
        'https://australian.museum/learn/animals/birds/black-swan/'
    ]
},

{
    'name': 'Sardinian Warbler',
    'scientific': 'Curruca melanocephala',
    'description': 'The Sardinian Warbler is a small, active Mediterranean songbird usually associated with dense scrub and low, bushy vegetation. The adult male has a dark blackish head, a grey back, pale underparts and a conspicuous red eye-ring. The female is browner above, with a brownish-grey head and a less contrasting appearance, although the reddish eye-ring remains a useful feature. Both sexes have a relatively sturdy bill and a long tail that is frequently flicked while the bird moves through shrubs. It feeds mainly on insects and other small invertebrates during the breeding season, but also takes berries and other fruits, particularly in autumn and winter. Sardinian Warblers are restless and often remain concealed inside bushes, revealing themselves through their calls or brief movements between branches. Their natural range is centred on the Mediterranean region, where they are characteristic birds of scrubland, gardens and woodland edges.',
    'image': 'SardinianWarbler1.jpg',
    'quick_facts': {
        'family': 'Sylviidae',
        'size': 'Approximately 13–14 cm',
        'weight': 'Approximately 12–15 g',
        'wingspan': 'A dependable wingspan figure was not established in the sources consulted.',
        'diet': 'Insects, spiders, small invertebrates and berries.',
        'habitat': 'Mediterranean scrub, maquis, gardens, hedgerows, woodland edges and dense low vegetation.',
        'behaviour': 'Active and rather secretive, frequently moving inside shrubs and flicking its tail. Often detected by its calls.',
        'activity': 'Diurnal',
        'nesting': 'Builds a cup-shaped nest in dense shrubs or low vegetation.',
        'breeding_season': 'Generally spring and early summer in its Mediterranean breeding range.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A mixture of harsh chattering notes and short, varied warbling phrases.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Mediterranean Europe, North Africa and parts of the Middle East; only an occasional visitor farther north.'
    },
    'similar_birds': 'The Sardinian Warbler can be confused with other Mediterranean members of the genus Curruca. The Blackcap has a more rounded appearance and a distinctive black cap in males or reddish-brown cap in females, rather than the Sardinian Warbler’s dark head and red eye-ring. The Whitethroat has a pale throat, chestnut-edged wings and a more contrasting grey head in the male. The Spectacled Warbler is smaller and has a different facial pattern, including a more noticeable pale eye-ring. The Subalpine Warbler has a different combination of head, throat and underpart colours, and its breeding male often shows a pinkish throat. Female Sardinian Warblers are less distinctive than males, so their eye-ring, structure and behaviour become particularly important. The male’s dark hood and red eye-ring are the strongest identification features. Its preference for thick Mediterranean scrub is also useful when separating it from warblers that favour reeds or taller woodland.',
    'sources': [
        'https://www.bto.org/learn/about-birds/birdfacts/sardinian-warbler'
    ]
},

{
    'name': 'Sarus Crane',
    'scientific': 'Antigone antigone',
    'description': 'The Sarus Crane is an enormous wetland bird and the tallest flying bird in the world. Adults are predominantly grey, with a long neck, long reddish legs and a largely bare red head and upper neck. A small pale patch around the ear contrasts with the red skin, while the flight feathers are dark and become visible when the bird spreads its broad wings. The sexes look alike, although males are generally larger. Sarus Cranes are usually seen in pairs or small family groups, often walking slowly through wetlands, flooded fields and agricultural landscapes. Their diet is varied and includes aquatic plants, grains, insects, small vertebrates and other invertebrates. Pairs perform elaborate courtship displays involving bows, leaps and loud calls, and their powerful trumpeting duet can carry across open wetlands. Unlike many cranes, Indian populations are largely resident rather than undertaking long-distance seasonal migrations.',
    'image': 'SarusCrane1.jpg',
    'quick_facts': {
        'family': 'Gruidae',
        'size': 'Approximately 152–180 cm tall',
        'weight': 'Approximately 6–12 kg',
        'wingspan': 'Approximately 220–250 cm',
        'diet': 'Aquatic vegetation, roots, tubers, grains, insects, molluscs, amphibians and small vertebrates.',
        'habitat': 'Marshes, floodplains, shallow lakes, flooded agricultural fields, ponds and wet grassland.',
        'behaviour': 'Usually seen in pairs or small groups. Performs elaborate courtship dances and loud unison calling.',
        'activity': 'Diurnal',
        'nesting': 'Builds a large mound of reeds and vegetation in shallow water or marshy ground.',
        'breeding_season': 'Mainly during the monsoon season in India, commonly June–September, although local conditions can alter the timing.',
        'clutch_size': 'Usually 1–3 eggs, most commonly 2.',
        'call': 'A powerful, far-carrying trumpeting call, frequently produced in synchronised duets by pairs.',
        'lifespan': 'Can live for several decades; exact typical wild longevity is difficult to establish.',
        'conservation_status': 'Vulnerable',
        'where_to_find': 'Mainly northern and central India, especially wetlands and agricultural landscapes in Uttar Pradesh, Rajasthan and Gujarat.'
    },
    'similar_birds': 'The Brolga is the closest major comparison in Australia and has a similar grey body and red head, but its head pattern and distribution differ. The Common Crane is smaller and has a more extensive black-and-white head pattern, with a red crown patch rather than the Sarus Crane’s largely bare red head and upper neck. The Demoiselle Crane is much smaller and has a dark neck with long white plumes trailing behind the head. The White-necked Crane has a very different white neck and black body. The Sarus Crane is also considerably larger than most storks and herons, with a longer, straighter neck in flight. Its grey body, bare red head and upper neck, reddish legs and immense size form a distinctive combination. Its habit of occurring in pairs in agricultural wetlands is another useful clue, especially in northern India.',
    'sources': [
        'https://stateofindiasbirds.in/species/sarcra1/',
        'https://v1.wii.gov.in/node/2926',
        'https://animaldiversity.org/accounts/Grus_antigone/'
    ]
},

{
    'name': 'Scaly-breasted Munia',
    'scientific': 'Lonchura punctulata',
    'description': 'The Scaly-breasted Munia is a small, sociable finch-like bird found across much of South and Southeast Asia. Adults have warm brown upperparts, a stout bluish-grey bill and pale underparts covered in dark, crescent-shaped markings that resemble overlapping scales. The head and throat are generally darker brown, creating a clear contrast with the patterned breast and belly. Juveniles are much plainer, with buff-brown underparts and without the adult’s distinctive scaly pattern. These birds are strongly associated with grassy areas, fields and scrub where seeding grasses provide abundant food. They usually feed in small flocks, clambering among grass stems or descending to the ground to collect seeds. Their soft calls and close-knit flocking behaviour make them familiar sights in gardens, farmland and open countryside.',
    'image': 'Scaly-BreastedMunia1.jpg',
    'quick_facts': {
        'family': 'Estrildidae',
        'size': 'Approximately 11–12 cm',
        'weight': 'Approximately 10–14 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Mainly grass seeds and other small seeds; occasionally takes insects and other tiny invertebrates.',
        'habitat': 'Grassland, scrub, agricultural fields, plantations, gardens and open woodland edges.',
        'behaviour': 'Highly social, usually feeding in small flocks and gathering in larger groups outside the breeding season.',
        'activity': 'Diurnal',
        'nesting': 'Builds a large domed nest from grass and other plant material, often in a shrub, tree or tall grass.',
        'breeding_season': 'Varies geographically and is influenced by rainfall and the availability of seeding grasses.',
        'clutch_size': 'Usually 4–6 eggs.',
        'call': 'Soft, high-pitched chirps and twittering notes, often given continuously by feeding flocks.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Grassland, farmland, scrub and gardens throughout India, including Kerala.'
    },
    'similar_birds': 'The Indian Silverbill is a close comparison in many Indian gardens, but it has a much plainer pale body and lacks the Scaly-breasted Munia’s dark scalloped markings. The White-rumped Munia has a conspicuous white rump and a different pattern of brown and black plumage. The Tricoloured Munia has a more sharply divided black, white and chestnut pattern. The Black-headed Munia has a dark head and a more strongly contrasting body. Juvenile Scaly-breasted Munias can be especially difficult to identify because they lack the adult scale pattern and resemble other young munias. The adult’s dark brown upperparts and finely marked pale underparts are the most reliable features. Its habit of travelling in small, noisy flocks through seeding grass is also useful when identifying it in the field.',
    'sources': [
        'https://datazone.birdlife.org/species/factsheet/scaly-breasted-munia-lonchura-punctulata',
        'https://stateofindiasbirds.in/species/kl-nutman/',
        'https://www.allaboutbirds.org/guide/scaly-breasted_munia/overview'
    ]
},

{
    'name': 'Scarlet Tanager',
    'scientific': 'Piranga olivacea',
    'description': 'The Scarlet Tanager is a striking migratory songbird of eastern North American forests. During the breeding season, the adult male is brilliant scarlet-red with jet-black wings and tail, making him one of the most vivid birds in the woodland canopy. The female is olive-yellow above and yellowish below, with darker wings, and is much harder to spot among leaves. Males lose their bright red breeding plumage after the breeding season and become yellow-green, resembling females in general appearance. Scarlet Tanagers spend much of their time high in the forest canopy, where they search leaves and branches for insects. They also eat berries and fruit, particularly during migration. Their rich, somewhat burry song can sound surprisingly similar to that of an American Robin, although the tanager’s calls and song structure are distinctive to experienced listeners.',
    'image': 'ScarletTanager1.jpg',
    'quick_facts': {
        'family': 'Cardinalidae',
        'size': 'Approximately 16–17 cm',
        'weight': 'Approximately 23–38 g',
        'wingspan': 'Approximately 25–29 cm',
        'diet': 'Insects, caterpillars, beetles, spiders, berries and fruit.',
        'habitat': 'Mature deciduous and mixed forests, particularly where a high canopy provides abundant feeding opportunities.',
        'behaviour': 'Usually forages high in the canopy, gleaning insects from leaves and branches. Migrates to South America for the non-breeding season.',
        'activity': 'Diurnal',
        'nesting': 'Builds a shallow cup-shaped nest on a horizontal branch, usually high in a tree.',
        'breeding_season': 'May–July in its North American breeding range.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A rich, burry song resembling a hoarse version of the American Robin’s song, with a sharp chick-burr call note.',
        'lifespan': 'A typical wild lifespan is not firmly established; some banded birds have survived for several years.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Eastern North American forests during the breeding season; northern South America during migration and winter.'
    },
    'similar_birds': 'The Summer Tanager is another red North American songbird, but the adult male is entirely red rather than having black wings and tail. The male Western Tanager has a yellow body, black wings and a red head, producing a different colour pattern. The male Northern Cardinal has a prominent crest, a much heavier bill and red plumage across the body. The male Vermilion Flycatcher is smaller and has a different body shape, with a more conspicuous upright posture. Female Scarlet Tanagers can resemble female orioles or other yellow-green woodland birds, but their bill shape and overall structure help separate them. The male’s scarlet body and black wings are unmistakable when seen clearly. Remember that autumn males lose their bright red appearance, so season and plumage must be considered together.',
    'sources': [
        'https://www.allaboutbirds.org/guide/Scarlet_Tanager'
    ]
},

{
    'name': 'Secretarybird',
    'scientific': 'Sagittarius serpentarius',
    'description': 'The Secretarybird is an extraordinary African bird of prey that spends much of its time walking across open ground rather than hunting from the air. It has an unusually tall, crane-like body, long grey legs, a hooked bill and a distinctive crest of long black feathers at the back of its head. The body is mostly grey, while the flight feathers and thighs are black, creating a striking contrast when the bird spreads its wings. Its long legs are adapted for walking and delivering powerful kicks, which it uses to subdue prey on the ground. Snakes are among its best-known prey, but it also eats insects, rodents, lizards and other small animals. Secretarybirds inhabit open savannas and grasslands where vegetation is low enough for them to see prey while walking. They roost and nest in trees, and their broad wings allow them to fly strongly despite their terrestrial lifestyle.',
    'image': 'Secretarybird1.jpg',
    'quick_facts': {
        'family': 'Sagittariidae',
        'size': 'Approximately 112–152 cm tall',
        'weight': 'Approximately 2.3–4.3 kg',
        'wingspan': 'Approximately 200–220 cm',
        'diet': 'Snakes, lizards, rodents, insects and other small animals.',
        'habitat': 'Open savanna, grassland and lightly wooded plains, especially areas with scattered trees.',
        'behaviour': 'Hunts mainly on foot, walking through grassland and striking prey with its powerful legs. Roosts and nests in trees.',
        'activity': 'Diurnal',
        'nesting': 'Builds a large platform of sticks in the crown of a tree, often an acacia.',
        'breeding_season': 'Can breed at different times of year depending on rainfall and food availability.',
        'clutch_size': 'Usually 1–3 eggs.',
        'call': 'Usually quiet, but gives low croaks, groans and clucking notes during courtship and territorial interactions.',
        'lifespan': 'Approximately 10–15 years in the wild is reported; captive birds may live longer.',
        'conservation_status': 'Endangered',
        'where_to_find': 'Open grasslands and savannas south of the Sahara, across parts of eastern, western and southern Africa.'
    },
    'similar_birds': 'The Secretarybird is unlikely to be confused with another bird when seen well because of its extraordinary proportions. The Grey Crowned Crane is also tall and long-legged, but has a rounded body, a colourful golden crown and a different neck and bill shape. The Kori Bustard is a large African ground bird, but it is much heavier and lacks the Secretarybird’s long legs and hooked bill. The Southern Ground Hornbill is also a terrestrial bird, but it has a massive bill and bare red facial skin. The Marabou Stork has long legs and a large body but is much bulkier, with a huge bill and a bare head. The Secretarybird’s long black crest, grey body, black thigh feathers and eagle-like head are its strongest identification features. Its habit of hunting while walking across open grassland is equally distinctive.',
    'sources': [
        'https://animals.sandiegozoo.org/animals/secretary-bird',
        'https://ielc.libguides.com/sdzg/factsheets/secretarybird/characteristics'
    ]
},

{
    'name': 'Shikra',
    'scientific': 'Accipiter badius',
    'description': 'The Shikra is a small, agile hawk found across much of Africa and southern Asia. Adults have grey upperparts, pale underparts with fine reddish-brown barring and a long, narrow tail marked with several dark bands. The male usually has reddish eyes, while the female has more yellowish or orange eyes and is slightly larger. Juveniles are browner above and heavily streaked below, giving them a different appearance from adults. Shikras are adaptable hunters and occur in woodland, farmland, scrub and even urban neighbourhoods where trees and small prey are available. They feed on small birds, lizards, rodents, insects and other small animals, often launching sudden attacks from concealed perches. Their short, rounded wings and long tail allow them to manoeuvre rapidly through trees and other confined spaces.',
    'image': 'Shikra1.jpg',
    'quick_facts': {
        'family': 'Accipitridae',
        'size': 'Approximately 26–30 cm',
        'weight': 'Approximately 100–200 g; females are generally heavier.',
        'wingspan': 'Approximately 50–65 cm',
        'diet': 'Small birds, lizards, rodents, insects and other small vertebrates.',
        'habitat': 'Open woodland, scrub, farmland, plantations, parks and tree-filled urban areas.',
        'behaviour': 'A fast, manoeuvrable ambush hunter that often watches from a perch before making a sudden attack.',
        'activity': 'Diurnal',
        'nesting': 'Builds a platform nest of twigs in a tree, often lined with grass.',
        'breeding_season': 'Often March–June in India, with regional variation.',
        'clutch_size': 'Usually 3–4 eggs.',
        'call': 'A repeated two-note whistle, often described as a high “pee-wee” call.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Woodland, farmland, gardens and urban areas throughout much of India, including Kerala.'
    },
    'similar_birds': 'The Besra is a close relative and can be difficult to separate, but it is generally darker and more heavily marked below, with different proportions and a more restricted distribution. The Eurasian Sparrowhawk is larger in many populations and has a more pronounced head projection and different underpart markings. The Crested Goshawk is much larger and has a noticeable crest. The Common Kestrel has pointed wings and a different hovering flight, while the Shikra usually uses short bursts of rapid flight through trees. The Oriental Honey-buzzard has a broader body and longer wings, and is not built like a small accipiter. Juvenile Shikras can resemble other young hawks because of their brown upperparts and streaked underparts. Adult Shikras are best identified by their grey upperparts, finely barred pale underparts, long banded tail and relatively small size.',
    'sources': [
        'https://neeriathome.neeri.res.in/biodiversity/Shikra.php',
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf'
    ]
},

{
    'name': 'Silver Gull',
    'scientific': 'Chroicocephalus novaehollandiae',
    'description': 'The Silver Gull is a familiar coastal bird of Australia, often seen around beaches, harbours, fishing boats and urban waterfronts. Adults have a white head, neck, tail and underparts, with a pale grey back and wings tipped with black. The bill, legs and eye-ring are bright orange-red, giving the bird a distinctive appearance. During the non-breeding season, adults develop darker markings around the head, while juveniles are mottled brown and take several years to acquire full adult plumage. Silver Gulls are opportunistic feeders and consume fish, crustaceans, insects, scraps and other food that they can obtain. They are highly adaptable and often gather in large flocks around human settlements, where discarded food is readily available. Their loud, repeated calls and confident behaviour make them one of Australia\'s most familiar gulls.',
    'image': 'SilverGull1.jpg',
    'quick_facts': {
        'family': 'Laridae',
        'size': '40–45 cm',
        'weight': 'Approximately 190–400 g',
        'wingspan': 'A dependable wingspan range was not established in the sources consulted.',
        'diet': 'Fish, crustaceans, insects, marine invertebrates, scraps and other available food.',
        'habitat': 'Coastal waters, beaches, estuaries, harbours, islands, lakes and urban waterfronts.',
        'behaviour': 'Social and opportunistic, often feeding in flocks and scavenging around fishing boats and human settlements.',
        'activity': 'Diurnal',
        'nesting': 'Builds a shallow nest from vegetation and other materials on the ground, usually on an island or other protected site.',
        'breeding_season': 'Generally August–December in southern Australia, with regional variation.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A loud, harsh, repeated series of gull-like cries and chatter.',
        'lifespan': 'Some individuals have lived for more than 20 years.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Coastal Australia, including beaches, harbours, islands and urban waterfronts.'
    },
    'similar_birds': 'The Pacific Gull is much larger and has a heavier bill, with a more imposing appearance and a different pattern of black and white plumage. The Kelp Gull is also larger and has a darker back and wings. The Black-headed Gull has a different seasonal head pattern and is generally smaller, with a red bill and legs. The Brown-headed Gull is a winter visitor to parts of South Asia and has a dark brown hood during the breeding season. The Common Tern is slimmer, with longer pointed wings and a more deeply forked tail. Juvenile Silver Gulls are mottled brown and can look quite different from adults, but their overall gull shape and developing red bill help identify them. The adult\'s white head, pale grey back, black wing tips and orange-red bill and legs are the main field marks.',
    'sources': [
        'https://australian.museum/learn/animals/birds/silver-gull/',
        'https://birdlife.org.au/bird-profiles/silver-gull/'
    ]
},

{
    'name': 'Small Minivet',
    'scientific': 'Pericrocotus cinnamomeus',
    'description': 'The Small Minivet is a small, slender songbird of open woodland, scrub and lightly forested landscapes across the Indian subcontinent and parts of Southeast Asia. The adult male has a grey head and upperparts, with orange underparts, orange wing patches and an orange rump. The female is more yellow than orange, with yellow markings on the wings, rump and underparts. Both sexes have a slender dark bill and a relatively long tail. Small Minivets are active insect-eaters, often searching through foliage or making short flights to catch insects in the air. They commonly travel in pairs or small flocks, sometimes joining mixed-species feeding groups. Their delicate whistles and quick movements make them characteristic birds of thorn scrub and open woodland.',
    'image': 'SmallMinivet1.jpg',
    'quick_facts': {
        'family': 'Campephagidae',
        'size': 'Approximately 16 cm',
        'weight': 'A reliable species-specific weight range was not established in the sources consulted.',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Mainly insects and other small arthropods, caught from foliage or in short aerial pursuits.',
        'habitat': 'Thorn scrub, dry woodland, open forest, plantations and tree-lined agricultural areas.',
        'behaviour': 'Usually seen in pairs or small flocks, actively searching foliage for insects and making short sallies after flying prey.',
        'activity': 'Diurnal',
        'nesting': 'Builds a small cup-shaped nest high in a tree, using fine twigs and spider webs.',
        'breeding_season': 'Varies geographically; often spring and early summer in parts of India.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'High, thin whistles and short repeated notes.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Open woodland, scrub and plantations across much of India.'
    },
    'similar_birds': 'The Orange Minivet is larger and has a more extensive orange pattern, particularly on the wings and underparts. The Scarlet Minivet is much more colourful, with a black head and bright scarlet or orange-red markings in the male. The Long-tailed Minivet has a noticeably longer tail and a different pattern of colour on the body. The White-bellied Minivet has a pale belly and a different combination of grey and dark markings. Female minivets can be difficult to identify because several species have yellow rather than orange markings. The Small Minivet is comparatively small and slender, with a grey head and limited orange or yellow patches. Its preference for open scrub and its habit of moving in small groups are useful supporting clues.',
    'sources': [
        'https://neeriathome.neeri.res.in/biodiversity/smallMinivets.php'
    ]
},

{
    'name': 'Southern Cassowary',
    'scientific': 'Casuarius casuarius',
    'description': 'The Southern Cassowary is a massive, flightless bird of tropical rainforests in northeastern Australia and New Guinea. Its body is covered in coarse, black, hair-like feathers, while the head and upper neck are bright blue and the lower neck is red. Two fleshy red wattles hang from the front of the neck, and a large helmet-like casque rises from the top of the head. The casque is made of a keratin-like outer covering over a lighter internal structure, and its exact function is still debated. The cassowary has powerful legs with three toes and is capable of moving quickly through dense forest. It feeds mainly on fallen fruit, swallowing many fruits whole and dispersing their seeds through the forest. The species is generally solitary, and the male takes responsibility for incubating the eggs and caring for the young.',
    'image': 'SouthernCassowary1.jpg',
    'quick_facts': {
        'family': 'Casuariidae',
        'size': '150–200 cm',
        'weight': 'Approximately 30–70 kg, with females generally larger.',
        'wingspan': 'Not applicable; the Southern Cassowary is flightless.',
        'diet': 'Mainly fallen fruit; also consumes fungi, insects, small vertebrates and other forest-floor foods.',
        'habitat': 'Tropical rainforest, swamp forest and dense forest margins.',
        'behaviour': 'Usually solitary and spends much of its time walking through forest undergrowth in search of fallen fruit.',
        'activity': 'Diurnal, with activity varying according to local conditions.',
        'nesting': 'The female lays eggs in a shallow ground nest; the male incubates them and raises the chicks.',
        'breeding_season': 'Varies with rainfall and food availability, with breeding often occurring during the cooler or drier months in parts of Australia.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A very deep, low-frequency booming or rumbling sound that can be felt as much as heard.',
        'lifespan': 'Can live for several decades; precise wild longevity is difficult to establish.',
        'conservation_status': 'Least Concern globally; threatened by habitat loss and other regional pressures.',
        'where_to_find': 'Tropical rainforests of northeastern Queensland, Australia, and New Guinea.'
    },
    'similar_birds': 'The Northern Cassowary is closely related and also has a helmet-like casque, blue skin and red wattles, but its neck colour pattern differs. The Dwarf Cassowary is much smaller and has a less prominent casque. The Emu is another large Australian flightless bird, but it is taller and more slender, with shaggy brown plumage and no bright blue neck or casque. The Southern Cassowary is also sometimes confused with an ostrich in general descriptions, but the ostrich is much larger and has a long bare neck and two-toed feet. The male Southern Cassowary is generally smaller than the female, an unusual pattern among large birds. Its black body, blue and red neck, paired wattles and prominent casque form a combination found in no other Australian bird. Its rainforest habitat and fruit-eating role also distinguish it from the more open-country emu.',
    'sources': [
        'https://australian.museum/learn/animals/birds/southern-cassowary/'
    ]
},

{
    'name': 'Spotted Dove',
    'scientific': 'Spilopelia chinensis',
    'description': 'The Spotted Dove is a medium-sized dove native to southern and eastern Asia and introduced to several other regions. Its body is warm pinkish-brown, with a greyish head and a distinctive black patch on the back and sides of the neck covered in small white spots. The wings are brown with darker markings, while the tail is long and shows white corners when spread in flight. Both sexes are similar, although juveniles are duller and lack the fully developed spotted neck patch. Spotted Doves are common in gardens, parks, farmland and open woodland, where they forage mainly on the ground for seeds and grains. They are often seen singly or in pairs, but may gather in larger groups where food is plentiful. Their low, repeated cooing is a familiar sound in many towns and villages across their range.',
    'image': 'SpottedDove1.jpg',
    'quick_facts': {
        'family': 'Columbidae',
        'size': 'Approximately 28–32 cm',
        'weight': 'Approximately 100–150 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Seeds, grains, fallen fruit and other plant material; occasionally small invertebrates.',
        'habitat': 'Gardens, parks, farmland, scrub, open woodland and human settlements.',
        'behaviour': 'Usually feeds on the ground in pairs or small groups, walking steadily while searching for seeds.',
        'activity': 'Diurnal',
        'nesting': 'Builds a loose platform of sticks in a tree, shrub or other sheltered location.',
        'breeding_season': 'Can breed throughout the year in favourable conditions; activity often peaks in the warmer months.',
        'clutch_size': 'Usually 2 eggs.',
        'call': 'A low, repeated cooing call, often rendered as a soft “coo-coo-croo”.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Gardens, parks, farmland and open habitats throughout India, including Kerala.'
    },
    'similar_birds': 'The Laughing Dove is smaller and has a more delicate appearance, with a pinkish head and a black-and-white chequered patch on the sides of the neck. The Eurasian Collared Dove is paler and has a narrow black half-collar rather than the Spotted Dove’s broad white-spotted patch. The Oriental Turtle Dove is generally larger and has a different pattern on the sides of the neck and wings. The Rock Pigeon is bulkier, with a shorter tail and a different range of plumage patterns. The Spotted Dove’s long tail and pinkish-brown body help distinguish it from smaller doves. Juveniles lack the adult neck spots, so their overall shape and developing markings should be considered. The black neck patch filled with small white spots is the most useful feature when identifying an adult.',
    'sources': [
        'https://www.allaboutbirds.org/guide/Spotted_Dove/',
        'https://www.birdlife.org.au/bird-profiles/spotted-dove/',
        'https://www.ainpvpm.in/Archive/Technical%20Bulletin/Birds%20of%20agricultural%20importance%20in%20Kerla.pdf'
    ]
},

{
    'name': 'Spotted Owlet',
    'scientific': 'Athene brama',
    'description': 'The Spotted Owlet is a small, compact owl found across much of the Indian subcontinent and neighbouring regions. Its upperparts are grey-brown and covered in conspicuous white spots, while the underparts are pale with brown streaks. The rounded head has large yellow eyes, pale eyebrows and a small hooked bill. Unlike many larger owls, it frequently occupies open habitats and areas close to people, including farmland, villages, gardens and the edges of towns. Although mainly nocturnal and crepuscular, it is often seen during daylight hours, especially when perched near its roosting cavity. It feeds on insects, small rodents, lizards and other small animals, and may be mobbed by smaller birds when discovered resting in a tree. Its loud, chattering calls are particularly noticeable around dusk and during the breeding season.',
    'image': 'SpottedOwlet1.jpg',
    'quick_facts': {
        'family': 'Strigidae',
        'size': 'Approximately 20–21 cm',
        'weight': 'Approximately 100–150 g; published estimates vary.',
        'wingspan': 'A reliable wingspan figure was not established in the sources consulted. Published wing measurements are wing length, not wingspan.',
        'diet': 'Insects, spiders, small rodents, lizards, small birds and other small animals.',
        'habitat': 'Open woodland, farmland, plantations, villages, gardens and urban areas.',
        'behaviour': 'Mainly nocturnal but often active during daylight. Frequently roosts in tree cavities and may be mobbed by smaller birds.',
        'activity': 'Mainly nocturnal and crepuscular; sometimes diurnal.',
        'nesting': 'Nests in tree cavities, holes in buildings or other sheltered cavities, often using little or no nesting material.',
        'breeding_season': 'Often November–April in parts of India, with regional variation.',
        'clutch_size': 'Usually 3–4 eggs.',
        'call': 'A loud, harsh churring and chuckling series, often repeated around dawn and dusk.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Open countryside, villages, farmland, gardens and tree-lined settlements across India.'
    },
    'similar_birds': 'The Jungle Owlet is a close relative but has a more barred appearance on the underparts and a different pattern on the upperparts. The Asian Barred Owlet is larger and has more extensive barring, along with a different facial pattern. The Collared Owlet is smaller and has a more distinct collar and different head markings. The Brown Hawk-Owl is much larger and more slender, with a longer tail and a different facial appearance. The Little Owl, found in parts of Europe and western Asia, is also small but has a different distribution and plumage pattern. The Spotted Owlet’s white spots on the crown and upperparts, brown-streaked underparts and large yellow eyes are the main field marks. Its tendency to perch near buildings and open farmland during daylight is also useful when identifying it.',
    'sources': [
        'https://dfe.gov.in/uploads/documents/chidiya-the-flight-of-colors-publication-01-07-2023.pdf',
        'https://neeriathome.neeri.res.in/biodiversity/SpottedOwlets.php',
        'https://www.elafoundation.org/ela/wp-content/uploads/2017/03/Fact-file-5_Spotted-Owlett.pdf'
    ]
},

{
    'name': 'Stork-billed Kingfisher',
    'scientific': 'Pelargopsis capensis',
    'description': 'The Stork-billed Kingfisher is a large, powerful kingfisher found across South and Southeast Asia. Its most striking feature is its enormous red bill, which is exceptionally heavy for a kingfisher and gives the bird its name. The head and underparts are warm chestnut, the throat is pale, and the upperparts are blue-green, with darker wings and a broad tail. The legs are bright red, while the large head and sturdy body give it a noticeably bulky appearance. It usually hunts from a prominent perch above water, waiting for fish, frogs, crabs and other prey before diving or dropping down to seize them. Unlike some smaller kingfishers, it also hunts away from water and may take lizards, insects and small birds. It inhabits wooded riversides, mangroves, lakes and other waterside environments where suitable perches are available.',
    'image': 'Stork-BilledKingfisher1.jpg',
    'quick_facts': {
        'family': 'Alcedinidae',
        'size': 'Approximately 35–38 cm',
        'weight': 'Approximately 200–350 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Fish, frogs, crabs, aquatic invertebrates, lizards, insects and occasionally small birds.',
        'habitat': 'Wooded rivers, lakes, mangroves, estuaries, ponds and forested wetlands.',
        'behaviour': 'Usually hunts from a prominent perch, dropping onto prey below. Can also hunt away from water.',
        'activity': 'Diurnal',
        'nesting': 'Excavates a tunnel in an earthen bank, ending in a nesting chamber.',
        'breeding_season': 'Varies geographically; breeding often coincides with local dry or early wet seasons.',
        'clutch_size': 'Usually 2–5 eggs.',
        'call': 'A loud, harsh, repeated cackling or rattling call.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Wooded waterways, mangroves, ponds and wetlands across much of India, including Kerala.'
    },
    'similar_birds': 'The White-throated Kingfisher is smaller and has a chestnut head, bright blue wings and a prominent white throat, while the Stork-billed Kingfisher has a much larger bill and a more massive body. The Black-capped Kingfisher has a black crown and a different pattern of white and chestnut plumage. The Brown-winged Kingfisher is associated with mangroves and has a darker head and body. The Pied Kingfisher is much smaller and black-and-white, often hovering above water. The Common Kingfisher is tiny by comparison, with vivid blue upperparts and orange underparts. The Stork-billed Kingfisher’s enormous red bill, chestnut head and underparts, blue-green upperparts and red legs are its defining combination. Its habit of sitting motionless on a riverside branch before making a sudden dive is another useful identification clue.',
    'sources': [
        'https://stateofindiasbirds.in/species/stbkin1/',
        'https://stateofindiasbirds.in/species/2023/kl-stbkin1/'
    ]
},

{
    'name': 'Sulphur-crested Cockatoo',
    'scientific': 'Cacatua galerita',
    'description': 'The Sulphur-crested Cockatoo is a large, noisy white parrot native to Australia and nearby islands. Its plumage is predominantly white, with a bright sulphur-yellow crest that can be raised into a dramatic fan when the bird is excited, alarmed or displaying. The underside of the wings and tail also has a yellow wash, while the strong bill and feet are dark grey. Males and females look very similar, although eye colour can help distinguish adults at close range. These cockatoos are highly intelligent and social, often gathering in large flocks in woodland, farmland, parks and urban areas. They feed on seeds, nuts, roots, berries and other plant material, and may forage on the ground as well as in trees. Their loud screeches carry over long distances and make them difficult to miss wherever they occur.',
    'image': 'Sulphur-CrestedCockatoo1.jpg',
    'quick_facts': {
        'family': 'Cacatuidae',
        'size': '45–50 cm',
        'weight': 'Approximately 500–900 g',
        'wingspan': 'Approximately 90–105 cm',
        'diet': 'Seeds, nuts, roots, berries, fruits, buds and other plant material.',
        'habitat': 'Woodland, forest edges, farmland, parks, gardens and urban areas.',
        'behaviour': 'Highly social and intelligent, often gathering in noisy flocks and using its crest during displays.',
        'activity': 'Diurnal',
        'nesting': 'Nests in large tree hollows, usually lining the cavity with wood chips.',
        'breeding_season': 'Varies geographically; often August–January in parts of Australia.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'Extremely loud, harsh screeches and repeated squawks.',
        'lifespan': 'Can live for several decades; captive birds have been recorded reaching around 80 years.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Eastern and northern Australia, including woodland, parks and suburban areas.'
    },
    'similar_birds': 'The Little Corella is smaller and lacks the large yellow crest, although it is also mostly white and often gathers in large flocks. The Long-billed Corella has a longer bill and a more noticeable red patch around the face and throat. The Yellow-tailed Black Cockatoo is much darker, with black plumage and yellow tail panels. The Major Mitchell’s Cockatoo has a pink body and a red-and-yellow crest rather than an entirely white body. The Galah is pink and grey, making it very different from the Sulphur-crested Cockatoo. The Yellow-crested Cockatoo is a close relative, but it is generally smaller and has a different distribution. The Sulphur-crested Cockatoo’s large white body, vivid yellow crest and loud calls make it relatively easy to recognise.',
    'sources': [
        'https://australian.museum/learn/animals/birds/sulphur-crested-cockatoo/'
    ]
},

{
    'name': 'Superb Fairywren',
    'scientific': 'Malurus cyaneus',
    'description': 'The Superb Fairywren is a small, active Australian songbird famous for the brilliant blue breeding plumage of the adult male. During the breeding season, the male develops a bright blue crown, ear-coverts and cheek patches, a black eye-stripe and a dark blue-black throat, contrasting with brown wings and a pale belly. Females and young birds are mostly brown, with a pale underside and a warm reddish-brown area around the eye. Males outside the breeding season may also lose much of their bright blue appearance. Superb Fairywrens usually move in small family groups through shrubs, grass and low vegetation, searching for insects and other tiny invertebrates. They have short, rounded wings and long tails, which they often hold upright while moving through cover. Their social system is unusually complex, with groups helping to raise young and frequent mating outside the main social pair.',
    'image': 'SuperbFairywren1.jpg',
    'quick_facts': {
        'family': 'Maluridae',
        'size': 'Approximately 14 cm, including the tail',
        'weight': 'Approximately 8–13 g',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Insects, spiders and other small invertebrates.',
        'habitat': 'Heathland, scrub, gardens, woodland edges and dense low vegetation.',
        'behaviour': 'Usually lives in small social groups and forages close to the ground. Males perform conspicuous displays during the breeding season.',
        'activity': 'Diurnal',
        'nesting': 'Builds a domed nest of grass and other fine plant material, usually low in dense vegetation.',
        'breeding_season': 'Mainly spring and summer, broadly July–January in parts of its range.',
        'clutch_size': 'Usually 3–4 eggs.',
        'call': 'A rapid, high-pitched series of trills and chirps.',
        'lifespan': 'A dependable typical wild lifespan is not established; survival varies substantially between individuals.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Southeastern Australia, including Tasmania, in heathland, scrub, gardens and woodland.'
    },
    'similar_birds': 'The Variegated Fairywren is a close relative, but the breeding male has a different pattern of blue, black and white, with a more contrasting tail and body. The Splendid Fairywren has a much more intensely blue breeding male, with a different arrangement of black and blue markings. The Red-backed Fairywren has a black body and a bright red back in the breeding male. The White-winged Fairywren has prominent white wing patches and a different blue-and-black pattern. Female Superb Fairywrens are brown and can be mistaken for other small scrub birds, but their long tails and family-group behaviour are useful clues. The breeding male’s bright blue crown, cheek patches and dark throat are unmistakable when seen well. Its habit of moving in small groups through low shrubs is also characteristic.',
    'sources': [
        'https://australian.museum/learn/animals/birds/superb-fairy-wren/'
    ]
},

{
    'name': 'Superb Lyrebird',
    'scientific': 'Menura novaehollandiae',
    'description': 'The Superb Lyrebird is a large, ground-dwelling Australian songbird best known for its extraordinary ability to imitate sounds. It has a brown body, rufous wings, strong legs and a long tail, with the adult male possessing a spectacular arrangement of specialised feathers shaped like a lyre. During courtship displays, the male raises and spreads these feathers over his body while singing and mimicking the sounds of other birds and its surroundings. Females and young males have long tails but lack the elaborate lyre-shaped feathers. The species lives in moist forests and rainforests of southeastern Australia, where it searches the forest floor for insects, spiders, worms and other small invertebrates. It scratches through leaf litter with its powerful feet, often leaving visible patches of disturbed ground. Despite its size, the lyrebird is secretive and may be heard long before it is seen.',
    'image': 'SuperbLyrebird1.jpg',
    'quick_facts': {
        'family': 'Menuridae',
        'size': 'Approximately 80–100 cm, including the tail of the male',
        'weight': 'Approximately 0.9–1.1 kg',
        'wingspan': 'A reliable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Insects, spiders, worms and other small invertebrates; occasionally seeds.',
        'habitat': 'Moist temperate forests, rainforests and dense forest undergrowth.',
        'behaviour': 'Forages on the forest floor by scratching through leaf litter. Males perform elaborate song and tail displays.',
        'activity': 'Diurnal',
        'nesting': 'The female builds a large domed nest, usually low in dense vegetation or against a tree or rock.',
        'breeding_season': 'Generally April–October, with some regional variation.',
        'clutch_size': 'Usually 1 egg.',
        'call': 'A remarkable mixture of whistles, calls and imitations of other birds and mechanical sounds.',
        'lifespan': 'Can live for many years; a reliable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Moist forests of southeastern mainland Australia and southern Tasmania.'
    },
    'similar_birds': 'The Albert’s Lyrebird is the closest relative and also has an elaborate tail, but it is smaller and has a more restricted range in northeastern New South Wales and southeastern Queensland. The Superb Lyrebird is larger and has a more elaborate lyre-shaped tail in the adult male. The Brush Turkey is another large ground-dwelling bird of Australian forests, but it has a bare head and a very different body shape. The Satin Bowerbird is also a forest songbird, but the male is glossy blue-black and builds a decorated bower rather than performing the lyrebird’s tail display. The male’s specialised tail feathers are the easiest identification feature, although females and young males lack them. Its large brown body, strong legs and habit of scratching through leaf litter are useful for identifying those less ornate birds. Its remarkable mimicry is a particularly distinctive behavioural characteristic.',
    'sources': [
        'https://australian.museum/learn/animals/birds/superb-lyrebird/',
        'https://birdlife.org.au/bird-profiles/superb-lyrebird/'
    ]
},

{
    'name': 'Tawny Frogmouth',
    'scientific': 'Podargus strigoides',
    'description': 'The Tawny Frogmouth is a nocturnal Australian bird often mistaken for an owl because of its large eyes, broad head and habit of resting motionless on branches. Its plumage is grey, brown and buff, heavily streaked and mottled with darker markings that resemble the texture of tree bark. It has a very broad, flattened bill surrounded by bristles, rather than the strongly hooked bill of a typical owl. During the day, it often sits upright against a branch with its body stretched out and its eyes partly closed, making it difficult to distinguish from a broken limb. At night, it hunts insects, spiders, small mammals, frogs and other small animals, usually by waiting on a perch and dropping onto prey. Tawny Frogmouths are widespread in woodland, forest, farmland and suburban gardens across Australia. Pairs often remain together for long periods and may reuse the same nesting territory.',
    'image': 'TawnyFrogmouth1.jpg',
    'quick_facts': {
        'family': 'Podargidae',
        'size': '34–53 cm',
        'weight': 'Approximately 200–650 g',
        'wingspan': 'Approximately 65–95 cm',
        'diet': 'Insects, spiders, small mammals, frogs, reptiles and other small animals.',
        'habitat': 'Woodland, open forest, scrub, farmland, parks and suburban gardens.',
        'behaviour': 'Nocturnal ambush hunter that often remains motionless against a branch during daylight.',
        'activity': 'Nocturnal',
        'nesting': 'Builds a loose platform of sticks on a horizontal branch, usually in a tree.',
        'breeding_season': 'Generally August–December in much of Australia, with regional variation.',
        'clutch_size': 'Usually 1–3 eggs.',
        'call': 'A deep, repetitive booming or growling call, often heard at night.',
        'lifespan': 'Can live for many years; precise typical wild longevity is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Woodland, open forest, parks and gardens across much of Australia.'
    },
    'similar_birds': 'The Papuan Frogmouth is a close relative, but it occurs mainly in New Guinea and northern Australia and has different plumage and facial proportions. The Marbled Frogmouth is smaller and has a different pattern of mottling, occurring in parts of northern Australia and New Guinea. Owls are the birds most often confused with Tawny Frogmouths, but owls have strongly hooked bills and powerful grasping feet with curved talons. The Tawny Frogmouth has a broad, flattened bill and relatively weak feet. The Australian Owlet-nightjar is much smaller and has a different head and body shape. The Common Nighthawk and other nightjars have longer wings and a more aerial feeding style. The Tawny Frogmouth’s bark-like plumage, wide bill and upright camouflage posture are the best features to look for.',
    'sources': [
        'https://australian.museum/learn/animals/birds/tawny-frogmouth/'
    ]
},

{
    'name': 'Wedge-tailed Eagle',
    'scientific': 'Aquila audax',
    'description': 'The Wedge-tailed Eagle is Australia’s largest living bird of prey and one of the largest eagles in the world. Adults are dark brown to almost black, with a long, distinctive wedge-shaped tail and broad wings adapted for soaring over open landscapes. Their legs are feathered down to the base of the toes, and the bill is pale pinkish or cream. Young birds are generally lighter brown, often with reddish tones on the head and wings, and darken gradually as they mature. Wedge-tailed Eagles are powerful hunters that take rabbits, small mammals, birds and reptiles, but they also feed extensively on carrion. They use rising warm air to soar over large territories while searching for food. Pairs maintain large territories and build enormous stick nests in tall trees or, in some regions, on cliffs.',
    'image': 'Wedge-TailedEagle1.jpg',
    'quick_facts': {
        'family': 'Accipitridae',
        'size': '87–105 cm',
        'weight': 'Approximately 3.2–5.3 kg; females are generally larger.',
        'wingspan': 'Approximately 200–230 cm',
        'diet': 'Rabbits, small mammals, birds, reptiles and carrion.',
        'habitat': 'Open woodland, grassland, farmland, forest edges, mountains and arid country.',
        'behaviour': 'Often soars high on thermal currents while searching for prey or carrion. Pairs defend large territories.',
        'activity': 'Diurnal',
        'nesting': 'Builds a large platform nest of sticks in a tall tree or occasionally on a cliff ledge.',
        'breeding_season': 'Generally May–September in southern Australia, with regional variation.',
        'clutch_size': 'Usually 1–2 eggs.',
        'call': 'A high-pitched whistle or series of calls, often given around the nest.',
        'lifespan': 'Can live for several decades; exact typical wild longevity varies.',
        'conservation_status': 'Least Concern globally',
        'where_to_find': 'Across mainland Australia and Tasmania, in open country and woodland.'
    },
    'similar_birds': 'The White-bellied Sea-Eagle is another enormous Australian raptor, but it has a white head, breast and belly, with a grey back and a different tail shape. The Little Eagle is much smaller and has shorter wings and a less pronounced wedge-shaped tail. The Brown Falcon is also brown but is considerably smaller and has a different flight profile. The Wedge-tailed Eagle can be confused with the Golden Eagle in regions where their ranges overlap, but the Golden Eagle has a different tail pattern and is not native to Australia. Young Wedge-tailed Eagles are paler and may be mistaken for other large raptors until their long wedge-shaped tails and proportions are examined. The feathered legs, pale bill and very long tail are useful identification features. Its enormous size and broad soaring wings make it particularly impressive in flight.',
    'sources': [
        'https://australian.museum/learn/animals/birds/wedge-tailed-eagle/',
        'https://birdlife.org.au/bird-profiles/wedge-tailed-eagle/'
    ]
},

{
    'name': 'Welcome Swallow',
    'scientific': 'Hirundo neoxena',
    'description': 'The Welcome Swallow is a small, graceful Australian swallow recognised by its long forked tail and swift, acrobatic flight. Its upperparts are metallic blue-black, while the forehead, throat and upper breast are reddish-brown. The remaining underparts are pale grey or whitish, creating a clear contrast with the darker back. The long outer tail feathers form pointed streamers, which are generally shorter in females and juveniles. Welcome Swallows feed almost entirely on flying insects, which they catch while darting and turning through the air. They occur in a wide variety of open habitats, including wetlands, farmland, beaches, parks and towns, and often gather in flocks where insects are abundant. Their mud nests are commonly attached to buildings, bridges, cliffs and other sheltered structures, making them familiar companions around human settlements.',
    'image': 'WelcomeSwallow1.jpg',
    'quick_facts': {
        'family': 'Hirundinidae',
        'size': 'Approximately 15 cm',
        'weight': 'Approximately 10–20 g',
        'wingspan': 'Approximately 30–35 cm',
        'diet': 'Flying insects, including flies, mosquitoes, beetles and other small aerial invertebrates.',
        'habitat': 'Open country, wetlands, beaches, farmland, parks, towns and other areas with abundant flying insects.',
        'behaviour': 'A fast, agile aerial feeder that catches insects in flight. Often gathers in flocks and perches on wires.',
        'activity': 'Diurnal',
        'nesting': 'Builds an open cup-shaped nest of mud and grass, lined with feathers, on a sheltered ledge or structure.',
        'breeding_season': 'Generally August–February in Australia, with regional variation.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'A mixture of soft twittering and warbling notes, with a sharp whistle when alarmed.',
        'lifespan': 'A typical wild lifespan is not firmly established; some banded birds survive for several years.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Widespread across Australia, especially open country, coastal areas and urban settlements.'
    },
    'similar_birds': 'The Barn Swallow is the closest familiar comparison, but it has a darker blue upperbody, a chestnut forehead and throat, and much longer tail streamers. The Red-rumped Swallow has a conspicuous reddish rump, while the Welcome Swallow has a dark blue-black rump. The Fairy Martin is smaller and has a pale rump and a different head pattern. The Tree Martin has a pale rump and lacks the Welcome Swallow’s chestnut throat. The White-backed Swallow has a more extensive white back and a different pattern of colour. The Welcome Swallow’s reddish forehead and throat, metallic blue-black upperparts and long forked tail are the main field marks. Its fast, twisting flight close to the ground or water is also characteristic.',
    'sources': [
        'https://australian.museum/learn/animals/birds/welcome-swallow/'
    ]
},

{
    'name': 'White Stork',
    'scientific': 'Ciconia ciconia',
    'description': 'The White Stork is a large, long-legged wading bird recognised by its mostly white plumage, black flight feathers and long red bill. Its legs are also bright red, and its broad wings make it an impressive sight when soaring over open country. The sexes are similar in appearance, although males are usually slightly larger. White Storks inhabit grassland, marshes, agricultural fields and other open landscapes where shallow water and small animals are available. They feed on insects, amphibians, reptiles, rodents and other small animals, and will also take carrion when opportunities arise. Many populations migrate between Europe and Africa, travelling along major flyways and often using thermal currents to reduce the effort of long-distance flight. White Storks frequently nest on rooftops, chimneys, trees and artificial platforms, sometimes returning to the same nesting sites year after year.',
    'image': 'WhiteStork1.jpg',
    'quick_facts': {
        'family': 'Ciconiidae',
        'size': '100–125 cm',
        'weight': 'Approximately 2.3–4.5 kg',
        'wingspan': 'Approximately 155–165 cm',
        'diet': 'Insects, amphibians, reptiles, small mammals, fish and carrion.',
        'habitat': 'Open wetlands, grassland, meadows, pastures, agricultural fields and settlements.',
        'behaviour': 'Often forages by walking through open fields and shallow water. Many populations migrate between Europe and Africa.',
        'activity': 'Diurnal',
        'nesting': 'Builds a very large stick nest on trees, rooftops, chimneys, towers or artificial platforms.',
        'breeding_season': 'Spring and summer in Europe, with timing varying across its wide range.',
        'clutch_size': 'Usually 3–5 eggs.',
        'call': 'Adults communicate mainly through bill-clattering, particularly at the nest.',
        'lifespan': 'Can live for several decades; exceptional individuals have approached 40 years.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Breeds across parts of Europe and western Asia; winters in Africa and parts of South Asia. In India, it is primarily a winter visitor and passage migrant.'
    },
    'similar_birds': 'The Asian Openbill is a common comparison in South Asia, but it has a greyish-white body and a distinctive gap between the mandibles of its bill. The Painted Stork has a heavier yellow bill, a pinkish breast band and a more patterned wing. The Black Stork is darker overall, with black upperparts and a white belly. The Woolly-necked Stork has a blackish body and a conspicuous white neck. The Oriental Stork is larger and has a more extensive black-and-white pattern, along with a different facial appearance. The White Stork’s clean white body, black flight feathers and bright red bill and legs are its most reliable features. In flight, its long neck is extended straight forward, unlike herons, which usually retract their necks into an S-shape.',
    'sources': [
        'https://www.bto.org/learn/about-birds/birdfacts/white-stork',
        'https://www.birdlife.org/news/2024/03/13/migratory-bird-of-the-month-white-stork/',
        'https://animaldiversity.org/accounts/Ciconia_ciconia/'
    ]
},
{
    'name': 'White-bellied Sea-Eagle',
    'scientific': 'Haliaeetus leucogaster',
    'description': 'The White-bellied Sea-Eagle is a large and powerful bird of prey associated with coastlines, estuaries and major inland waterways across South and Southeast Asia and Australasia. Adults have a striking combination of white and grey plumage: the head, neck, breast, belly and tail are white, while the back and upper wings are dark grey. The broad wings have conspicuous dark flight feathers, and the short, wedge-shaped tail is particularly noticeable when the bird is soaring. Its large hooked bill is grey with a darker tip, while its pale legs end in powerful feet equipped with long black talons. Young birds are predominantly brown and gradually acquire adult plumage over several years. White-bellied Sea-Eagles feed mainly on fish and other aquatic animals, but also hunt waterbirds, reptiles and mammals and readily take carrion. They often soar high above the water or perch in tall trees overlooking suitable feeding grounds. Established pairs generally maintain large territories throughout the year.',
    'image': 'White-BelliedSea-Eagle1.jpg',
    'quick_facts': {
        'family': 'Accipitridae',
        'size': '75–85 cm',
        'weight': 'Males approximately 2.5–3.7 kg; females approximately 2.8–4.2 kg.',
        'wingspan': 'Approximately 180–200 cm; some references give an upper range of about 220 cm.',
        'diet': 'Mainly fish, but also waterbirds, turtles, sea snakes, reptiles, mammals and carrion.',
        'habitat': 'Coastlines, estuaries, mangroves, islands, large lakes, rivers and other extensive wetlands.',
        'behaviour': 'Usually seen soaring over water or perched in a prominent tree. Pairs maintain territories and may reuse the same nest for many years.',
        'activity': 'Diurnal',
        'nesting': 'Builds a massive platform of sticks, usually high in a large tree near water, although cliffs and other sites may also be used.',
        'breeding_season': 'May–October in parts of Australia; timing varies across its extensive range.',
        'clutch_size': 'Usually 1–3 eggs, commonly 2.',
        'call': 'A loud, goose-like honking call, often heard during territorial displays and around the nest.',
        'lifespan': 'Can live for several decades; some Australian references report wild lifespans approaching 30 years.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Coastal India, Sri Lanka, Southeast Asia, Indonesia, New Guinea and Australia. In Kerala, look around large wetlands, estuaries and coastal waterways.'
    },
    'similar_birds': 'The Wedge-tailed Eagle is another enormous raptor, but it is predominantly brown and has a much longer, distinctly wedge-shaped tail. The White-tailed Eagle has a similar pale head and tail in adulthood, but its body proportions and distribution differ. The Pallas’s Fish Eagle is another fish-eating eagle of Asia, with a darker body and a different pattern of pale markings. The Osprey is considerably smaller and has a dark eye-stripe, white underparts and narrower wings. Juvenile White-bellied Sea-Eagles are particularly confusing because they lack the clean white-and-grey pattern of adults and are mostly brown. The adult’s white head and underparts, dark grey wings and short wedge-shaped tail provide the most useful combination of identification features. Its habit of soaring over coastal waters and rivers is another strong clue.',
    'sources': [
        'https://birdlife.org.au/bird-profiles/white-bellied-sea-eagle/',
        'https://australian.museum/learn/animals/birds/white-bellied-sea-eagle/'
    ]
},

{
    'name': 'White-breasted Waterhen',
    'scientific': 'Amaurornis phoenicurus',
    'description': 'The White-breasted Waterhen is a medium-sized rail commonly found around freshwater wetlands, ponds, marshes and flooded fields across South and Southeast Asia. Its most distinctive feature is the sharp contrast between its dark grey upperparts and its white face, throat and breast. The lower belly and undertail area are rich chestnut or cinnamon, while the bill is yellowish-green with a reddish base and the legs are yellow. Its body is laterally compressed, allowing it to move through dense reeds and waterside vegetation, and its long toes help it walk across soft mud and floating vegetation. Although it is an excellent swimmer when necessary, it often prefers to walk along the edges of water, searching for insects, seeds, small aquatic animals and other food. It is frequently seen in gardens and settlements where suitable wetland vegetation remains. Its loud, croaky calls are particularly noticeable around dawn, dusk and during the breeding season.',
    'image': 'White-BreastedWaterhen1.jpg',
    'quick_facts': {
        'family': 'Rallidae',
        'size': 'Approximately 28–33 cm',
        'weight': 'Approximately 180–300 g; recorded estimates vary.',
        'wingspan': 'A dependable species-specific wingspan measurement was not established in the sources consulted.',
        'diet': 'Insects, worms, molluscs, small fish, amphibians, seeds, shoots and other plant material.',
        'habitat': 'Marshes, ponds, lakesides, paddy fields, flooded grassland, drainage channels and vegetated urban wetlands.',
        'behaviour': 'Usually walks along the margins of water, probing mud and vegetation for food. Can swim and dive when disturbed.',
        'activity': 'Mainly diurnal, with activity often increasing during the cooler hours of the day.',
        'nesting': 'Builds a cup-shaped nest of grass and other vegetation, usually concealed in dense marsh plants close to water.',
        'breeding_season': 'Often April–October in parts of Kerala, although the season varies locally.',
        'clutch_size': 'Usually 2–6 eggs; clutches of 6 are commonly reported in some Indian populations.',
        'call': 'A loud, harsh, croaking series of notes, often repeated from cover.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Wetlands, ponds, paddy fields and marshy gardens throughout India, including Kerala.'
    },
    'similar_birds': 'The Slaty-breasted Rail has a more extensively barred or patterned breast and a different combination of grey and brown plumage. The Ruddy-breasted Crake is smaller and has a more uniformly reddish breast and face. The Watercock is larger and more secretive, with a different head and body pattern, especially in the male. The Common Moorhen has a darker body, a red frontal shield and a different bill pattern. The Purple Swamphen is much larger, with a purple-blue body and a conspicuous red bill and forehead shield. Juvenile White-breasted Waterhens are darker and lack the clean white breast of adults, so their overall shape and developing plumage should be considered. The adult\'s white face and breast, dark grey body and chestnut undertail are its most reliable field marks. Its habit of walking through reeds while flicking its short tail is also characteristic.',
    'sources': [
        'https://www.munisentzool.org/Issue/publish/breeding-ecology-of-the-white-breasted-waterhen-amaurornis-phoenicurus-in-the-wetland-habitats-of-kerala-india_14632',
        'https://dfe.gov.in/uploads/documents/25230doc_prakriti-vol1-issue13-2006-2023.pdf'
    ]
},

{
    'name': 'White-browed Fantail',
    'scientific': 'Rhipidura aureola',
    'description': 'The White-browed Fantail is a small, energetic insect-eating bird of the Indian subcontinent and parts of Southeast Asia. Its upperparts are generally grey-brown, while the underparts are paler, with darker markings across the breast. A conspicuous pale eyebrow runs above the eye and gives the species its name. Its long, dark tail has pale or white tips, which become especially visible when the bird spreads it into a fan. The bird is constantly moving, flicking its tail, opening and closing its wings and making short flights between branches. It feeds mainly on small insects, often catching them in brief aerial sallies before returning to a perch. White-browed Fantails inhabit scrub, open woodland, forest edges and gardens, where their restless movements make them easier to detect than their relatively subdued colours might suggest.',
    'image': 'White-BrowedFantail1.jpg',
    'quick_facts': {
        'family': 'Rhipiduridae',
        'size': 'Approximately 17–19 cm, including the tail.',
        'weight': 'A dependable species-specific weight range was not established in the sources consulted.',
        'wingspan': 'A reliable wingspan measurement was not established in the sources consulted.',
        'diet': 'Mainly small flying insects and other tiny arthropods.',
        'habitat': 'Open woodland, dry forest, scrub, forest edges, wooded gardens and lightly wooded countryside.',
        'behaviour': 'Extremely active, frequently fanning and flicking its tail while making short flights after insects. Often returns to the same perch.',
        'activity': 'Diurnal',
        'nesting': 'Builds a small, neat cup-shaped nest, usually suspended from a forked branch.',
        'breeding_season': 'Generally spring and summer, with regional variation across its range.',
        'clutch_size': 'Usually 2–3 eggs.',
        'call': 'A series of thin, high-pitched whistles and sharp notes.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Open woodland, scrub and gardens across much of India, including suitable wooded habitats in Kerala.'
    },
    'similar_birds': 'The White-throated Fantail is a close relative but has a much more conspicuous white throat and a different pattern of dark markings across the breast. The White-spotted Fantail has prominent white spots on the upperparts and a different facial pattern. The Black-and-orange Flycatcher is smaller and has a very different orange-and-black plumage pattern. The Oriental Magpie-Robin is larger and has a more upright posture, with a black-and-white body rather than the fantail’s grey-brown appearance. The Willie Wagtail of Australia is a much more strongly contrasting black-and-white bird with a different distribution. The White-browed Fantail is best recognised by its pale eyebrow, pale-tipped fan-shaped tail and restless movements. Its habit of repeatedly spreading its tail and making short insect-catching flights is particularly useful in the field.',
    'sources': [
        'https://neeriathome.neeri.res.in/biodiversity/WhiteBrowed.php',
        'https://indianbirds.in/wp-content/uploads/2014/12/India-Checklist_v1_0.pdf'
    ]
},

{
    'name': 'White-browed Wagtail',
    'scientific': 'Motacilla maderaspatensis',
    'description': 'The White-browed Wagtail is the largest resident wagtail of the Indian subcontinent and is commonly associated with water, open ground and human settlements. Adults have a striking black-and-white pattern, with a black head, back and breast contrasting with a white eyebrow, white wing markings and white underparts. The long black tail has white outer feathers and is constantly moved up and down as the bird walks. Its slender body, long legs and pointed bill give it the typical shape of a wagtail. It frequently forages along riverbanks, reservoirs, ponds, canals and even rooftops, searching for insects and other small invertebrates. Unlike several other wagtails found in India, it is largely resident and does not undertake regular long-distance migration. Its clear, varied calls and confident behaviour around buildings make it a familiar bird in many towns and cities.',
    'image': 'White-BrowedWagtail1.jpg',
    'quick_facts': {
        'family': 'Motacillidae',
        'size': 'Approximately 21 cm',
        'weight': 'A reliable species-specific weight range was not established in the sources consulted.',
        'wingspan': 'A dependable wingspan measurement was not established in the sources consulted.',
        'diet': 'Mainly insects and other small invertebrates, including flies, beetles, ants and aquatic insect larvae.',
        'habitat': 'Riverbanks, lakeshores, reservoirs, ponds, canals, open ground, bridges and urban settlements.',
        'behaviour': 'Walks and runs across open surfaces while constantly wagging its long tail. Often perches on rocks, buildings and exposed structures.',
        'activity': 'Diurnal',
        'nesting': 'Builds a cup-shaped nest in a cavity, crevice, bridge structure, building or other sheltered site.',
        'breeding_season': 'Varies geographically, with much breeding activity occurring during spring and summer in parts of India.',
        'clutch_size': 'Usually 3–4 eggs.',
        'call': 'Clear, sharp whistles and short, repeated chirping notes.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Throughout much of India, especially around rivers, lakes, reservoirs, canals and urban water bodies.'
    },
    'similar_birds': 'The White Wagtail is smaller and has several subspecies with different grey, black and white head patterns, while the White-browed Wagtail is generally larger and more boldly marked. The Pied Wagtail of Europe has a similar black-and-white appearance but belongs to a different population and has a different distribution. The Grey Wagtail has yellow underparts and a much longer tail, making it quite distinctive. The Forest Wagtail has a different head pattern and is more closely associated with wooded habitats. The Oriental Magpie-Robin is also black and white, but it has a more upright stance, a shorter tail and a different shape. The White-browed Wagtail\'s bold white eyebrow, black breast and long wagging tail are its strongest identification features. Its preference for exposed surfaces near water is another useful clue.',
    'sources': [
        'https://datazone.birdlife.org/species/factsheet/white-browed-wagtail-motacilla-maderaspatensis'
    ]
},

{
    'name': 'White-rumped Munia',
    'scientific': 'Lonchura striata',
    'description': 'The White-rumped Munia is a small, social finch-like bird widely distributed across South and Southeast Asia. Adults are mostly dark brown above, with a darker breast, paler underparts and a conspicuous white rump that is especially noticeable when the bird flies. The short, stout bill is greyish and adapted for handling small seeds, while the tail is relatively long and pointed. The sexes are very similar in appearance, although slight differences in head and bill proportions may occur. White-rumped Munias are usually found in small flocks moving through grass, scrub, woodland edges and cultivated fields. They feed mainly on grass seeds and other small grains, often clinging to grass stems or foraging on the ground. Their close flocking behaviour and soft contact calls make them characteristic birds of grassy and lightly wooded landscapes.',
    'image': 'White-RumpedMunia1.jpg',
    'quick_facts': {
        'family': 'Estrildidae',
        'size': 'Approximately 10–11 cm',
        'weight': 'Approximately 10–13 g',
        'wingspan': 'A reliable species-specific wingspan measurement was not established in the sources consulted.',
        'diet': 'Mainly grass seeds, bamboo seeds, grains and other small seeds.',
        'habitat': 'Scrub, grassland, open woodland, forest edges, cultivation, gardens and lightly wooded settlements.',
        'behaviour': 'Highly social, usually feeding in small flocks and moving through grass and low vegetation. Often roosts communally.',
        'activity': 'Diurnal',
        'nesting': 'Builds a domed nest from grass and other plant fibres, often in a shrub or tree.',
        'breeding_season': 'Varies geographically; breeding can occur during much of the year in favourable conditions.',
        'clutch_size': 'Usually 4–6 eggs.',
        'call': 'Soft, high-pitched chirps and twittering contact notes.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Across much of India, including Kerala, in scrub, gardens, grassland and wooded farmland.'
    },
    'similar_birds': 'The Indian Silverbill is a close comparison but has a much paler body and lacks the White-rumped Munia’s dark breast and contrasting white rump. The Scaly-breasted Munia has distinctive dark scallop-like markings on its pale underparts, which the White-rumped Munia lacks. The Black-throated Munia has a much more conspicuous black throat and different underpart markings. The Tricoloured Munia has a sharply contrasting black head, chestnut body and pale belly. The juvenile White-rumped Munia is duller and may lack the strong contrast shown by adults. The clean white rump is the most useful feature when the bird is viewed from behind or in flight. Its small size, stout seed-eating bill and flocking behaviour help distinguish it from larger finches and sparrows.',
    'sources': [
        'https://www.npcil.nic.in/WriteReadData/CMS/201712250515294735715Birds_of_Kaiga.pdf',
        'https://stateofindiasbirds.in/species/whrmun/'
    ]
},

{
    'name': 'White-throated Kingfisher',
    'scientific': 'Halcyon smyrnensis',
    'description': 'The White-throated Kingfisher is a widespread and conspicuous kingfisher of South and Southeast Asia. It has a large, powerful reddish-orange bill, a rich chocolate-brown head and underparts, and a brilliant white throat and breast patch. Its wings, back and tail are vivid blue, with white markings visible on the wings during flight. The legs are bright red, and the sexes are similar in appearance. Although often found near water, this species is far less dependent on aquatic habitats than many other kingfishers. It hunts from exposed perches such as wires, posts, branches and buildings, taking fish as well as insects, lizards, frogs, crabs, rodents and small birds. It commonly occurs in farmland, gardens, dry woodland and urban areas, making it one of the most familiar kingfishers in India.',
    'image': 'White-ThroatedKingfisher1.jpg',
    'quick_facts': {
        'family': 'Alcedinidae',
        'size': 'Approximately 27–28 cm',
        'weight': 'Approximately 65–80 g',
        'wingspan': 'A dependable species-specific wingspan measurement was not established in the sources consulted.',
        'diet': 'Fish, crabs, frogs, lizards, insects, rodents and occasionally small birds.',
        'habitat': 'Wetlands, rivers, ponds, agricultural fields, gardens, open woodland, mangroves and urban areas.',
        'behaviour': 'Usually hunts from a prominent perch, dropping onto prey below. Frequently hunts away from water and may carry large prey back to a perch.',
        'activity': 'Diurnal',
        'nesting': 'Excavates a tunnel in an earthen bank, ending in a nesting chamber.',
        'breeding_season': 'Often associated with the onset of the monsoon in India, with regional variation.',
        'clutch_size': 'Usually 4–7 eggs.',
        'call': 'A loud, harsh, rattling or chuckling series of notes, especially during territorial displays.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Throughout India, including Kerala, in gardens, farmland, wetlands, parks and open countryside.'
    },
    'similar_birds': 'The Stork-billed Kingfisher is much larger, with a far heavier red bill and a more massive body. The Black-capped Kingfisher has a black crown and a different pattern of chestnut and white markings. The White-throated Kingfisher is often confused with the Brown-winged Kingfisher at a distance, but the latter is associated more strongly with mangroves and has a different head and wing pattern. The Common Kingfisher is dramatically smaller, with orange underparts and a narrow dark bill. The Pied Kingfisher is black-and-white and often hovers above water before diving. The White-throated Kingfisher\'s combination of a chocolate-brown head, white throat, bright blue wings and enormous red bill is distinctive. Its willingness to hunt insects and reptiles far from water is also an important behavioural clue.',
    'sources': [
        'https://animaldiversity.org/accounts/Halcyon_smyrnensis/',
        'https://neeriathome.neeri.res.in/biodiversity/WhiteThroated.php'
    ]
},

{
    'name': 'White-bellied Drongo',
    'scientific': 'Dicrurus caerulescens',
    'description': 'The White-bellied Drongo is a medium-sized insect-eating bird native to the Indian subcontinent. Its plumage is mostly glossy black, with a sharply contrasting white belly and vent that make it distinctive among the region’s drongos. The tail is long and slightly forked, with the outer feathers sometimes showing a subtle upward curve. Its bill is strong and hooked at the tip, and stiff bristles around the base help when catching flying insects. White-bellied Drongos inhabit open forests, scrub, plantations and wooded farmland, where they often perch conspicuously before making short flights after insects. They may also glean prey from foliage and occasionally join mixed-species feeding flocks. Their alert posture, quick movements and bold behaviour make them characteristic birds of wooded landscapes.',
    'image': 'White-BelliedDrongo1.jpg',
    'quick_facts': {
        'family': 'Dicruridae',
        'size': 'Approximately 23–25 cm',
        'weight': 'Approximately 39–41 g',
        'wingspan': 'A reliable species-specific wingspan measurement was not established in the sources consulted.',
        'diet': 'Mainly insects and other arthropods; may also take small fruits and nectar.',
        'habitat': 'Dry deciduous forest, open woodland, scrub, bamboo, plantations and wooded farmland.',
        'behaviour': 'Usually seen alone or in pairs, often making short aerial sallies from exposed perches to catch insects.',
        'activity': 'Diurnal',
        'nesting': 'Builds a shallow cup-shaped nest of grass, roots and fine plant material in a tree.',
        'breeding_season': 'Generally April–June in parts of India, although timing varies geographically.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'A varied collection of whistles, harsh notes and short chattering calls.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Throughout much of India, including Kerala, in woodland, scrub, plantations and wooded countryside.'
    },
    'similar_birds': 'The Black Drongo is the most likely confusion species, but it is entirely black and has a more deeply forked tail. The Ashy Drongo is grey rather than glossy black and lacks the White-bellied Drongo’s sharply contrasting white underside. The White-bellied Drongo is also smaller and more compact than several larger forest drongos. The Greater Racket-tailed Drongo has spectacular elongated tail streamers ending in racket-shaped tips, making it unmistakable when fully developed. The Bronzed Drongo has a metallic sheen and lacks the clean white belly. The white underside of the White-bellied Drongo is the most useful field mark, particularly when the bird is perched in good light. Its preference for open woodland and plantations also helps distinguish it from species more closely associated with dense forest.',
    'sources': [
        'https://wildlifevagabond.com/wildlife/birds/passerines/drongos-and-fantails/drongos/white-bellied-drongo/',
        'https://stateofindiasbirds.in/species/kl-whbdro1/'
    ]
},

{
    'name': 'Willie Wagtail',
    'scientific': 'Rhipidura leucophrys',
    'description': 'The Willie Wagtail is a familiar Australian bird recognised by its bold black-and-white plumage and constantly moving tail. Its head, throat, back, wings and tail are black, while the chest and belly are white. A distinctive white eyebrow extends above the eye, and the long, rounded tail is frequently fanned and flicked from side to side. Young birds are browner and duller than adults, but otherwise resemble them. Willie Wagtails occupy a wide variety of open habitats, including woodland, grassland, farmland, wetlands, parks and suburban gardens. They feed mainly on insects, often catching them during short, agile flights from a perch or pursuing them across open ground. They are notably bold and territorial, sometimes chasing much larger birds away from their nesting areas. Their cheerful, repeated song is one of the familiar sounds of the Australian countryside.',
    'image': 'WillieWagtail1.jpg',
    'quick_facts': {
        'family': 'Rhipiduridae',
        'size': 'Approximately 20 cm, including the tail.',
        'weight': 'Approximately 25–30 g',
        'wingspan': 'A reliable species-specific wingspan measurement was not established in the sources consulted.',
        'diet': 'Mainly insects and other small invertebrates, including flies, beetles, moths and spiders.',
        'habitat': 'Open woodland, grassland, farmland, wetlands, parks, gardens and suburban settlements.',
        'behaviour': 'Active and territorial, frequently fanning and flicking its tail. Often makes short flights to catch insects.',
        'activity': 'Diurnal; may also call during the night.',
        'nesting': 'Builds a small, neat cup-shaped nest from grass and other fine materials, often bound with spider silk, on a branch.',
        'breeding_season': 'Can breed throughout much of the year, with seasonal peaks varying across Australia.',
        'clutch_size': 'Usually 2–4 eggs.',
        'call': 'A familiar, musical series often rendered as “sweet-pretty-creature”, as well as scolding and chattering calls.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Throughout mainland Australia, with occasional records in Tasmania and nearby islands.'
    },
    'similar_birds': 'The Restless Flycatcher is a close comparison and may look similar in black-and-white plumage, but it has a different tail shape and a more distinctive flight style. The Magpie-lark is much larger, has a different arrangement of black-and-white markings and usually walks across the ground rather than constantly fanning its tail. The Australian Magpie is also much larger and has a heavier body and bill. The White-browed Fantail is smaller and browner, with a different facial pattern and less sharply contrasting plumage. The Willie Wagtail’s long, rounded black tail is a particularly important feature. Its white eyebrow, black throat and back, and clean white underparts provide a distinctive pattern. Its habit of repeatedly fanning its tail while making short flights after insects is another excellent identification clue.',
    'sources': [
        'https://australian.museum/learn/animals/birds/willie-wagtail/',
        'https://birdlife.org.au/bird-profiles/willie-wagtail'
    ]
},

{
    'name': 'Woolly-necked Stork',
    'scientific': 'Ciconia episcopus',
    'description': 'The Woolly-necked Stork is a large, elegant wading bird found across South and Southeast Asia and parts of Africa. Adults have a predominantly blackish body with a distinctive white neck covered in soft, fluffy-looking feathers, giving the species its common name. The head is mostly black, while the lower belly, vent and undertail coverts are white. Its long legs and straight, heavy bill are well suited to walking through shallow water and capturing prey. In flight, the bird holds its neck extended and displays broad dark wings, making it easy to distinguish from herons, which usually retract their necks while flying. Woolly-necked Storks feed on fish, amphibians, reptiles, insects, crustaceans and other small animals. They are often seen alone or in pairs around rivers, ponds, marshes and agricultural fields, and unlike many storks, they may also nest away from large mixed-species colonies.',
    'image': 'Woolly-NeckedStork1.jpg',
    'quick_facts': {
        'family': 'Ciconiidae',
        'size': 'Approximately 75–92 cm',
        'weight': 'Approximately 2–3 kg; published estimates vary.',
        'wingspan': 'A dependable species-specific wingspan range was not established in the sources consulted.',
        'diet': 'Fish, frogs, reptiles, insects, crustaceans, molluscs and other small animals.',
        'habitat': 'Freshwater wetlands, rivers, marshes, ponds, flooded fields, grassland and open wooded country.',
        'behaviour': 'Usually seen alone or in pairs, walking slowly through shallow water or damp fields while searching for prey.',
        'activity': 'Diurnal',
        'nesting': 'Builds a large platform of sticks in a tall tree, often near water. Pairs may nest separately rather than in large colonies.',
        'breeding_season': 'Varies geographically; breeding in parts of Kerala has been recorded during different months of the year.',
        'clutch_size': 'Usually 2–5 eggs.',
        'call': 'Generally quiet away from the nest; may produce bill-clattering and other low calls during breeding interactions.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Across much of India, including Kerala, around rivers, wetlands, agricultural fields and open countryside.'
    },
    'similar_birds': 'The Black Stork is similar in size and has dark upperparts, but its head and neck are dark rather than covered in white plumage. The White Stork is predominantly white with black flight feathers and a bright red bill and legs. The Painted Stork has a yellowish bill, a bare yellow face and distinctive pink markings on its wings and tail. The Asian Openbill is smaller and has a noticeable gap between the mandibles of its bill. The Lesser Adjutant is much larger and has a mostly bare head and neck, with a heavier bill. The Woolly-necked Stork’s black body, white fluffy neck and black crown form its most useful identification combination. Its habit of foraging alone or in pairs in open wetlands is also characteristic.',
    'sources': [
        'https://library.ignfa.gov.in/wp-content/uploads/2026/03/POCKET-GUIDE-TO-THE-BIRDS-OF-THE-INDIAN-SUBCONTINENT-18617.pdf',
        'https://indianbirds.in/pdfs/IB_14_3_GreshmaETAL_WoollyneckedStork.pdf',
        'https://watchbirds.org/en/species/asian-woolly-necked-stork?pais=IN'
    ]
},

{
    'name': 'Yellow-footed Green Pigeon',
    'scientific': 'Treron phoenicopterus',
    'description': 'The Yellow-footed Green Pigeon is a medium-sized green pigeon found across much of the Indian subcontinent. Its plumage is predominantly green, providing excellent camouflage among leaves, while the head and underparts show subtle yellowish and greyish tones. The male has a distinctive orange or purple-maroon patch on the shoulder, depending on the subspecies, while the female lacks this strong coloured patch. Both sexes have yellow legs and feet, a pale bill with a bluish base and a relatively short tail. The species is strongly associated with trees and spends much of its time feeding quietly in the canopy. Its diet consists mainly of fruit, especially figs and other soft tree fruits, which it swallows whole. Yellow-footed Green Pigeons often gather in small flocks at fruiting trees and may descend to the ground to drink. Their soft calls and largely green plumage can make them surprisingly difficult to notice despite their fairly widespread distribution.',
    'image': 'Yellow-FootedGreenPigeon1.jpg',
    'quick_facts': {
        'family': 'Columbidae',
        'size': 'Approximately 29–33 cm',
        'weight': 'Approximately 200–250 g',
        'wingspan': 'A dependable species-specific wingspan measurement was not established in the sources consulted.',
        'diet': 'Mainly figs and other soft fruits, berries, buds and occasionally seeds.',
        'habitat': 'Open woodland, deciduous forest, plantations, wooded farmland, gardens and tree-lined settlements.',
        'behaviour': 'Arboreal and usually found feeding quietly in trees. Often gathers in small flocks at fruiting trees.',
        'activity': 'Diurnal',
        'nesting': 'Builds a flimsy platform of twigs in a tree or shrub.',
        'breeding_season': 'Varies geographically, with breeding often occurring during spring and summer and sometimes following rainfall.',
        'clutch_size': 'Usually 2 eggs.',
        'call': 'Soft, gentle cooing and whistling notes, often repeated from the canopy.',
        'lifespan': 'A dependable typical wild lifespan is not established.',
        'conservation_status': 'Least Concern',
        'where_to_find': 'Across much of India, including Kerala, in wooded habitats, plantations, parks and fruiting trees.'
    },
    'similar_birds': 'The Grey-fronted Green Pigeon has a different head pattern and is more closely associated with parts of the Western Ghats and other forested regions. The Orange-breasted Green Pigeon has a more obvious orange breast and a different distribution. The Pompadour Green Pigeon is another green pigeon, but the male has a more extensive maroon or purple pattern across the head and body. The Green Imperial Pigeon is considerably larger, with a grey head and a much heavier body. The Emerald Dove is smaller, has a distinctive emerald-green wing patch and is more often seen walking on the forest floor. Female Yellow-footed Green Pigeons are less colourful than males and may be confused with other green pigeons at a distance. The yellow feet, pale bill and male’s coloured shoulder patch are useful identification features. Its habit of feeding high in fruiting trees is also characteristic.',
    'sources': [
        'https://stateofindiasbirds.in/species/kl-yefpig1/',
        'https://datazone.birdlife.org/species/factsheet/yellow-footed-green-pigeon-treron-phoenicopterus'
    ]
},

]
    

for bird in birds:
    page = template
    page = page.replace("{{NAME}}", bird["name"])
    page = page.replace("{{SCIENTIFIC}}", bird["scientific"])
    page = page.replace("{{DESCRIPTION}}", bird["description"])
    page = page.replace("{{IMAGE}}", bird["image"])
    page = page.replace("{{WINGSPAN}}",bird["quick_facts"]["wingspan"])
    page = page.replace("{{FAMILY}}",bird["quick_facts"]["family"])
    page = page.replace("{{BREEDING_SEASON}}",bird["quick_facts"]["breeding_season"])
    page = page.replace("{{CLUTCH_SIZE}}", bird["quick_facts"]["clutch_size"])
    page = page.replace("{{ACTIVITY}}",bird["quick_facts"]["activity"])
    page = page.replace("{{CONSERVATION_STATUS}}", bird["quick_facts"]["conservation_status"])
    page = page.replace("{{CALL}}", bird["quick_facts"]["call"])
    page = page.replace("{{LIFESPAN}}", bird["quick_facts"]["lifespan"])
    page = page.replace("{{NESTING}}",bird["quick_facts"]["nesting"])
    page = page.replace("{{HABITAT}}", bird["quick_facts"]["habitat"])
    page = page.replace("{{WHERE_TO_FIND}}",bird["quick_facts"]["where_to_find"])
    page = page.replace("{{SIZE}}",bird["quick_facts"]["size"])
    page = page.replace("{{WEIGHT}}",bird["quick_facts"]["weight"])
    page = page.replace("{{DIET}}",bird["quick_facts"]["diet"])
    page = page.replace("{{BEHAVIOUR}}",bird["quick_facts"]["behaviour"])
    page = page.replace("{{SOURCES}}", ", ".join(bird["sources"]))
    page = page.replace("{{SIMILAR_BIRDS}}", bird["similar_birds"])
    
    current_index = birds.index(bird)
    if current_index < len(birds) - 1:
       next_bird = birds[current_index + 1]
       next_page = next_bird["name"].lower().replace(" ", "-") + ".html"
       page = page.replace("{{NEXT_PAGE}}", next_page)
    else:
        page = page.replace("{{NEXT_PAGE}}", "")
    if current_index > 0:
       previous_bird = birds[current_index - 1]
       previous_page = previous_bird["name"].lower().replace(" ", "-") + ".html"
       page = page.replace("{{PREVIOUS_PAGE}}", previous_page)
      
    else:
         page = page.replace("{{PREVIOUS_PAGE}}","")
       
    filename = bird["name"].lower().replace(" ", "-") + ".html"

    open("birds/" + filename, "w").write(page)

    
index_template = open("index_template.html", "r").read()

bird_groups = {}
for bird in birds:
   letter = bird["name"][0].upper()
   if letter not in bird_groups:
       bird_groups[letter] = []

   bird_groups[letter].append(bird)
bird_list = ""
for letter in sorted(bird_groups):
    bird_list += f'<section class = bird_group>'
    bird_list += f'<h2  id = "{letter}" class = "bird_letter"><a href = "#muteButton" style = "text-decoration:none;">{letter}</a></h2>'
    bird_list += f'<ul class = "bird_names">'
    for bird in sorted(bird_groups[letter], key = lambda b: b['name']):
        filename = bird["name"].lower().replace(" ", "-") + ".html"
        bird_list += (
            f'<li class = "bird">'
            f'<a style = "text-decoration:none" href = "birds/{filename}">'
            f'{bird["name"]}</a></li>'
        )
    bird_list += "</ul>"
    bird_list += "</section>"
date = datetime.date.today().timetuple().tm_yday
bod_random = random.Random(date)
bird_of_the_day = bod_random.choice(birds)
bod_image = bird_of_the_day["image"]
bod_filename = bird_of_the_day["name"].lower().replace(" ","-") + ".html"
bird_count = len(birds)

index = index_template.replace("{{BIRD_COUNT}}", str(bird_count))
index = index.replace("{{BIRD_LIST}}",bird_list)
index = index.replace("{{BIRD_OF_THE_DAY}}", bird_of_the_day["name"])
index = index.replace("{{BOD_FILENAME}}", bod_filename)
index = index.replace("{{BOD_IMAGE}}", bod_image)
open("index.html", "w").write(index)

# MAKE SITEMAP

base_url = "https://jatk2524.github.io/Aquila-Birding"

namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"

ET.register_namespace("", namespace)

root = ET.Element(f"{{{namespace}}}urlset")

# Add homepage

url = ET.SubElement(root, "url")
ET.SubElement(url, "loc").text = base_url + "/"

# Add individual bird pages

for bird in birds:

    filename = bird["name"].lower().replace(" ", "-") + ".html"

    url = ET.SubElement(root, "url")

    ET.SubElement(url, "loc").text = base_url + "/birds/" + filename

# Save sitemap

tree = ET.ElementTree(root)

ET.indent(tree, space="    ")

tree.write("sitemap.xml", encoding="utf-8", xml_declaration=True)

print("Sitemap Generated!")

print("Pages Done, Sir")