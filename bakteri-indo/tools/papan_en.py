import json
S=[]
def s(a,b,look,cast,because,*new): S.append({"from":a,"to":b,"look":look,"cast":cast.split(", "),"because":because,"new":[list(n) for n in new]})
OR="operating room, over the patient: doctor, belly, hose"
s(0,2.66,OR,"him, patient, hose, bacteria","first sentence at its peak: the doctor pushes a tube into his patient's stomach",
  (0.0,"he pushes a yellow garden hose into the torn belly of the sleeping patient, one hand flat on the man's chest"),(0.92,"second thrust, green slime squirts up round the hose"),(1.8,"he drills deeper, the slime rises over the edge"))
s(2.66,4.0,"operating room, low, the hose against the lamp","him, patient, hose, bacteria","the words 'to collect bacteria': he pulls out what sticks to the hose",
  (2.66,"he pulls, a long green sock of bacteria stretches out of the belly"),(3.3,"the sock tears off and hangs on the hose, flagella wriggle"))
s(4.0,5.62,"operating room, close on the glass on the patient's chest","him, patient, hose, bacteria, glass","the words 'then mixed them into a glass of broth'",
  (4.0,"he puts a glass of clear broth with carrot slices on the sleeping man's chest"),(4.47,"the lump falls into the broth, green drops fly"),(5.0,"he stirs with the hose, the broth turns green"))
s(5.62,6.92,"operating room, close on the patient's sleeping face","him, patient, glass, bacteria","the words 'for the patient to drink': the drink goes to the one it was mixed for, and he refuses it in his sleep",
  (5.65,"his hand sets the rim of the glass on the lower lip"),(5.98,"the tongue snaps in and the mouth shuts like a door, eyes still closed"),(6.44,"the rim knocks against the shut lips, not a drop runs out"),(6.7,"the full glass leaves the picture upwards, the tongue drops out again"))
s(6.92,7.85,"operating room, him above the patient's sleeping face","him, patient, glass","'he did this': the patient does not drink, so he does it himself; at the end the lens dives through the bottom of the tipped glass, the epic transition without a cut that is seen",
  (6.92,"he drinks from it himself, the rim already on his lips, flat face, the glass tips up"),(7.62,"the lens shoots into the white bottom of the glass, the green swallows the picture"))
s(7.85,9.08,"from inside the green glass, looking up at its rim","doctors, glass, bacteria","'nobody believed him': the same glass now stands on a table, and those who do not believe him look into it",
  (7.9,"the first doctor's face pushes over the rim and looks down into the broth"),(8.15,"the second and the third push in from the sides, foreheads knock together"),(8.45,"all three shake their heads at the same time"))
s(9.08,10.5,"meeting room, over the table at the doctors","doctors, him, glass, stomach model, acid","'back then, most doctors believed': the three of them vote, he is outvoted",
  (9.1,"three doctors and he sit behind the table, on it a plastic stomach and a jar of yellow acid"),(9.75,"three hands shoot up at once, his alone stays down, he looks sideways at them"))
s(10.5,11.68,"close on the plastic stomach model","doctors, stomach model, sore","'stomach ulcers were caused': the model shows the thing they vote about",
  (10.5,"the chief's pointer taps the open stomach"),(10.88,"a red sore bursts open under the tip of the pointer"))
s(11.68,12.46,"office at night, desk lamp","patient, files","the word 'stress': the first cause they believe in, shown on the same patient before his operation",
  (11.86,"a tower of files slams onto his desk, sheets fly, he grabs his belly"))
s(12.46,13.34,"office at night, close on the belly he holds","patient, acid, sore","'stomach acid': the second cause they believe in, in the belly he holds",
  (12.46,"a round hole opens in his shirt, behind it the stomach"),(12.8,"yellow acid slaps up against the red sore in it, he bends double"))
s(13.34,14.84,"red Australian road in front of the hospital, daylight","him, glass, sign","'but this Australian doctor': the one who disagrees comes from here",
  (13.34,"he struts towards us, one hand on the hip, the glass in the other"),(13.62,"his swinging hip knocks the kangaroo sign, it spins round and round behind him, he does not look back"),(14.5,"he stops with the hip out, red dust runs on past him"))
s(14.84,15.72,"meeting room, low at the edge of the table","him, glass, bacteria","'bacteria were': he walked to the same table to say it",
  (14.84,"he slams the glass of broth on the table"),(15.25,"his finger shoots at the glass, the bacteria in it jerk back"))
