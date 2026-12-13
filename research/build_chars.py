import os
import json, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # repo root

# id|name|alias|actor|alignment|home   (h=hero v=villain a=antihero; home '-' = null)
C = """
tony_stark|Tony Stark|Iron Man|Robert Downey Jr.|h|616
steve_rogers|Steve Rogers|Captain America|Chris Evans|h|616
peggy_carter|Peggy Carter||Hayley Atwell|h|616
bucky_barnes|Bucky Barnes|Winter Soldier|Sebastian Stan|h|616
red_skull|Johann Schmidt|Red Skull|Hugo Weaving / Ross Marquand|v|616
arnim_zola|Arnim Zola||Toby Jones|v|616
howard_stark|Howard Stark||Dominic Cooper / John Slattery|h|616
nick_fury|Nick Fury||Samuel L. Jackson|h|616
phil_coulson|Phil Coulson||Clark Gregg|h|616
jasper_sitwell|Jasper Sitwell||Maximiliano Hernández|v|616
carol_danvers|Carol Danvers|Captain Marvel|Brie Larson|h|616
talos|Talos||Ben Mendelsohn|h|616
yon_rogg|Yon-Rogg||Jude Law|v|616
supreme_intelligence|Supreme Intelligence||Annette Bening|v|616
maria_rambeau|Maria Rambeau||Lashana Lynch|h|616
monica_rambeau|Monica Rambeau|Photon|Akira Akbar / Teyonah Parris|h|616
ronan|Ronan|Ronan der Ankläger|Lee Pace|v|616
james_rhodes|James Rhodes|War Machine|Terrence Howard / Don Cheadle|h|616
pepper_potts|Pepper Potts|Rescue|Gwyneth Paltrow|h|616
obadiah_stane|Obadiah Stane|Iron Monger|Jeff Bridges|v|616
happy_hogan|Happy Hogan||Jon Favreau|h|616
ivan_vanko|Ivan Vanko|Whiplash|Mickey Rourke|v|616
justin_hammer|Justin Hammer||Sam Rockwell|v|616
natasha_romanoff|Natasha Romanoff|Black Widow|Scarlett Johansson|h|616
bruce_banner|Bruce Banner|Hulk|Edward Norton / Mark Ruffalo|h|616
betty_ross|Betty Ross||Liv Tyler|h|616
thaddeus_ross|Thaddeus Ross|Red Hulk|William Hurt / Harrison Ford|a|616
emil_blonsky|Emil Blonsky|Abomination|Tim Roth|a|616
samuel_sterns|Samuel Sterns|The Leader|Tim Blake Nelson|v|616
thor|Thor||Chris Hemsworth|h|616
loki|Loki||Tom Hiddleston|a|616
loki_tva|Loki (Variante 2012)|Gott der Geschichten|Tom Hiddleston|a|tva
odin|Odin||Anthony Hopkins|h|616
frigga|Frigga||Rene Russo|h|616
jane_foster|Jane Foster|Mighty Thor|Natalie Portman|h|616
darcy_lewis|Darcy Lewis||Kat Dennings|h|616
erik_selvig|Erik Selvig||Stellan Skarsgård|h|616
heimdall|Heimdall||Idris Elba|h|616
sif|Sif||Jaimie Alexander|h|616
clint_barton|Clint Barton|Hawkeye|Jeremy Renner|h|616
maria_hill|Maria Hill||Cobie Smulders|h|616
malekith|Malekith||Christopher Eccleston|v|616
aldrich_killian|Aldrich Killian||Guy Pearce|v|616
trevor_slattery|Trevor Slattery|„Der Mandarin“|Ben Kingsley|a|616
sam_wilson|Sam Wilson|Falcon / Captain America|Anthony Mackie|h|616
alexander_pierce|Alexander Pierce||Robert Redford|v|616
brock_rumlow|Brock Rumlow|Crossbones|Frank Grillo|v|616
sharon_carter|Sharon Carter|Power Broker|Emily VanCamp|a|616
peter_quill|Peter Quill|Star-Lord|Chris Pratt|h|616
gamora|Gamora||Zoe Saldaña|h|616
drax|Drax||Dave Bautista|h|616
rocket|Rocket||Bradley Cooper (Stimme)|h|616
groot|Groot||Vin Diesel (Stimme)|h|616
nebula|Nebula||Karen Gillan|a|616
yondu|Yondu Udonta||Michael Rooker|a|616
thanos|Thanos||Damion Poitier / Josh Brolin|v|616
ego|Ego||Kurt Russell|v|616
mantis|Mantis||Pom Klementieff|h|616
ayesha|Ayesha||Elizabeth Debicki|v|616
kraglin|Kraglin||Sean Gunn|h|616
cosmo|Cosmo||Maria Bakalova (Stimme)|h|616
high_evolutionary|High Evolutionary||Chukwudi Iwuji|v|616
adam_warlock|Adam Warlock||Will Poulter|a|616
ultron|Ultron||James Spader|v|616
wanda_maximoff|Wanda Maximoff|Scarlet Witch|Elizabeth Olsen|a|616
pietro_maximoff|Pietro Maximoff|Quicksilver|Aaron Taylor-Johnson|h|616
vision|Vision||Paul Bettany|h|616
white_vision|Vision|White Vision|Paul Bettany|h|616
agatha_harkness|Agatha Harkness||Kathryn Hahn|a|616
jimmy_woo|Jimmy Woo||Randall Park|h|616
tyler_hayward|Tyler Hayward||Josh Stamberg|v|616
billy_maximoff|Billy Maximoff|Wiccan|Julian Hilliard / Joe Locke|h|616
tommy_maximoff|Tommy Maximoff|Speed|Jett Klyne / Ruaridh Mollica|h|616
rio_vidal|Rio Vidal|Der Tod|Aubrey Plaza|a|616
lilia_calderu|Lilia Calderu||Patti LuPone|h|616
scott_lang|Scott Lang|Ant-Man|Paul Rudd|h|616
hope_van_dyne|Hope van Dyne|Wasp|Evangeline Lilly|h|616
hank_pym|Hank Pym||Michael Douglas|h|616
janet_van_dyne|Janet van Dyne||Hayley Lovitt / Michelle Pfeiffer|h|616
cassie_lang|Cassie Lang||Abby Ryder Fortson / Emma Fuhrmann / Kathryn Newton|h|616
darren_cross|Darren Cross|Yellowjacket / M.O.D.O.K.|Corey Stoll|v|616
ava_starr|Ava Starr|Ghost|Hannah John-Kamen|a|616
kang|Kang|Kang der Eroberer|Jonathan Majors|v|-
he_who_remains|He Who Remains||Jonathan Majors|v|tva
victor_timely|Victor Timely||Jonathan Majors|a|-
mobius|Mobius M. Mobius||Owen Wilson|h|tva
sylvie|Sylvie||Sophia Di Martino|a|tva
ravonna_renslayer|Ravonna Renslayer||Gugu Mbatha-Raw|v|tva
hunter_b15|Hunter B-15|Verity Willis|Wunmi Mosaku|h|tva
miss_minutes|Miss Minutes||Tara Strong (Stimme)|v|tva
ouroboros|Ouroboros „O.B.“||Ke Huy Quan|h|tva
casey|Casey|Hunter K-5E|Eugene Cordero|h|tva
mr_paradox|Mr. Paradox||Matthew Macfadyen|v|tva
tchalla|T'Challa|Black Panther|Chadwick Boseman|h|616
shuri|Shuri|Black Panther|Letitia Wright|h|616
okoye|Okoye||Danai Gurira|h|616
nakia|Nakia||Lupita Nyong'o|h|616
killmonger|Erik Killmonger||Michael B. Jordan|v|616
mbaku|M'Baku||Winston Duke|h|616
ramonda|Ramonda||Angela Bassett|h|616
everett_ross|Everett Ross||Martin Freeman|h|616
ulysses_klaue|Ulysses Klaue||Andy Serkis|v|616
namor|Namor||Tenoch Huerta Mejía|a|616
riri_williams|Riri Williams|Ironheart|Dominique Thorne|h|616
parker_robbins|Parker Robbins|The Hood|Anthony Ramos|v|616
natalie_washington|Natalie Washington (KI)||Lyric Ross|h|616
mephisto|Mephisto||Sacha Baron Cohen|v|-
noni|Noni||Winnie Harlow (Stimme)|h|616
helmut_zemo|Helmut Zemo||Daniel Brühl|a|616
peter_parker_holland|Peter Parker|Spider-Man|Tom Holland|h|616
may_parker_holland|May Parker||Marisa Tomei|h|616
mj_holland|Michelle Jones|MJ|Zendaya|h|616
ned_leeds_holland|Ned Leeds||Jacob Batalon|h|616
adrian_toomes|Adrian Toomes|Vulture|Michael Keaton|v|616
mac_gargan|Mac Gargan|Scorpion|Michael Mando|v|616
tombstone|Lonnie Lincoln|Tombstone|Marvin Jones III|v|616
mysterio|Quentin Beck|Mysterio|Jake Gyllenhaal|v|616
jjj_616|J. Jonah Jameson||J. K. Simmons|a|616
stephen_strange|Stephen Strange|Doctor Strange|Benedict Cumberbatch|h|616
wong|Wong||Benedict Wong|h|616
mordo|Karl Mordo||Chiwetel Ejiofor|a|616
ancient_one|Die Älteste|Ancient One|Tilda Swinton|h|616
kaecilius|Kaecilius||Mads Mikkelsen|v|616
dormammu|Dormammu||Benedict Cumberbatch (Stimme)|v|-
christine_palmer|Christine Palmer||Rachel McAdams|h|616
america_chavez|America Chavez||Xochitl Gomez|h|-
clea|Clea||Charlize Theron|h|-
christine_palmer_838|Christine Palmer (Erde-838)||Rachel McAdams|h|838
mordo_838|Karl Mordo (Erde-838)||Chiwetel Ejiofor|a|838
charles_xavier_838|Charles Xavier (Erde-838)|Professor X|Patrick Stewart|h|838
reed_richards_838|Reed Richards (Erde-838)|Mister Fantastic|John Krasinski|h|838
peggy_carter_838|Peggy Carter (Erde-838)|Captain Carter|Hayley Atwell|h|838
maria_rambeau_838|Maria Rambeau (Erde-838)|Captain Marvel|Lashana Lynch|h|838
black_bolt|Blackagar Boltagon|Black Bolt|Anson Mount|h|838
gorr|Gorr|Gorr der Götterschlächter|Christian Bale|v|616
valkyrie|Valkyrie||Tessa Thompson|h|616
korg|Korg||Taika Waititi|h|616
hela|Hela||Cate Blanchett|v|616
grandmaster|Grandmaster||Jeff Goldblum|v|616
zeus|Zeus||Russell Crowe|v|616
shang_chi|Shang-Chi||Simu Liu|h|616
katy|Katy||Awkwafina|h|616
wenwu|Xu Wenwu||Tony Leung|v|616
xialing|Xu Xialing||Meng'er Zhang|h|616
ying_nan|Ying Nan||Michelle Yeoh|h|616
kate_bishop|Kate Bishop|Hawkeye|Hailee Steinfeld|h|616
maya_lopez|Maya Lopez|Echo|Alaqua Cox|a|616
yelena_belova|Yelena Belova||Florence Pugh|a|616
alexei_shostakov|Alexei Shostakov|Red Guardian|David Harbour|a|616
melina_vostokoff|Melina Vostokoff||Rachel Weisz|a|616
dreykov|Dreykov||Ray Winstone|v|616
antonia_dreykov|Antonia Dreykov|Taskmaster|Olga Kurylenko|v|616
valentina|Valentina Allegra de Fontaine||Julia Louis-Dreyfus|v|616
john_walker|John Walker|U.S. Agent|Wyatt Russell|a|616
karli_morgenthau|Karli Morgenthau||Erin Kellyman|v|616
isaiah_bradley|Isaiah Bradley||Carl Lumbly|h|616
joaquin_torres|Joaquin Torres|Falcon|Danny Ramirez|h|616
bob_reynolds|Bob Reynolds|Sentry / Void|Lewis Pullman|a|616
sidewinder|Seth Voelker|Sidewinder|Giancarlo Esposito|v|616
ruth_bat_seraph|Ruth Bat-Seraph||Shira Haas|h|616
sersi|Sersi||Gemma Chan|h|616
ikaris|Ikaris||Richard Madden|v|616
thena|Thena||Angelina Jolie|h|616
ajak|Ajak||Salma Hayek|h|616
kingo|Kingo||Kumail Nanjiani|h|616
sprite|Sprite||Lia McHugh|a|616
phastos|Phastos||Brian Tyree Henry|h|616
makkari|Makkari||Lauren Ridloff|h|616
druig|Druig||Barry Keoghan|h|616
gilgamesh|Gilgamesh||Ma Dong-seok|h|616
kro|Kro||Bill Skarsgård (Stimme)|v|616
dane_whitman|Dane Whitman|Black Knight|Kit Harington|h|616
eros|Eros|Starfox|Harry Styles|h|616
arishem|Arishem||David Kaye (Stimme)|a|616
marc_spector|Marc Spector / Steven Grant|Moon Knight|Oscar Isaac|a|616
layla_el_faouly|Layla El-Faouly|Scarlet Scarab|May Calamawy|h|616
arthur_harrow|Arthur Harrow||Ethan Hawke|v|616
khonshu|Khonshu||F. Murray Abraham (Stimme)|a|616
jennifer_walters|Jennifer Walters|She-Hulk|Tatiana Maslany|h|616
titania|Titania||Jameela Jamil|v|616
todd_phelps|Todd Phelps|HulkKing|Jon Bass|v|616
kamala_khan|Kamala Khan|Ms. Marvel|Iman Vellani|h|616
bruno_carrelli|Bruno Carrelli||Matt Lintz|h|616
kamran|Kamran||Rish Shah|h|616
najma|Najma||Nimra Bucha|v|616
dar_benn|Dar-Benn||Zawe Ashton|v|616
g_iah|G'iah||Emilia Clarke|h|616
gravik|Gravik||Kingsley Ben-Adir|v|616
sonya_falsworth|Sonya Falsworth||Olivia Colman|a|616
jack_russell|Jack Russell|Werewolf by Night|Gael García Bernal|h|616
elsa_bloodstone|Elsa Bloodstone||Laura Donnelly|h|616
verussa_bloodstone|Verussa Bloodstone||Harriet Sansom Harris|v|616
man_thing|Ted Sallis|Man-Thing|Carey Jones|h|616
simon_williams|Simon Williams|Wonder Man|Yahya Abdul-Mateen II|h|616
von_kovak|Von Kovak||Zlatko Burić|h|616
demarr_davis|DeMarr Davis|Doorman|Byron Bowers|h|616
p_cleary|P. Cleary||Arian Moayed|a|616
matt_murdock|Matt Murdock|Daredevil|Charlie Cox|h|616
wilson_fisk|Wilson Fisk|Kingpin|Vincent D'Onofrio|v|616
karen_page|Karen Page||Deborah Ann Woll|h|616
foggy_nelson|Foggy Nelson||Elden Henson|h|616
vanessa_fisk|Vanessa Fisk||Ayelet Zurer|v|616
stick|Stick||Scott Glenn|a|616
elektra|Elektra Natchios||Élodie Yung|a|616
madame_gao|Madame Gao||Wai Ching Ho|v|616
bullseye|Benjamin Poindexter|Bullseye|Wilson Bethel|v|616
heather_glenn|Heather Glenn||Margarita Levieva|a|616
daniel_blake|Daniel Blake||Michael Gandolfini|a|616
muse|Bastian Cooper|Muse|Hunter Doohan|v|616
buck_cashman|Buck Cashman||Arty Froushan|v|616
white_tiger|Hector Ayala|White Tiger|Kamar de los Reyes|h|616
jessica_jones|Jessica Jones||Krysten Ritter|h|616
kilgrave|Kilgrave||David Tennant|v|616
trish_walker|Trish Walker|Hellcat|Rachael Taylor|a|616
jeri_hogarth|Jeri Hogarth||Carrie-Anne Moss|a|616
alisa_jones|Alisa Jones||Janet McTeer|a|616
gregory_salinger|Gregory Salinger||Jeremy Bobb|v|616
luke_cage|Luke Cage||Mike Colter|h|616
claire_temple|Claire Temple||Rosario Dawson|h|616
cottonmouth|Cornell Stokes|Cottonmouth|Mahershala Ali|v|616
mariah_dillard|Mariah Dillard||Alfre Woodard|v|616
diamondback|Willis Stryker|Diamondback|Erik LaRay Harvey|v|616
misty_knight|Misty Knight||Simone Missick|h|616
bushmaster|John McIver|Bushmaster|Mustafa Shakir|v|616
danny_rand|Danny Rand|Iron Fist|Finn Jones|h|616
colleen_wing|Colleen Wing||Jessica Henwick|h|616
ward_meachum|Ward Meachum||Tom Pelphrey|a|616
harold_meachum|Harold Meachum||David Wenham|v|616
davos|Davos|Steel Serpent|Sacha Dhawan|v|616
mary_walker|Mary Walker|Typhoid Mary|Alice Eve|v|616
alexandra_reid|Alexandra Reid||Sigourney Weaver|v|616
frank_castle|Frank Castle|Punisher|Jon Bernthal|a|616
billy_russo|Billy Russo|Jigsaw|Ben Barnes|v|616
david_lieberman|David Lieberman|Micro|Ebon Moss-Bachrach|h|616
dinah_madani|Dinah Madani||Amber Rose Revah|h|616
curtis_hoyle|Curtis Hoyle||Jason R. Moore|h|616
amy_bendix|Amy Bendix||Giorgia Whigham|h|616
john_pilgrim|John Pilgrim||Josh Stewart|v|616
ma_gnucci|Isabella „Ma“ Gnucci||Judith Light|v|616
bkai|B'Kai|Memnon|Larry Herron (Stimme)|h|616
basha|Basha||Jacques Colimon (Stimme)|h|616
tafari|Tafari||Zeke Alton (Stimme)|h|616
nkati|Nkati|The Lion|Cress Williams (Stimme)|v|616
abraham_erskine|Abraham Erskine||Stanley Tucci|h|616
mar_vell|Mar-Vell / Wendy Lawson||Annette Bening|h|616
ho_yinsen|Ho Yinsen||Shaun Toub|h|616
laufey|Laufey||Colm Feore|v|616
bennie_pollack|Benjamin Pollack||Jesse Bradford|a|616
claire_wise|Claire Wise||Lizzy Caplan|a|616
collector|Taneleer Tivan|The Collector|Benicio del Toro|v|616
luis|Luis||Michael Peña|h|616
will_simpson|Will Simpson|Nuke|Wil Traval|v|616
malcolm_ducasse|Malcolm Ducasse||Eka Darville|h|616
bakuto|Bakuto||Ramón Rodríguez|v|616
ben_urich|Ben Urich||Vondie Curtis-Hall|h|616
james_wesley|James Wesley||Toby Leonard Moore|v|616
shades|Hernan Alvarez|Shades|Theo Rossi|v|616
joy_meachum|Joy Meachum||Jessica Stroup|a|616
maya_hansen|Maya Hansen||Rebecca Hall|a|616
harley_keener|Harley Keener||Ty Simpkins|h|616
william_rawlins|William Rawlins|Agent Orange|Paul Schulze|v|616
bill_foster|Bill Foster||Laurence Fishburne|h|616
eleanor_bishop|Eleanor Bishop||Vera Farmiga|v|616
jean_grey_sink|Jean Grey||Sadie Sink|a|616
bill_metzger|Bill Metzger||Tramell Tillman|v|616
jocasta|Jo Carrington|Jocasta|T'Nia Miller|v|616
paladin|Paul Denning|Paladin|Todd Stashwick|a|616
mr_charles|Mr. Charles||Matthew Lillard|v|616
jack_duquesne|Jack Duquesne|Swordsman|Tony Dalton|h|616
kirsten_mcduffie|Kirsten McDuffie||Nikki M. James|h|616
jennifer_kale|Jennifer Kale||Sasheer Zamata|h|616
alice_wu_gulliver|Alice Wu-Gulliver||Ali Ahn|h|616
victor_von_doom|Victor von Doom|Doctor Doom|Robert Downey Jr.|v|-
reed_richards_828|Reed Richards|Mister Fantastic|Pedro Pascal|h|828
sue_storm_828|Sue Storm|Invisible Woman|Vanessa Kirby|h|828
johnny_storm_828|Johnny Storm|Human Torch|Joseph Quinn|h|828
ben_grimm_828|Ben Grimm|The Thing|Ebon Moss-Bachrach|h|828
franklin_richards_828|Franklin Richards||(Baby)|h|828
galactus|Galactus||Ralph Ineson|v|828
shalla_bal|Shalla-Bal|Silver Surfer|Julia Garner|a|828
harvey_elder|Harvey Elder|Mole Man|Paul Walter Hauser|a|828
uatu|Uatu|The Watcher|Jeffrey Wright (Stimme)|h|-
captain_carter|Peggy Carter|Captain Carter|Hayley Atwell (Stimme)|h|-
strange_supreme|Stephen Strange|Strange Supreme|Benedict Cumberbatch (Stimme)|a|-
tchalla_starlord|T'Challa|Star-Lord|Chadwick Boseman (Stimme)|h|-
kahhori|Kahhori||Devery Jacobs (Stimme)|h|-
charles_xavier_fox|Charles Xavier|Professor X|Patrick Stewart / James McAvoy|h|x10o
magneto_fox|Erik Lehnsherr|Magneto|Ian McKellen / Michael Fassbender|a|x10o
mystique_fox|Raven Darkhölme|Mystique|Rebecca Romijn / Jennifer Lawrence|a|x10o
beast_fox|Hank McCoy|Beast|Kelsey Grammer / Nicholas Hoult|h|x10o
cyclops_fox|Scott Summers|Cyclops|James Marsden / Tye Sheridan|h|x10o
jean_grey_fox|Jean Grey|Phoenix|Famke Janssen / Sophie Turner|h|x10o
storm_fox|Ororo Munroe|Storm|Halle Berry / Alexandra Shipp|h|x10o
nightcrawler_fox|Kurt Wagner|Nightcrawler|Alan Cumming / Kodi Smit-McPhee|h|x10o
rogue_fox|Rogue||Anna Paquin|h|x10o
iceman_fox|Bobby Drake|Iceman|Shawn Ashmore|h|x10o
kitty_pryde_fox|Kitty Pryde|Shadowcat|Elliot Page|h|x10o
logan_fox|Logan|Wolverine|Hugh Jackman|a|x10o
sabretooth_fox|Victor Creed|Sabretooth|Tyler Mane / Liev Schreiber|v|x10o
william_stryker|William Stryker||Brian Cox / Danny Huston / Josh Helman|v|x10o
sebastian_shaw|Sebastian Shaw||Kevin Bacon|v|x10o
emma_frost_fox|Emma Frost||January Jones|v|x10o
havok_fox|Alex Summers|Havok|Lucas Till|h|x10o
moira_mactaggert|Moira MacTaggert||Olivia Williams / Rose Byrne|h|x10o
bolivar_trask|Bolivar Trask||Peter Dinklage|v|x10o
quicksilver_fox|Peter Maximoff|Quicksilver|Evan Peters|h|x10n
apocalypse|En Sabah Nur|Apocalypse|Brendan Pedder / Oscar Isaac|v|x10n
vuk|Vuk||Jessica Chastain|v|-
yashida|Ichirō Yashida|Silver Samurai|Hal Yamanouchi|v|x10o
mariko_yashida|Mariko Yashida||Tao Okamoto|h|x10o
yukio|Yukio||Rila Fukushima|h|x10o
viper_fox|Viper||Svetlana Khodchenkova|v|x10o
banshee_fox|Sean Cassidy|Banshee|Caleb Landry Jones|h|x10o
kayla_silverfox|Kayla Silverfox||Lynn Collins|h|x10o
gambit_fox|Remy LeBeau|Gambit|Taylor Kitsch|h|x10o
lady_deathstrike_fox|Yuriko Oyama|Lady Deathstrike|Kelly Hu|v|x10o
pyro_fox|John Allerdyce|Pyro|Aaron Stanford|v|x10o
juggernaut_fox|Cain Marko|Juggernaut|Vinnie Jones / Ryan Reynolds (Stimme, Motion Capture)|v|x10o
angel_fox|Warren Worthington III|Angel|Ben Foster / Ben Hardy|h|x10o
psylocke_fox|Elizabeth Braddock|Psylocke|Olivia Munn|v|x10n
shingen_yashida|Shingen Yashida||Hiroyuki Sanada|v|x10o
laura_kinney|Laura Kinney|X-23|Dafne Keen|h|x10n
donald_pierce|Donald Pierce||Boyd Holbrook|v|x10n
caliban_fox|Caliban||Stephen Merchant|h|x10n
wade_wilson|Wade Wilson|Deadpool|Ryan Reynolds|a|x10n
vanessa_carlysle|Vanessa Carlysle||Morena Baccarin|h|x10n
ajax|Francis Freeman|Ajax|Ed Skrein|v|x10n
colossus_fox|Piotr Rasputin|Colossus|Stefan Kapičić (Stimme)|h|x10n
negasonic|Ellie Phimister|Negasonic Teenage Warhead|Brianna Hildebrand|h|x10n
cable|Nathan Summers|Cable|Josh Brolin|a|-
domino|Neena Thurman|Domino|Zazie Beetz|h|x10n
russell_collins|Russell Collins|Firefist|Julian Dennison|a|x10n
cassandra_nova|Cassandra Nova||Emma Corrin|v|-
gambit_tatum|Remy LeBeau|Gambit|Channing Tatum|h|-
dani_moonstar|Danielle Moonstar|Mirage|Blu Hunt|h|x10n
illyana_rasputin|Illyana Rasputin|Magik|Anya Taylor-Joy|a|x10n
rahne_sinclair|Rahne Sinclair|Wolfsbane|Maisie Williams|h|x10n
sam_guthrie|Sam Guthrie|Cannonball|Charlie Heaton|h|x10n
roberto_da_costa|Roberto da Costa|Sunspot|Henry Zaga|h|x10n
cecilia_reyes|Cecilia Reyes||Alice Braga|a|x10n
weasel|Weasel||T. J. Miller|h|x10n
angel_dust|Angel Dust||Gina Carano|v|x10n
zander_rice|Zander Rice||Richard E. Grant|v|x10n
peter_parker_maguire|Peter Parker|Spider-Man|Tobey Maguire|h|raimi
mary_jane_raimi|Mary Jane Watson||Kirsten Dunst|h|raimi
harry_osborn_raimi|Harry Osborn|New Goblin|James Franco|a|raimi
norman_osborn_raimi|Norman Osborn|Green Goblin|Willem Dafoe|v|raimi
may_parker_raimi|May Parker||Rosemary Harris|h|raimi
jjj_raimi|J. Jonah Jameson||J. K. Simmons|a|raimi
otto_octavius_raimi|Otto Octavius|Doc Ock|Alfred Molina|v|raimi
flint_marko_raimi|Flint Marko|Sandman|Thomas Haden Church|v|raimi
eddie_brock_grace|Eddie Brock|Venom|Topher Grace|v|raimi
ben_parker_raimi|Ben Parker||Cliff Robertson|h|raimi
gwen_stacy_raimi|Gwen Stacy||Bryce Dallas Howard|h|raimi
peter_parker_garfield|Peter Parker|Spider-Man|Andrew Garfield|h|webb
gwen_stacy_webb|Gwen Stacy||Emma Stone|h|webb
curt_connors_webb|Curt Connors|Lizard|Rhys Ifans|v|webb
george_stacy|George Stacy||Denis Leary|h|webb
may_parker_webb|May Parker||Sally Field|h|webb
harry_osborn_webb|Harry Osborn|Green Goblin|Dane DeHaan|v|webb
max_dillon_webb|Max Dillon|Electro|Jamie Foxx|v|webb
ben_parker_webb|Ben Parker||Martin Sheen|h|webb
rhino_webb|Aleksei Sytsevich|Rhino|Paul Giamatti|v|webb
eddie_brock_hardy|Eddie Brock|Venom|Tom Hardy|a|ssu
anne_weying|Anne Weying||Michelle Williams|h|ssu
carlton_drake|Carlton Drake|Riot|Riz Ahmed|v|ssu
cletus_kasady|Cletus Kasady|Carnage|Woody Harrelson|v|ssu
frances_barrison|Frances Barrison|Shriek|Naomie Harris|v|ssu
patrick_mulligan|Patrick Mulligan|Toxin|Stephen Graham|h|ssu
knull|Knull||Andy Serkis|v|-
blade_knight|Eric Brooks|Blade Knight|Todd Williams (Stimme)|h|-
blade_snipes|Eric Brooks|Blade|Wesley Snipes|h|-
elektra_garner|Elektra Natchios|Elektra|Jennifer Garner|a|-
johnny_storm_evans|Johnny Storm|Human Torch|Chris Evans|h|-
rex_strickland|Rex Strickland||Chiwetel Ejiofor|a|ssu
michael_morbius|Michael Morbius||Jared Leto|a|ssu
milo_morbius|Lucien „Milo“||Matt Smith|v|ssu
martine_bancroft|Martine Bancroft||Adria Arjona|h|ssu
cassandra_webb|Cassandra Webb|Madame Web|Dakota Johnson|h|ssu
ezekiel_sims|Ezekiel Sims||Tahar Rahim|v|ssu
julia_carpenter|Julia Carpenter||Sydney Sweeney|h|ssu
mattie_franklin|Mattie Franklin||Celeste O'Connor|h|ssu
anya_corazon|Anya Corazon||Isabela Merced|h|ssu
sergei_kravinoff|Sergei Kravinoff|Kraven|Aaron Taylor-Johnson|a|ssu
nikolai_kravinoff|Nikolai Kravinoff||Russell Crowe|v|ssu
dmitri_smerdyakov|Dmitri Smerdyakov|Chameleon|Fred Hechinger|v|ssu
aleksei_sytsevich_ssu|Aleksei Sytsevich|Rhino|Alessandro Nivola|v|ssu
calypso|Calypso||Ariana DeBose|h|ssu
ben_parker_ssu|Ben Parker||Adam Scott|h|ssu
teddy_paine|Teddy Paine||Juno Temple|h|ssu
the_foreigner|The Foreigner||Christopher Abbott|v|ssu
miles_morales|Miles Morales|Spider-Man|Shameik Moore (Stimme)|h|sv
peter_b_parker|Peter B. Parker|Spider-Man|Jake Johnson (Stimme)|h|sv
gwen_stacy_sv|Gwen Stacy|Spider-Woman|Hailee Steinfeld (Stimme)|h|sv
kingpin_sv|Wilson Fisk|Kingpin|Liev Schreiber (Stimme)|v|sv
aaron_davis|Aaron Davis|Prowler|Mahershala Ali (Stimme)|a|sv
olivia_octavius|Olivia Octavius|Doc Ock|Kathryn Hahn (Stimme)|v|sv
jefferson_davis|Jefferson Davis||Brian Tyree Henry (Stimme)|h|sv
spider_noir|Peter Parker|Spider-Man Noir|Nicolas Cage (Stimme)|h|sv
peni_parker|Peni Parker|SP//dr|Kimiko Glenn (Stimme)|h|sv
spider_ham|Peter Porker|Spider-Ham|John Mulaney (Stimme)|h|sv
miguel_ohara|Miguel O'Hara|Spider-Man 2099|Oscar Isaac (Stimme)|a|sv
spot|Jonathan Ohnn|The Spot|Jason Schwartzman (Stimme)|v|sv
hobie_brown|Hobie Brown|Spider-Punk|Daniel Kaluuya (Stimme)|h|sv
pavitr_prabhakar|Pavitr Prabhakar|Spider-Man India|Karan Soni (Stimme)|h|sv
jessica_drew|Jessica Drew|Spider-Woman|Issa Rae (Stimme)|h|sv
george_stacy_sv|George Stacy||Shea Whigham (Stimme)|h|sv
miles_g_morales|Miles G. Morales|Prowler|Jharrel Jerome (Stimme)|v|sv
"""

