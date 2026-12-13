# Source for data/questions.json (v2). Run: python3 scripts/garcha_build_questions.py index.html data/questions.json
import json, re, sys
Q = []
def A(s, u, q, o, a, e=""):
    Q.append({"s": s, "u": u, "q": q, "o": o, "a": a, "e": e})

# ---------------- English ----------------
E = "English"
A(E,"Vocabulary","Synonym of 'candid' is",["Frank","Secretive","Rude","Shy"],0)
A(E,"Vocabulary","Synonym of 'diligent' is",["Lazy","Hard-working","Careless","Clever"],1)
A(E,"Vocabulary","Synonym of 'obsolete' is",["Modern","Outdated","Useful","Rare"],1)
A(E,"Vocabulary","Synonym of 'meticulous' is",["Careless","Careful","Quick","Noisy"],1)
A(E,"Vocabulary","Synonym of 'eminent' is",["Unknown","Distinguished","Temporary","Imminent"],1,"Eminent = famous and respected; imminent = about to happen")
A(E,"Vocabulary","Synonym of 'feeble' is",["Strong","Weak","Angry","Bright"],1)
A(E,"Vocabulary","Synonym of 'vigilant' is",["Watchful","Sleepy","Violent","Careless"],0)
A(E,"Vocabulary","Antonym of 'transparent' is",["Clear","Opaque","Thin","Glassy"],1)
A(E,"Vocabulary","Antonym of 'humble' is",["Modest","Arrogant","Polite","Simple"],1)
A(E,"Vocabulary","Antonym of 'expand' is",["Enlarge","Contract","Extend","Spread"],1)
A(E,"Vocabulary","Antonym of 'victory' is",["Triumph","Defeat","Success","Win"],1)
A(E,"Vocabulary","Antonym of 'scarce' is",["Rare","Abundant","Limited","Few"],1)
A(E,"Vocabulary","Antonym of 'temporary' is",["Brief","Permanent","Short","Passing"],1)
A(E,"Vocabulary","One word for 'a person who cannot read or write' is",["Illegible","Illiterate","Ignorant","Innocent"],1)
A(E,"Vocabulary","One word for 'a person who travels on foot' is",["Pedestrian","Passenger","Patron","Pilgrim"],0)
A(E,"Vocabulary","One word for 'government by the people' is",["Monarchy","Democracy","Autocracy","Oligarchy"],1)
A(E,"Vocabulary","One word for 'a speech made without preparation' is",["Extempore","Rehearsed","Verbatim","Monologue"],0)
A(E,"Vocabulary","One word for 'a person who looks on the bright side' is",["Pessimist","Optimist","Realist","Fatalist"],1)
A(E,"Vocabulary","One word for 'a place where birds are kept' is",["Apiary","Aviary","Aquarium","Kennel"],1,"Apiary is for bees")
A(E,"Vocabulary","'To bite the bullet' means",["To eat quickly","To face something difficult bravely","To get injured","To speak rudely"],1)
A(E,"Vocabulary","'Once in a blue moon' means",["Every month","Very rarely","At night","Often"],1)
A(E,"Vocabulary","'To burn the midnight oil' means",["To waste money","To work or study late into the night","To cause a fire","To sleep early"],1)
A(E,"Vocabulary","'To let the cat out of the bag' means",["To free an animal","To reveal a secret","To make a mess","To run away"],1)
A(E,"Vocabulary","'A blessing in disguise' means",["A hidden enemy","Something good that first seemed bad","A secret gift","A false friend"],1)
A(E,"Vocabulary","'To hit the nail on the head' means",["To hurt oneself","To say exactly the right thing","To work hard","To be angry"],1)
A(E,"Vocabulary","Which word is spelt correctly?",["Accommodate","Acommodate","Accomodate","Acomodate"],0)
A(E,"Vocabulary","Pick the correctly spelt word",["Definately","Definitely","Definitly","Defenitely"],1)
A(E,"Grammar","Neither the captain nor the players ___ ready.",["was","were","is","has"],1,"With neither...nor the verb agrees with the nearer subject (players)")
A(E,"Grammar","The cadets have been training ___ 6 a.m.",["for","since","from","by"],1,"Since for a point of time, for for a period")
A(E,"Grammar","If I ___ you, I would accept the offer.",["am","was","were","be"],2,"Subjunctive: If I were")
A(E,"Grammar","Spot the error: 'Each of the boys have done his homework.'",["Each of","the boys","have done","his homework"],2,"Each takes a singular verb: has done")
A(E,"Grammar","Spot the error: 'He is senior than me by two years.'",["He is","senior than","me by","two years"],1,"Senior, junior, superior take 'to', not 'than'")
A(E,"Grammar","Spot the error: 'I look forward to meet you.'",["I look","forward to","meet you","No error"],2,"Look forward to + -ing: meeting")
A(E,"Grammar","The train had left before we ___ the station.",["reach","reached","had reached","will reach"],1,"Earlier action in past perfect, later action in simple past")
A(E,"Grammar","Passive of 'They are building a bridge.' is",["A bridge is built by them.","A bridge is being built by them.","A bridge was being built by them.","A bridge has been built by them."],1)
A(E,"Grammar","Indirect speech of: He said, \"I am tired.\"",["He said that I am tired.","He said that he was tired.","He said that he is tired.","He told that he was tired."],1)
A(E,"Grammar","The sun ___ in the east.",["rise","rises","rose","is rising"],1,"Universal truth: simple present")
A(E,"Grammar","He is the ___ of the two brothers.",["elder","eldest","older than","most old"],0,"Comparative degree when comparing two")
A(E,"Sentence ordering","Arrange: P: the parade  Q: at dawn  R: the cadets  S: began",["RSPQ","PRSQ","QRSP","RPSQ"],0,"The cadets began the parade at dawn")
A(E,"Sentence ordering","Arrange: P: who  Q: the boy  R: won the race  S: is my cousin",["QPRS","QRPS","PQRS","SQPR"],0,"The boy who won the race is my cousin")
A(E,"Sentence ordering","Arrange: P: to serve  Q: joined the army  R: the nation  S: he",["SQPR","QPSR","RSPQ","PSQR"],0,"He joined the army to serve the nation")
P1 = "Read: 'Discipline is the bridge between goals and accomplishment. A cadet who rises early, keeps his kit in order and finishes each task on time builds habits that carry him through hardship.' "
A(E,"Comprehension",P1+"The passage describes discipline as",["A bridge between goals and accomplishment","A barrier to success","A punishment for cadets","A hardship to avoid"],0)
A(E,"Comprehension",P1+"Which habit is NOT mentioned?",["Rising early","Keeping kit in order","Finishing tasks on time","Reading newspapers"],3)
P2 = "Read: 'The Himalayas act as a wall that blocks the cold winds from Central Asia and forces the monsoon clouds to shed their rain over the plains of north India.' "
A(E,"Comprehension",P2+"According to the passage, the Himalayas",["Block cold winds and make the monsoon rain fall over the plains","Bring cold winds into India","Stop the monsoon from reaching India","Create deserts in north India"],0)
A(E,"Comprehension",P2+"The word 'shed' in the passage means",["Store","Release","Hide","Absorb"],1)