s(15.72,16.64,"close on the glass and the plastic stomach","glass, bacteria, stomach model, sore, him","'the real cause': he proves it on the model the doctors have just used",
  (15.72,"he tips the glass, one bacterium slides on to the plastic stomach and drills in with its tail"),(16.08,"a second red sore bursts open under it, beside the one from the pointer"))
s(16.64,17.62,"meeting room, wide, long table","doctors, him, glass, stomach model","'other doctors rejected': he has made his point, now we see what they do with it",
  (16.64,"the doctors throw themselves back and laugh with all their teeth, fingers on him"),(17.14,"the chief shoves him out of the picture with both hands"))
s(17.62,18.5,"hospital corridor, low, the door of the meeting room","him, glass, doctors","'his idea because': idea and doctor are thrown out",
  (17.62,"he flies out of the open door, flat like a board"),(18.0,"he slides on his belly up to the lens, the glass upright in his hand, not a drop spilled"))
s(18.5,19.3,"hospital corridor, the door frame","doctors","'they thought': those who threw him out",
  (18.5,"three heads pop out of the door one above the other, three fingers wag"))
s(19.3,20.08,"meeting room, close on the jar of acid","doctors, acid, bacteria, stomach model","'couldn't survive': they prove it to each other",
  (19.34,"the doctor drops the bacterium from the plastic stomach into the jar of yellow acid"),(19.8,"it hisses, turns grey and stops wriggling"))
s(20.08,21.04,"meeting room, table height, the jar large in front, the doctors behind it","doctors, acid, bacteria","'stomach acid': they only thought so",
  (20.1,"behind the jar the three laugh with their eyes shut and slap hands"),(20.46,"in front of them the grey bacterium turns green again and pulls itself over the rim, nobody sees it"))
s(21.04,22.16,"animal lab, wide, three animals on the table","him, glass, mouse, rabbit, piglet","'so he tried infecting': nobody believes him, so he needs somebody who gets ill from it",
  (21.04,"he puts his glass down in front of a mouse, a rabbit and a piglet"),(21.6,"he pushes it on to the mouse with one finger"))
s(22.16,22.74,"animal lab, from the side through the glass","mouse, glass","the word 'mice'",(22.2,"the mouse dives in head first, only tail and hind feet stick out"))
s(22.74,23.5,"animal lab, from above into the glass","rabbit, glass","the word 'rabbits'",(22.8,"the rabbit dips its nose in, both ears fall forward into the broth"))
s(23.5,24.16,"animal lab, from the front, the glass comes close to the lens","piglet, glass","the word 'piglets'",(23.5,"the piglet pushes its whole snout in"),(23.8,"it lifts its head, the glass stays stuck on the snout"))
s(24.16,25.28,"animal lab, wide, three animals dance on the table","him, mouse, rabbit, piglet","'but none of them worked': nobody gets ill, they feel better than before",
  (24.2,"all three hop in step, fit as never before, the piglet with the glass still on its snout"),(24.84,"his forehead drops on the table between them"))
s(25.28,26.86,"animal room, along the open cages","mouse, rabbit, piglet, cages","'eventually, he had only one': they are healthy, so they leave, one after the other",
  (25.28,"the mouse marches out of its open cage past the lens, its backside swinging in his runway step"),(25.66,"the rabbit marches after it"),(26.08,"the piglet marches after it, the lens glides against them to the last cage"),(26.48,"the straw in the last cage moves"))
s(26.86,27.96,"animal room, the big open cage","rabbit ears, cages","'test subject left': one more rabbit seems to sit there",
  (26.88,"two long ears like those of the rabbit rise from behind the straw"),(27.45,"the ears twitch, straw falls off them"))
s(27.96,28.72,"animal room, close, a face behind bars","him, rabbit ears, glass, cages","'himself': the ears sit on his surgical cap",
  (27.98,"his flat face comes up under the ears"),(28.4,"he pulls the cage door shut himself"))
s(28.72,29.44,"in the cage, close from below, glass and mouth","him, rabbit ears, glass, bacteria","'drank the bacteria'",
  (28.72,"he tips the green glass up behind the bars"),(29.08,"a thick lump of bacteria slides down the glass into his mouth"))
s(29.44,31.04,"dark animal room, a torch beam from the door","him, rabbit ears, glass, doctors, cages","'without telling the hospital': the hospital comes to look and finds only a rabbit",
  (29.44,"the door opens, the chief doctor's torch runs over the empty cages"),(29.86,"it hits him, he freezes under the rabbit ears"),(30.34,"he nibbles a carrot slice from the broth, fast like a rabbit, eyes on the lens"),(30.8,"the beam moves on"))