# title -> "char:role ..." role l/s/c ; trailing ? = announced
A = {
"eyes": "noni:l bkai:l basha:l tafari:l nkati:s",
"cap1": "steve_rogers:l peggy_carter:s bucky_barnes:s red_skull:s howard_stark:s arnim_zola:s abraham_erskine:s nick_fury:c",
"os_carter": "peggy_carter:l howard_stark:c",
"xm_fc": "charles_xavier_fox:l magneto_fox:l mystique_fox:s beast_fox:s sebastian_shaw:s emma_frost_fox:s havok_fox:s moira_mactaggert:s banshee_fox:s logan_fox:c",
"xm_ow": "logan_fox:l sabretooth_fox:s william_stryker:s wade_wilson:s kayla_silverfox:s gambit_fox:s charles_xavier_fox:c",
"capm": "carol_danvers:l nick_fury:s talos:s yon_rogg:s maria_rambeau:s monica_rambeau:s supreme_intelligence:s ronan:s phil_coulson:s mar_vell:s steve_rogers:c natasha_romanoff:c bruce_banner:c james_rhodes:c",
"xm1": "logan_fox:l rogue_fox:l charles_xavier_fox:s magneto_fox:s jean_grey_fox:s cyclops_fox:s storm_fox:s mystique_fox:s sabretooth_fox:s iceman_fox:s",
"sm1": "peter_parker_maguire:l norman_osborn_raimi:s mary_jane_raimi:s harry_osborn_raimi:s may_parker_raimi:s jjj_raimi:s ben_parker_raimi:s",
"xm2": "logan_fox:l charles_xavier_fox:s magneto_fox:s jean_grey_fox:s cyclops_fox:s storm_fox:s mystique_fox:s nightcrawler_fox:s rogue_fox:s iceman_fox:s william_stryker:s lady_deathstrike_fox:s pyro_fox:s",
"mweb": "cassandra_webb:l ezekiel_sims:s julia_carpenter:s mattie_franklin:s anya_corazon:s ben_parker_ssu:s",
"sm2": "peter_parker_maguire:l otto_octavius_raimi:s mary_jane_raimi:s harry_osborn_raimi:s may_parker_raimi:s jjj_raimi:s norman_osborn_raimi:c ben_parker_raimi:c",
"sm3": "peter_parker_maguire:l mary_jane_raimi:s harry_osborn_raimi:s flint_marko_raimi:s eddie_brock_grace:s may_parker_raimi:s jjj_raimi:s gwen_stacy_raimi:s norman_osborn_raimi:c ben_parker_raimi:c",
"xm3": "logan_fox:l jean_grey_fox:s charles_xavier_fox:s magneto_fox:s storm_fox:s beast_fox:s rogue_fox:s iceman_fox:s kitty_pryde_fox:s mystique_fox:s cyclops_fox:s pyro_fox:s juggernaut_fox:s angel_fox:s moira_mactaggert:c",
"im1": "tony_stark:l pepper_potts:s obadiah_stane:s james_rhodes:s happy_hogan:s phil_coulson:s ho_yinsen:s nick_fury:c",
"im2": "tony_stark:l pepper_potts:s james_rhodes:s natasha_romanoff:s ivan_vanko:s justin_hammer:s nick_fury:s happy_hogan:s phil_coulson:s howard_stark:s",
"hulk": "bruce_banner:l betty_ross:s thaddeus_ross:s emil_blonsky:s samuel_sterns:s tony_stark:c",
"os_hammer": "phil_coulson:l",
"thor1": "thor:l loki:s odin:s jane_foster:s erik_selvig:s darcy_lewis:s heimdall:s frigga:s sif:s phil_coulson:s laufey:s clint_barton:c nick_fury:c",
"os_cons": "phil_coulson:l jasper_sitwell:l tony_stark:c thaddeus_ross:c",
"av1": "tony_stark:l steve_rogers:l thor:l natasha_romanoff:l bruce_banner:l clint_barton:l loki:s nick_fury:s phil_coulson:s maria_hill:s erik_selvig:s thanos:c pepper_potts:c",
"os_47": "jasper_sitwell:s bennie_pollack:l claire_wise:l",
"thor2": "thor:l loki:s jane_foster:s malekith:s odin:s frigga:s heimdall:s darcy_lewis:s erik_selvig:s sif:s collector:c",
"wolv2": "logan_fox:l mariko_yashida:s yukio:s yashida:s viper_fox:s jean_grey_fox:s shingen_yashida:s charles_xavier_fox:c magneto_fox:c",
"tasm1": "peter_parker_garfield:l gwen_stacy_webb:s curt_connors_webb:s george_stacy:s may_parker_webb:s ben_parker_webb:s",
"im3": "tony_stark:l pepper_potts:s james_rhodes:s aldrich_killian:s trevor_slattery:s happy_hogan:s maya_hansen:s harley_keener:s bruce_banner:c",
"os_mand": "trevor_slattery:l justin_hammer:c",
"cap2": "steve_rogers:l natasha_romanoff:l sam_wilson:s bucky_barnes:l nick_fury:s alexander_pierce:s brock_rumlow:s maria_hill:s sharon_carter:s arnim_zola:s jasper_sitwell:s peggy_carter:c wanda_maximoff:c pietro_maximoff:c",
"dofp": "logan_fox:l charles_xavier_fox:l magneto_fox:s mystique_fox:s beast_fox:s bolivar_trask:s quicksilver_fox:s storm_fox:s kitty_pryde_fox:s iceman_fox:s william_stryker:s jean_grey_fox:c cyclops_fox:c rogue_fox:c apocalypse:c havok_fox:c",
"gotg1": "peter_quill:l gamora:l drax:l rocket:l groot:l ronan:s nebula:s yondu:s collector:s kraglin:s thanos:c",
"groot1": "groot:l",
"gotg2": "peter_quill:l gamora:l drax:l rocket:l groot:l nebula:s yondu:s ego:s mantis:s ayesha:s kraglin:s",
"groot2": "groot:l rocket:c uatu:c",
"tasm2": "peter_parker_garfield:l gwen_stacy_webb:s max_dillon_webb:s harry_osborn_webb:s may_parker_webb:s rhino_webb:s",
"dd1": "matt_murdock:l wilson_fisk:s foggy_nelson:s karen_page:s vanessa_fisk:s stick:s madame_gao:s claire_temple:s ben_urich:s james_wesley:s",
"jj1": "jessica_jones:l kilgrave:s trish_walker:s luke_cage:s jeri_hogarth:s will_simpson:s malcolm_ducasse:s claire_temple:c",
"av2": "tony_stark:l steve_rogers:l thor:l bruce_banner:l natasha_romanoff:l clint_barton:l ultron:s wanda_maximoff:s pietro_maximoff:s vision:s nick_fury:s james_rhodes:s ulysses_klaue:s maria_hill:s sam_wilson:c thanos:c erik_selvig:c peggy_carter:c heimdall:c",
"antman": "scott_lang:l hope_van_dyne:s hank_pym:s darren_cross:s sam_wilson:s cassie_lang:s luis:s steve_rogers:c bucky_barnes:c peggy_carter:c howard_stark:c janet_van_dyne:c",
"xm_apo": "apocalypse:l charles_xavier_fox:l magneto_fox:l mystique_fox:l beast_fox:s cyclops_fox:s jean_grey_fox:s storm_fox:s nightcrawler_fox:s quicksilver_fox:s moira_mactaggert:s william_stryker:s havok_fox:s logan_fox:c angel_fox:s psylocke_fox:s",
"xm_dp": "jean_grey_fox:l charles_xavier_fox:s magneto_fox:s mystique_fox:s beast_fox:s cyclops_fox:s storm_fox:s nightcrawler_fox:s quicksilver_fox:s vuk:s",
"dd2": "matt_murdock:l frank_castle:s elektra:s karen_page:s foggy_nelson:s stick:s wilson_fisk:s madame_gao:s claire_temple:s jeri_hogarth:c",
"lc1": "luke_cage:l cottonmouth:s mariah_dillard:s diamondback:s misty_knight:s claire_temple:s shades:s",
"if1": "danny_rand:l colleen_wing:s ward_meachum:s harold_meachum:s madame_gao:s claire_temple:s davos:s bakuto:s joy_meachum:s",
"def": "matt_murdock:l jessica_jones:l luke_cage:l danny_rand:l alexandra_reid:s elektra:s stick:s madame_gao:s colleen_wing:s claire_temple:s misty_knight:s trish_walker:s foggy_nelson:s karen_page:s malcolm_ducasse:s bakuto:s jeri_hogarth:c",
"dp1": "wade_wilson:l vanessa_carlysle:s ajax:s colossus_fox:s negasonic:s weasel:s angel_dust:s",
"cw": "steve_rogers:l tony_stark:l bucky_barnes:s natasha_romanoff:s sam_wilson:s james_rhodes:s vision:s wanda_maximoff:s clint_barton:s scott_lang:s tchalla:s peter_parker_holland:s helmut_zemo:s thaddeus_ross:s sharon_carter:s brock_rumlow:s everett_ross:s howard_stark:c may_parker_holland:c",
"bw": "natasha_romanoff:l yelena_belova:l alexei_shostakov:s melina_vostokoff:s dreykov:s antonia_dreykov:s valentina:c thaddeus_ross:c",
"bp": "tchalla:l killmonger:s nakia:s okoye:s shuri:s ramonda:s mbaku:s everett_ross:s ulysses_klaue:s bucky_barnes:c",
"smh": "peter_parker_holland:l tony_stark:s adrian_toomes:s happy_hogan:s may_parker_holland:s ned_leeds_holland:s mj_holland:s mac_gargan:s pepper_potts:c steve_rogers:c",
"pun1": "frank_castle:l billy_russo:s david_lieberman:s dinah_madani:s curtis_hoyle:s karen_page:s william_rawlins:s",
"ds1": "stephen_strange:l wong:s mordo:s ancient_one:s kaecilius:s christine_palmer:s dormammu:s thor:c",
"jj2": "jessica_jones:l trish_walker:s alisa_jones:s jeri_hogarth:s kilgrave:c",
"lc2": "luke_cage:l bushmaster:s mariah_dillard:s misty_knight:s claire_temple:s danny_rand:c shades:s",
"if2": "danny_rand:l colleen_wing:s ward_meachum:s davos:s mary_walker:s misty_knight:s",
"dd3": "matt_murdock:l wilson_fisk:s bullseye:s karen_page:s foggy_nelson:s vanessa_fisk:s",
"thor3": "thor:l loki:s bruce_banner:s valkyrie:s hela:s grandmaster:s korg:s heimdall:s odin:s stephen_strange:c",
"dp2": "wade_wilson:l cable:s domino:s russell_collins:s colossus_fox:s negasonic:s vanessa_carlysle:s juggernaut_fox:s",
"pun2": "frank_castle:l billy_russo:s amy_bendix:s john_pilgrim:s dinah_madani:s curtis_hoyle:s",
"jj3": "jessica_jones:l trish_walker:s gregory_salinger:s jeri_hogarth:s luke_cage:c",
"venom1": "eddie_brock_hardy:l carlton_drake:s anne_weying:s cletus_kasady:c",
"antwasp": "scott_lang:l hope_van_dyne:l hank_pym:s janet_van_dyne:s ava_starr:s cassie_lang:s jimmy_woo:s bill_foster:s luis:s",
"iw": "thanos:l tony_stark:l steve_rogers:s thor:l bruce_banner:s natasha_romanoff:s stephen_strange:s peter_parker_holland:s peter_quill:s gamora:s loki:s vision:s wanda_maximoff:s tchalla:s rocket:s groot:s nebula:s drax:s mantis:s james_rhodes:s sam_wilson:s bucky_barnes:s okoye:s shuri:s wong:s nick_fury:c heimdall:c red_skull:c pepper_potts:c maria_hill:c",
"eg": "tony_stark:l steve_rogers:l thor:l natasha_romanoff:l bruce_banner:l clint_barton:l rocket:s nebula:s scott_lang:s carol_danvers:s thanos:s james_rhodes:s pepper_potts:s peter_parker_holland:s gamora:s stephen_strange:s sam_wilson:s peggy_carter:c loki_tva:c wanda_maximoff:c tchalla:c bucky_barnes:c okoye:c ancient_one:c howard_stark:c frigga:c peter_quill:c hope_van_dyne:c valkyrie:c cassie_lang:c red_skull:c",
"loki1": "loki_tva:l mobius:l sylvie:l ravonna_renslayer:s hunter_b15:s miss_minutes:s he_who_remains:s casey:s",
"wi1": "uatu:l captain_carter:s strange_supreme:s tchalla_starlord:s killmonger:s ultron:s natasha_romanoff:s thor:s nick_fury:s gamora:s steve_rogers:s red_skull:s thanos:s loki:s hank_pym:s christine_palmer:s bruce_banner:s peter_parker_holland:s tony_stark:s",
"zomb": "kamala_khan:l yelena_belova:l riri_williams:l kate_bishop:l alexei_shostakov:s shang_chi:s katy:s wanda_maximoff:s thor:s valkyrie:s helmut_zemo:s peter_parker_holland:s blade_knight:s",
"wv": "wanda_maximoff:l vision:l agatha_harkness:s monica_rambeau:s jimmy_woo:s darcy_lewis:s tyler_hayward:s white_vision:s billy_maximoff:s tommy_maximoff:s",
"sc": "shang_chi:l katy:s wenwu:s xialing:s ying_nan:s wong:c trevor_slattery:s emil_blonsky:c carol_danvers:c bruce_banner:c",
"fws": "sam_wilson:l bucky_barnes:l john_walker:s karli_morgenthau:s helmut_zemo:s sharon_carter:s isaiah_bradley:s joaquin_torres:s valentina:c",
"ffh": "peter_parker_holland:l mysterio:s mj_holland:s ned_leeds_holland:s nick_fury:s talos:s happy_hogan:s may_parker_holland:s maria_hill:s jjj_616:c",
"eter": "sersi:l ikaris:s thena:s ajak:s kingo:s sprite:s phastos:s makkari:s druig:s gilgamesh:s kro:s dane_whitman:s arishem:s eros:c",
"ltbc": "eddie_brock_hardy:l cletus_kasady:s frances_barrison:s anne_weying:s patrick_mulligan:s jjj_616:c peter_parker_holland:c",
"nwh": "peter_parker_holland:l peter_parker_maguire:s peter_parker_garfield:s stephen_strange:s mj_holland:s ned_leeds_holland:s may_parker_holland:s happy_hogan:s wong:s norman_osborn_raimi:s otto_octavius_raimi:s max_dillon_webb:s curt_connors_webb:s flint_marko_raimi:s jjj_616:s matt_murdock:c eddie_brock_hardy:c",
"morb": "michael_morbius:l milo_morbius:s martine_bancroft:s adrian_toomes:c",
"itsv": "miles_morales:l peter_b_parker:s gwen_stacy_sv:s kingpin_sv:s aaron_davis:s olivia_octavius:s jefferson_davis:s spider_noir:s peni_parker:s spider_ham:s miguel_ohara:c",
"atsv": "miles_morales:l gwen_stacy_sv:l spot:s miguel_ohara:s peter_b_parker:s hobie_brown:s pavitr_prabhakar:s jessica_drew:s jefferson_davis:s aaron_davis:c george_stacy_sv:s miles_g_morales:s",
"mom": "stephen_strange:l wanda_maximoff:s america_chavez:s wong:s christine_palmer_838:s mordo_838:s charles_xavier_838:s reed_richards_838:s peggy_carter_838:s maria_rambeau_838:s black_bolt:s clea:c christine_palmer:c",
"hawk": "clint_barton:l kate_bishop:l yelena_belova:s maya_lopez:s wilson_fisk:s eleanor_bishop:s",
"mk": "marc_spector:l layla_el_faouly:s arthur_harrow:s khonshu:s",
"bp2": "shuri:l ramonda:s okoye:s nakia:s mbaku:s namor:s riri_williams:s everett_ross:s valentina:s",
"echo": "maya_lopez:l wilson_fisk:s matt_murdock:c",
"shulk": "jennifer_walters:l bruce_banner:s emil_blonsky:s titania:s todd_phelps:s wong:s matt_murdock:s",
"msm": "kamala_khan:l bruno_carrelli:s kamran:s najma:s carol_danvers:c",
"thor4": "thor:l jane_foster:l gorr:s valkyrie:s korg:s zeus:s peter_quill:c drax:c mantis:c nebula:c rocket:c groot:c kraglin:c heimdall:c sif:c darcy_lewis:c erik_selvig:c",
"iheart": "riri_williams:l parker_robbins:s natalie_washington:s mephisto:s",
"wbn": "jack_russell:l elsa_bloodstone:l verussa_bloodstone:s man_thing:s",
"hol": "mantis:l drax:l peter_quill:s rocket:s groot:s nebula:s kraglin:s cosmo:s",
"quant": "scott_lang:l hope_van_dyne:l kang:s janet_van_dyne:s hank_pym:s cassie_lang:s darren_cross:s loki_tva:c mobius:c victor_timely:c",
"gotg3": "rocket:l peter_quill:l gamora:s drax:s mantis:s nebula:s groot:s high_evolutionary:s adam_warlock:s kraglin:s cosmo:s ayesha:s",
"si": "nick_fury:l talos:s g_iah:s gravik:s maria_hill:s james_rhodes:s sonya_falsworth:s everett_ross:c",
"marv": "carol_danvers:l monica_rambeau:l kamala_khan:l nick_fury:s dar_benn:s valkyrie:c kate_bishop:c beast_fox:c",
"loki2": "loki_tva:l sylvie:s mobius:l ouroboros:s victor_timely:s ravonna_renslayer:s miss_minutes:s hunter_b15:s casey:s he_who_remains:s",
"wi2": "uatu:l captain_carter:s kahhori:s strange_supreme:s nebula:s peter_quill:s happy_hogan:s hela:s tony_stark:s",
"nm": "dani_moonstar:l illyana_rasputin:s rahne_sinclair:s sam_guthrie:s roberto_da_costa:s cecilia_reyes:s",
"logan": "logan_fox:l charles_xavier_fox:s laura_kinney:s donald_pierce:s caliban_fox:s zander_rice:s",
"dw": "wade_wilson:l logan_fox:l cassandra_nova:s mr_paradox:s laura_kinney:s gambit_tatum:s hunter_b15:s vanessa_carlysle:s blade_snipes:s elektra_garner:s johnny_storm_evans:c",
"krav": "sergei_kravinoff:l nikolai_kravinoff:s dmitri_smerdyakov:s aleksei_sytsevich_ssu:s calypso:s the_foreigner:s",
"v3": "eddie_brock_hardy:l knull:s rex_strickland:s patrick_mulligan:s teddy_paine:s",
"agatha": "agatha_harkness:l billy_maximoff:s rio_vidal:s lilia_calderu:s jennifer_kale:s alice_wu_gulliver:s",
"wi3": "uatu:l captain_carter:s strange_supreme:s kahhori:s bruce_banner:s alexei_shostakov:s bucky_barnes:s agatha_harkness:s",
"ddba1": "matt_murdock:l wilson_fisk:l vanessa_fisk:s karen_page:s foggy_nelson:s frank_castle:s white_tiger:s muse:s heather_glenn:s daniel_blake:s buck_cashman:s bullseye:s kirsten_mcduffie:s",
"cap4": "sam_wilson:l joaquin_torres:s thaddeus_ross:s isaiah_bradley:s samuel_sterns:s sidewinder:s ruth_bat_seraph:s betty_ross:c bucky_barnes:c",
"tbolts": "yelena_belova:l bucky_barnes:s alexei_shostakov:s john_walker:s ava_starr:s bob_reynolds:s valentina:s antonia_dreykov:s",
"ff": "reed_richards_828:l sue_storm_828:l johnny_storm_828:l ben_grimm_828:l galactus:s shalla_bal:s harvey_elder:s franklin_richards_828:s victor_von_doom:c",
"wm": "simon_williams:l trevor_slattery:l von_kovak:s demarr_davis:s p_cleary:s",
"ddba2": "matt_murdock:l wilson_fisk:l karen_page:s jessica_jones:s bullseye:s heather_glenn:s vanessa_fisk:s daniel_blake:s buck_cashman:s mr_charles:s jack_duquesne:s kirsten_mcduffie:s foggy_nelson:c luke_cage:c",
"pun_olk": "frank_castle:l ma_gnucci:s curtis_hoyle:s karen_page:c",
"vq": "white_vision:l ultron:s tommy_maximoff:l jocasta:s paladin:s billy_maximoff:c wanda_maximoff:c victor_von_doom:c",
"smbnd": "peter_parker_holland:l mj_holland:s ned_leeds_holland:s bruce_banner:s frank_castle:s mac_gargan:s jean_grey_sink:s yelena_belova:s bill_metzger:s tombstone:c may_parker_holland:c stephen_strange:c wong:c",
"encore": "victor_von_doom:s bruce_banner:s loki_tva:s mobius:s casey:s ouroboros:s steve_rogers:s peggy_carter:s miss_minutes:c",
"doom": " ".join(f"{c}?" for c in (
    "victor_von_doom:l thor:l steve_rogers:s sam_wilson:s bucky_barnes:s yelena_belova:s alexei_shostakov:s "
    "john_walker:s ava_starr:s bob_reynolds:s joaquin_torres:s shuri:s mbaku:s namor:s scott_lang:s shang_chi:s "
    "loki_tva:s reed_richards_828:s sue_storm_828:s johnny_storm_828:s ben_grimm_828:s charles_xavier_fox:s "
    "magneto_fox:s cyclops_fox:s nightcrawler_fox:s mystique_fox:s beast_fox:s gambit_tatum:s peggy_carter:s "
    "cassie_lang:s kate_bishop:s mobius:s kamala_khan:s").split()),
}