# ---------------- Physics ----------------
P = "Physics"
A(P,"Units","SI unit of momentum is",["kg m/s","kg m/s²","N/m","J s"],0,"p = mv")
A(P,"Mechanics","Acceleration due to gravity at Earth's surface is about",["9.8 m/s²","1.6 m/s²","98 m/s²","6.67 m/s²"],0)
A(P,"Mechanics","A body moving in a circle at constant speed has",["Zero acceleration","Acceleration towards the centre","Acceleration along the tangent","Constant velocity"],1,"Centripetal acceleration v²/r")
A(P,"Mechanics","Rocket propulsion is based on Newton's",["First law","Second law","Third law","Law of gravitation"],2)
A(P,"Units","SI unit of electric charge is",["Ampere","Coulomb","Volt","Ohm"],1)
A(P,"Electricity","Resistors of 2 Ω and 3 Ω in series give a total of",["1.2 Ω","5 Ω","6 Ω","1 Ω"],1,"Series: R = R1 + R2")
A(P,"Electricity","Two 6 Ω resistors in parallel give a total of",["12 Ω","3 Ω","6 Ω","36 Ω"],1,"1/R = 1/6 + 1/6, so R = 3 Ω")
A(P,"Electricity","An electric fuse works on the ___ effect of current.",["Magnetic","Heating","Chemical","Lighting"],1)
A(P,"Optics","Splitting of white light into its colours is called",["Reflection","Dispersion","Diffraction","Polarisation"],1)
A(P,"Optics","A convex lens of focal length 0.5 m has a power of",["+0.5 D","+2 D","-2 D","+5 D"],1,"P = 1/f (in metres) = 1/0.5 = +2 D")
A(P,"Optics","Twinkling of stars is due to",["Reflection","Atmospheric refraction","Dispersion","Total internal reflection"],1)
A(P,"Heat and sound","Speed of sound in air at room temperature is about",["34 m/s","343 m/s","3430 m/s","3 x 10^8 m/s"],1)
A(P,"Heat and sound","Audible frequency range of the human ear is about",["2 Hz to 2 kHz","20 Hz to 20 kHz","200 Hz to 200 kHz","20 kHz to 200 kHz"],1)
A(P,"Heat and sound","0 °C on the Kelvin scale is about",["0 K","100 K","273 K","373 K"],2,"K = °C + 273.15")