s(31.04,32.06,"kitchen at home in the evening, the fridge door","him, glass, wife, bacteria","'or even his wife': she must not know either",
  (31.04,"he empties the glass behind the open fridge door and puts it inside"),(31.48,"he pushes the door shut with his hip, his wife stands behind it, arms on her hips"),(31.75,"the tail of one bacterium hangs from the corner of his mouth, he sucks it in like a noodle"))
s(32.06,32.96,"bedroom, wide, the bed under the window","him, wife","'a few days later': the nights go by",
  (32.06,"the sun races across the bed, both turn over"),(32.5,"it races across a second time, they turn back"))
s(32.96,34.32,"bedroom, close, his mouth and a flower","him, flower","'his breath smelled so bad': so bad that it kills a flower",
  (33.0,"he yawns, green breath rolls out over the pillow"),(33.7,"the flower on the bedside table goes limp and drops its petals"))
s(34.32,35.1,"bedroom, close on his wife","wife, him","the words 'his wife': she lies in front of that mouth",
  (34.36,"the breath blows her hair back, her eyes tear open"))
s(35.1,36.44,"kitchen by daylight, the breakfast table from the front","him, wife, mother","'mother became suspicious': the mother has come for breakfast and smells it too",
  (35.12,"mother left and wife right push clothes pegs on their noses, he sits stiff between them"),(35.6,"both lean in slowly and narrow their eyes at the same time"))
s(36.44,38.24,"kitchen by daylight, the breakfast table from the side, wide","him, wife, mother","'his stomach started swelling': the bacteria work in there",
  (36.44,"the table bumps from below, the cups jump"),(36.92,"his belly lifts the table off the floor"),(37.5,"the table tips, the breakfast slides into the laps of mother and wife, the ball of his belly stands between them"))
s(38.24,40.06,"bedroom in the morning sun, buckets","him, wife, buckets","'throwing up every morning': a full bucket for every morning that has passed",
  (38.3,"he shoots up in bed between three full green buckets"),(38.7,"a green stream shoots out of his mouth into the fourth bucket"),(39.5,"the bucket runs over his wife's slippers"))
s(40.06,40.9,"operating room again, from above, he on the table","him, doctors","'on the 10th day': the same table as in the opening, now he lies on it",
  (40.08,"the operating lamp bangs on above him, a day calendar jumps to 10"))
s(40.9,41.72,"operating room, close on his open mouth","him, hose, doctors","'doctors put a camera': his own yellow hose, a small camera taped to its end",
  (40.92,"a doctor pushes the yellow hose with a small shining camera at its end past our lens"),(41.44,"it dives into his wide open mouth, his eyes follow it"))
s(41.72,42.48,"down the throat, flight behind the camera light","hose","'into his stomach': we ride along with the camera",
  (41.74,"pink rings race past the light"))
s(42.48,43.68,"operating room, from the side, three profiles one behind the other","doctors, him, monitor, hose","'and found that it was': now those who laughed look at the picture",
  (42.5,"three doctors lean in one behind the other, the light of the monitor on their faces"),(43.3,"their jaws drop at the same time"))
s(43.68,44.44,"inside his stomach, round camera picture, red and swollen","sore","the word 'inflamed': what they see",
  (43.7,"the red wall swells and throbs, a sore breaks open"))
s(44.44,46.3,"operating room, over the shoulders of the doctors, the monitor large","doctors, him, monitor, hose, bacteria, sore","'bacteria spreading all over it': what he has said all the time, on their own screen",
  (44.46,"on the monitor a green bacterium crawls out of the sore"),(44.92,"the wall in the round picture fills with crawling bacteria"),(45.7,"one slaps on to the camera glass, the three jump back"))
s(46.3,47.58,"operating room, wide, he sits, they bow","him, hose, doctors","'this proved he was right': the picture has proved it",
  (46.32,"he shoots up from the table, hose still in his mouth, and points at them"),(47.16,"the three doctors bow down to the floor"))
s(47.58,48.3,"operating room, close, his face and the ball of his belly","him, pills, bacteria","'he took antibiotics': against the bacteria he drank",
  (47.64,"two white pills fly into his mouth"),(47.82,"a round hole opens in the ball of his belly, the pills drop among the bacteria"))
s(48.3,49.28,"operating room, closer, the hole in his belly, then the flat belly","him, bacteria, pills","'and recovered': the pills work",
  (48.3,"the bacteria in the hole turn grey one after the other"),(48.72,"his ball of a belly snaps flat, the hole is gone"))
s(49.28,50.34,"stage with a red curtain, spotlight","him, beard","'21 years later': the same man, the same gown, much older",
  (49.28,"he struts out of the curtain with a white beard down to his knees, one hand on the hip"),(49.84,"he throws the beard over his shoulder like a scarf without stopping"))