TB = ["yelena_belova", "bucky_barnes", "alexei_shostakov", "john_walker", "ava_starr", "bob_reynolds"]
FF = ["reed_richards_828", "sue_storm_828", "johnny_storm_828", "ben_grimm_828"]
RMAP = {
 "Adrian Toomes / Vulture": "adrian_toomes", "Agatha Harkness": "agatha_harkness", "Beast": "beast_fox",
 "Bruce Banner": "bruce_banner", "Carol Danvers": "carol_danvers", "Charles Xavier (Stewart)": "charles_xavier_fox",
 "Cyclops": "cyclops_fox", "Doc Ock": "otto_octavius_raimi", "Doctor Doom": "victor_von_doom",
 "Eddie Brock": "eddie_brock_hardy", "Electro": "max_dillon_webb", "Fantastic Four": FF, "Frank Castle": "frank_castle",
 "Franklin Richards": "franklin_richards_828", "Gambit": "gambit_tatum", "Green Goblin": "norman_osborn_raimi",
 "Kamala Khan": "kamala_khan", "Lizard": "curt_connors_webb", "Logan": "logan_fox", "Loki": "loki_tva",
 "Loki (Variante 2012)": "loki_tva", "Magneto (McKellen)": "magneto_fox", "Matt Murdock": "matt_murdock",
 "Maya Lopez": "maya_lopez", "Mobius": "mobius", "Monica Rambeau": "monica_rambeau", "Mystique": "mystique_fox",
 "Nightcrawler": "nightcrawler_fox", "Peter Parker": "peter_parker_holland",
 "Peter Parker (Garfield)": "peter_parker_garfield", "Peter Parker (Maguire)": "peter_parker_maguire",
 "Riri Williams": "riri_williams", "Sam Wilson": "sam_wilson", "Sandman": "flint_marko_raimi", "Thunderbolts": TB,
 "Venom": "eddie_brock_hardy", "Vision": "vision", "Wade Wilson": "wade_wilson", "Wanda Maximoff": "wanda_maximoff",
 "White Vision": "white_vision", "Wilson Fisk": "wilson_fisk", "Yelena Belova": "yelena_belova",
}