# ---------------- Chemistry ----------------
C = "Chemistry"
A(C,"Periodic table","Chemical symbol of sodium is",["S","So","Na","Sd"],2,"From Latin natrium")
A(C,"Everyday chemistry","Gas known as 'laughing gas' is",["Nitrous oxide","Nitric oxide","Nitrogen dioxide","Ammonia"],0,"N2O")
A(C,"Acids, bases, salts","Vinegar contains",["Citric acid","Acetic acid","Lactic acid","Tartaric acid"],1)
A(C,"Acids, bases, salts","An acid turns blue litmus",["Red","Green","Yellow","Colourless"],0)
A(C,"Everyday chemistry","Chemical formula of quicklime is",["CaCO3","CaO","Ca(OH)2","CaSO4"],1)
A(C,"Periodic table","Elements in the same group of the periodic table have the same number of",["Protons","Valence electrons","Neutrons","Shells"],1)
A(C,"Everyday chemistry","Plaster of Paris is chemically",["Calcium sulphate hemihydrate","Calcium carbonate","Calcium oxide","Sodium sulphate"],0,"CaSO4·½H2O")

# ---------------- Biology ----------------
Bi = "Biology"
A(Bi,"Human body","Normal resting heart rate of an adult is about",["30 beats/min","72 beats/min","150 beats/min","200 beats/min"],1)
A(Bi,"Nutrition and diseases","Night blindness is caused by deficiency of vitamin",["A","B1","C","D"],0)
A(Bi,"Nutrition and diseases","Malaria is spread by the female",["Culex mosquito","Anopheles mosquito","Aedes mosquito","Housefly"],1)
A(Bi,"Human body","Functional unit of the kidney is the",["Neuron","Nephron","Alveolus","Villus"],1)
A(Bi,"Plants and cells","Green pigment in plants that traps sunlight is",["Haemoglobin","Chlorophyll","Melanin","Carotene"],1)
A(Bi,"Human body","Number of bones in an adult human body is",["206","208","212","300"],0)

# ---------------- Geography ----------------
G = "Geography"
A(G,"India physical","The Palk Strait separates India from",["Sri Lanka","Maldives","Myanmar","Bangladesh"],0)
A(G,"India physical","Southernmost point of India is",["Kanyakumari","Indira Point","Rameswaram","Port Blair"],1,"Indira Point, Great Nicobar; Kanyakumari is the mainland tip")
A(G,"India physical","River known as the 'Sorrow of Bihar' is the",["Ganga","Kosi","Son","Gandak"],1)
A(G,"India physical","The Western Ghats are also called the",["Sahyadri","Aravalli","Vindhya","Satpura"],0)
A(G,"India physical","Oldest fold mountain range in India is the",["Himalayas","Aravalli","Vindhya","Western Ghats"],1)
A(G,"India physical","River Narmada flows into the",["Bay of Bengal","Arabian Sea","Chilika Lake","Gulf of Mannar"],1,"Through the Gulf of Khambhat")
A(G,"World physical","Largest continent by area is",["Africa","Asia","North America","Europe"],1)
A(G,"World physical","The Equator does NOT pass through",["Brazil","Kenya","Indonesia","India"],3)
A(G,"World physical","Highest mountain peak in the world is",["K2","Mount Everest","Kangchenjunga","Makalu"],1)
A(G,"World physical","Line that roughly follows the 180° meridian is the",["Prime Meridian","International Date Line","Tropic of Capricorn","Equator"],1)
A(G,"World physical","Layer of the atmosphere closest to Earth's surface is the",["Stratosphere","Troposphere","Mesosphere","Thermosphere"],1)
A(G,"Economic geography","Largest tea-producing state of India is",["Kerala","Assam","West Bengal","Tamil Nadu"],1)
A(G,"Economic geography","Laterite soil is rich in",["Iron and aluminium","Nitrogen and humus","Calcium","Sodium"],0)
A(G,"Economic geography","Jharia in Jharkhand is famous for",["Iron ore","Coal","Mica","Copper"],1)