s(50.34,51.28,"stage, close on his chest and face","him, beard, presenter, medal","'he finally won'",
  (50.82,"a man in a suit hangs a gold medal round his neck, it pulls his head down"))
s(51.28,52.0,"gold medal in front of the lens, then the operating room","medal, him, patient, hose","the words 'Nobel Prize': the medal swings across the lens and behind it the story begins again",
  (51.3,"the medal swings into the lens until all is gold"),(51.7,"it swings away, he pushes the hose into the patient again"))
L=[[0,"hose, belly, his face"],[0.95,"the slime at the hose"],[2.66,"the green sock on the hose"],[4.0,"the glass on the chest"],[5.62,"the glass at the patient's lips"],[6.92,"him drinking, then the bottom of the glass"],[7.85,"three faces over the rim"],[9.08,"the raised hands"],[10.5,"the sore on the stomach model"],[11.68,"files, the patient's face"],[12.46,"acid on the sore in his belly"],[13.34,"him, strutting, the sign"],[14.84,"glass and finger"],[15.72,"the bacterium on the model"],[16.64,"the laughing doctors, then the shove"],[17.62,"him, sliding to the lens"],[18.5,"three heads in the door"],[19.3,"the bacterium in the acid"],[20.08,"the jar with the bacterium, the doctors behind"],[21.04,"glass and animals, then the mouse in the glass"],[22.74,"the rabbit from above"],[23.5,"the piglet with the glass on its snout, it dances on with it, then his forehead"],[25.28,"the animals that march out"],[26.86,"the ears"],[27.96,"his face behind the bars, then the glass at his mouth"],[29.44,"the torch beam, then him"],[31.04,"the fridge door, then the wife"],[32.06,"the bed and the racing sun"],[32.96,"breath and flower"],[34.32,"the wife's face"],[35.1,"the three at the table"],[36.44,"the table, then the belly"],[38.24,"the buckets, then the stream"],[40.06,"him on the table, the 10"],[40.9,"the camera, then his mouth"],[41.72,"the light in the throat"],[42.48,"three profiles"],[43.68,"the red wall"],[44.44,"the monitor"],[46.3,"him, then the bowing doctors"],[47.58,"pills, mouth, the hole in the belly until it is flat"],[49.28,"him with the beard"],[50.34,"the medal, until it is the whole picture, then the operating room"]]
C={"him":(0,"start: he is the doctor of the first sentence"),"patient":(0,"start: the first sentence is about his patient"),"hose":(0,"start: the first sentence names the tube in the stomach"),"bacteria":(0,"start: they sit in the belly he pushes the hose into"),"glass":(4.0,"event: 4.0 he puts it down to mix the broth"),
"doctors":(7.9,"event: 7.9 the ones who do not believe him"),"stomach model":(9.1,"event: 9.1 the doctors vote about the stomach"),"sign":(13.34,"word: Australian"),"files":(11.68,"word: stress"),"sore":(10.88,"event: 10.88 the ulcer the words name"),"acid":(9.1,"event: 9.1 it stands on the table of the doctors who believe in it"),
"mouse":(21.04,"event: 21.04 he looks for somebody who gets ill"),"rabbit":(21.04,"event: 21.04 he looks for somebody who gets ill"),"piglet":(21.04,"event: 21.04 he looks for somebody who gets ill"),"cages":(25.28,"event: 25.28 the animals leave them"),"rabbit ears":(26.88,"event: 26.88 the last test rabbit"),
"wife":(31.48,"event: 31.48 he is at home, behind the fridge door she waits"),"flower":(32.96,"event: 33.0 it stands beside the bed and gets the breath"),"mother":(35.1,"word: mother"),"buckets":(38.3,"event: 38.3 one for each morning"),"monitor":(42.48,"event: 42.5 it shows what the camera sees"),
"pills":(47.64,"word: antibiotics"),"beard":(49.28,"event: 49.28 21 years have passed"),"presenter":(50.82,"event: 50.82 somebody has to hand over the prize"),"medal":(50.82,"event: 50.82 the prize")}
S[-1]["into_0"]="the gold medal covers the lens (51.5-51.7); when it swings out of the picture he stands over the patient in the pose, the light and the camera of frame 0, the hose just above the belly, so that the first thrust of frame 0 is the next picture"
B={"film":"the doctor who drank bacteria","question":"what happens to a doctor who drinks the bacteria of his patient, and was he right?","answer_at":47.16,"lens":L,"cast":{k:{"from":a,"by":b} for k,(a,b) in C.items()},"shots":S}
json.dump(B,open("papan.json","w"),indent=1,ensure_ascii=False)