AL = {"h": "hero", "v": "villain", "a": "antihero"}
ROLE = {"l": "lead", "s": "supporting", "c": "cameo"}
chars = []
for line in C.strip().splitlines():
    i, n, al, ac, a, h = line.split("|")
    chars.append({"id": i, "name": n, "alias": al or None, "actor": ac, "alignment": AL[a], "home_universe": None if h == "-" else h})

ids = [c["id"] for c in chars]
apps = []
for t, s in A.items():
    for tok in s.split():
        cert = "announced" if tok.endswith("?") or t == "doom" else "confirmed"
        cid, r = tok.rstrip("?").split(":")
        apps.append({"character": cid, "title": t, "role": ROLE[r], "certainty": cert})

out = {
 "meta": {"as_of": "2026-12-13", "note": (
  "Kanten Figur -> Titel. Gleiche Figur in anderem Universum/mit anderem Darsteller = eigene id "
  "(Maguire/Garfield/Holland; Erde-838-Varianten in Multiverse of Madness). Fox-X-Men: alte und junge Besetzung "
  "teilen sich eine id (z. B. charles_xavier_fox = Stewart/McAvoy); Fox-Wolverine ist eine id, auch fuer die "
  "Variante in Deadpool & Wolverine. Loki: 'loki' = Erde-616 (Thor bis Infinity War), 'loki_tva' = die 2012-Variante, "
  "die in Endgame mit dem Tesserakt flieht (Loki S1/S2, Encore, Doomsday). What If / Marvel Zombies: Varianten "
  "bekannter MCU-Figuren nutzen die 616-id; eigenstaendige Varianten-Personas (Captain Carter, Strange Supreme, "
  "Star-Lord T'Challa, Kahhori) haben eigene ids ohne Heimat-Universum. Encore: nur Figuren der neuen Zusatzszenen. "
  "Doomsday: nur offiziell angekuendigte Besetzung (certainty 'announced'). Netflix-Defenders-Figuren = Erde-616.")},
 "characters": chars, "appearances": apps, "relation_name_map": RMAP,
}

# self-checks
assert len(set(ids)) == len(ids), [x for x in ids if ids.count(x) > 1]
assert all(re.fullmatch(r"[a-z0-9_]+", x) for x in ids)
idset = set(ids)
bad = [a for a in apps if a["character"] not in idset]; assert not bad, bad
dup = {(a["character"], a["title"]) for a in apps}; assert len(dup) == len(apps), "duplicate appearance"
titles = [l.split("\t")[1] for l in open(f"{ROOT}/research/titles.tsv").read().splitlines()[1:]]
assert set(A) == set(titles), (set(titles) - set(A), set(A) - set(titles))
d = json.load(open(f"{ROOT}/data/marvel-multiverse.json"))
rel = {c for r in d["relations"] for c in (r.get("characters") or [])}
assert rel == set(RMAP), (rel ^ set(RMAP))
for v in RMAP.values():
    for x in (v if isinstance(v, list) else [v]): assert x in idset, x
used = {a["character"] for a in apps}; assert used == idset, idset - used
json.dump(out, open(f"{ROOT}/data/characters.json", "w"), ensure_ascii=False, indent=1)
print("ok", len(chars), len(apps))