# ---------------- History and Polity ----------------
H = "History"
A(H,"World history","The French Revolution began in",["1689","1776","1789","1815"],2)
A(H,"World history","The American Declaration of Independence was adopted in",["1776","1789","1781","1801"],0)
A(H,"World history","The First World War began in",["1905","1914","1918","1939"],1)
A(H,"World history","The Bolsheviks came to power in the Russian Revolution of",["1899","1917","1929","1945"],1)
A(H,"World history","The United Nations was founded in",["1919","1939","1945","1950"],2)
A(H,"World history","The Second World War ended in",["1918","1939","1945","1950"],2)
A(H,"Medieval India","Construction of the Qutub Minar was started by",["Iltutmish","Qutb-ud-din Aibak","Alauddin Khilji","Balban"],1,"Completed by Iltutmish")
A(H,"Medieval India","The Battle of Haldighati (1576) was fought between Akbar's forces and",["Maharana Pratap","Shivaji","Prithviraj Chauhan","Hemu"],0)
A(H,"Freedom movement","'Swaraj is my birthright and I shall have it' was said by",["Gandhi","Bal Gangadhar Tilak","Lala Lajpat Rai","Gokhale"],1)
Po = "Polity"
A(Po,"Constitution","The Preamble describes India as a",["Sovereign Socialist Secular Democratic Republic","Federal Democratic Union","Socialist Monarchy","Secular Federal State"],0)
A(Po,"Rights and duties","Right to Constitutional Remedies is under Article",["19","21","32","356"],2)
A(Po,"Constitution","The Chief Justice of India is appointed by the",["Prime Minister","President","Parliament","Law Minister"],1)

# ---------------- Current affairs (evergreen defence and general awareness) ----------------
CA = "CurrentAffairs"
A(CA,"Defence","The National Defence Academy is located at",["Dehradun","Khadakwasla, Pune","Ezhimala","Dundigal"],1)
A(CA,"Defence","The Indian Military Academy is located at",["Dehradun","Khadakwasla","Chennai","Hyderabad"],0)
A(CA,"Defence","India's highest wartime gallantry award is the",["Ashoka Chakra","Param Vir Chakra","Maha Vir Chakra","Kirti Chakra"],1)
A(CA,"Defence","India's highest peacetime gallantry award is the",["Ashoka Chakra","Param Vir Chakra","Vir Chakra","Shaurya Chakra"],0)
A(CA,"Defence","Supreme Commander of the Indian Armed Forces is the",["Prime Minister","Defence Minister","President","Chief of Defence Staff"],2)
A(CA,"Defence","Indian Army Day is observed on",["15 January","26 January","8 October","4 December"],0)
A(CA,"Defence","Indian Navy Day is observed on",["15 January","4 December","8 October","1 April"],1)
A(CA,"Defence","Indian Air Force Day is observed on",["8 October","4 December","15 August","26 January"],0)
A(CA,"Defence","INS Vikrant, commissioned in 2022, is India's first indigenously built",["Submarine","Aircraft carrier","Destroyer","Frigate"],1)
A(CA,"Defence","BrahMos supersonic cruise missile was developed jointly by India and",["France","Russia","Israel","USA"],1)
A(CA,"Science and space","Chandrayaan-3 landed in August 2023 near the Moon's",["North pole","South pole","Equator","Far-side centre"],1)
A(CA,"Science and space","Aditya-L1 is India's mission to study the",["Moon","Sun","Mars","Venus"],1)
A(CA,"Science and space","Headquarters of ISRO is in",["Sriharikota","Bengaluru","Thiruvananthapuram","Ahmedabad"],1)
A(CA,"Environment","The Paris Agreement on climate change was adopted in",["1997","2009","2015","2021"],2)
A(CA,"International","Headquarters of the United Nations is in",["Geneva","New York","Paris","Vienna"],1)

# ---------------- validation ----------------
ok = lambda x: x["s"] and x["q"] and isinstance(x["o"], list) and len(x["o"]) == 4 and isinstance(x["a"], int) and 0 <= x["a"] < 4
assert all(ok(x) for x in Q), [x for x in Q if not ok(x)]
for x in Q:
    assert len(set(x["o"])) == 4, x
html = open(sys.argv[1], encoding="utf-8").read()
static = set(m.lower() for m in re.findall(r'A\("[^"]+","[^"]+","((?:[^"\\]|\\.)*)"', html))
keys = [(x["q"]).lower() for x in Q]
dups_static = [k for k in keys if k in static]
qs=[x["q"].lower() for x in Q]
assert len(qs)==len(set(qs)), [q for q in qs if qs.count(q)>1]
# allow identical stems only if options differ (e.g. spelling)
seen = {}
for x in Q:
    k = x["q"].lower() + "|" + "|".join(x["o"])
    assert k not in seen, x
    seen[k] = 1
assert not dups_static, dups_static
from collections import Counter
print(len(Q), Counter(x["s"] for x in Q))
json.dump(Q, open(sys.argv[2], "w", encoding="utf-8"), ensure_ascii=False, indent=1)
